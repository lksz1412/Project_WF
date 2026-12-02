"""Pack the native Forsaken stonework, lancet windows and straight iron cornice."""
import hashlib

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

from chat_top_rail import horizontal_corners
from native_paint import Atlas, solid_box
from native_redraw import (GEOM, atlas_path, build_imagegen, complete_layer, pack_imagegen_preset,
                           product_position, save_image)


def register_qhd_windows(atlas):
    path = atlas.path.with_name("round2-qhd-arches.png")
    # These masks follow the inside stone faces, from the rust ribs to the sill.
    # Coordinates are on the original QHD atlas, before native-size registration.
    faces = {
        "left": [(457, 318), (516, 279), (572, 241), (623, 200), (665, 163),
                 (682, 163), (682, 343), (457, 343)],
        "right": [(1201, 318), (1144, 279), (1086, 241), (1035, 200), (993, 163),
                  (976, 163), (976, 343), (1201, 343)],
    }
    with Image.open(path) as paint:
        for side, outline in faces.items():
            cell = atlas.cells[side]
            x, y, right, bottom = atlas.record["cells"][side]["source_box"]
            mask = Image.new("L", cell.size)
            ImageDraw.Draw(mask).polygon([(px-x, py-y) for px, py in outline], fill=255)
            mask = mask.filter(ImageFilter.GaussianBlur(3))
            # Register the painted sill with the original. All alpha comes from the original cell.
            dx = 1 if side == "left" else 0
            donor = paint.crop((x-dx, y, right-dx, bottom)).convert("RGB")
            face = Image.composite(donor, cell.convert("RGB"), mask)
            face.putalpha(cell.getchannel("A"))
            atlas.cells[side] = face
    atlas.record["qhd_windows"] = dict(source=path.name, source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                                       face_masks=faces, source_offset_x={"left": -1, "right": 0}, feather_atlas_px=3)


def stone_grain(atlas, height, width):
    rail = atlas.cells["rail"]
    left, top, right, bottom = solid_box(rail)
    if right-left < width or bottom-top < height:
        raise ValueError("The painted stone face is smaller than the native grain sample")
    x, y = (left+right-width)//2, (top+bottom-height)//2
    box = (x, y, x+width, y+height)
    light = np.asarray(rail.crop(box).convert("RGB")) @ [.2126, .7152, .0722]
    # Keep the fine relief of the original stone, removing its broad lighting and bevels.
    detail = light - (np.roll(light, 1, axis=1) + np.roll(light, -1, axis=1))/2
    scale = np.maximum(1, np.percentile(np.abs(detail), 75, axis=1, keepdims=True))
    atlas.record["operations"].append(dict(label="rail", operation="sample-painted-stone-grain",
                                           source_box_in_cell=list(box), native_size=[width, height]))
    return np.clip(detail/scale, -1, 1)


def grained_rows(face, grain):
    profile = np.rint(np.median(face, axis=1, keepdims=True))
    return np.clip(profile + np.rint(grain)[:, :, None], 0, 255).astype(np.uint8)


def put_rail_rgb(image, xy, width, material, phase=0):
    x, y = xy
    box = (x, y, x+width, y+len(material))
    alpha = image.crop(box).getchannel("A")
    if alpha.getextrema() != (255, 255):
        raise ValueError(f"The registered rail leaves its opaque face at {box}")
    rgb = Image.fromarray(material[:, (phase+np.arange(width)) % material.shape[1]])
    rgb.putalpha(alpha)
    image.paste(rgb, box)


def straighten_bottom(pack, geometry, grain):
    parts = pack["parts"]
    edge = parts["surround_edge_bottom"]
    height = geometry["border"]
    period = geometry["part_sizes"]["edge"]
    face = np.asarray(edge)[:height, :period, :3]
    material = grained_rows(face, 2*grain[:, :period])
    put_rail_rgb(edge, (0, 0), period, material)
    horizontal_corners(parts, geometry)
    split = geometry["surface_bounds"]["split"]
    left, _, right, bottom = map(int, geometry["desired_surround_outer"])
    origin = left+height
    world_y = bottom-height
    for side, corner in pack["corners"].items():
        world_x = 0 if side == "left" else right
        put_rail_rgb(corner, (0, world_y-(split-corner.height)), corner.width, material, world_x-origin)
    for entry in pack["entries"]:
        if entry["anchor"] in ("end_left", "end_right"):
            x, y = product_position(entry, geometry)
            put_rail_rgb(pack["ornaments"][entry["anchor"]], (0, world_y-y), entry["width"], material, x-origin)
    for join in pack["record"]["proposals"]:
        put_rail_rgb(pack["proposals"][join["file"]], (0, world_y-join["y"]), join["width"], material, join["x"]-origin)
    pack["record"]["operations"].append(dict(label="surround_edge_bottom", operation="grain-on-straight-painted-rows",
                                             native_period=period, max_grain_offset=2, tile_world_origin_x=origin))


def finish_chat_top(pack, geometry, grain):
    parts = pack["parts"]
    height = geometry["border"]
    sizes = geometry["part_sizes"]
    cap, width, period = sizes["cap"], sizes["fill"], sizes["edge"]
    bottom = int(geometry["desired_surround_outer"][3])
    top, split = geometry["surface_bounds"]["top"], geometry["surface_bounds"]["split"]
    # The longer fill can carry different stone at the same phase of successive 64 px tiles.
    cycles = grain.reshape(height, width//period, period)
    relief = (cycles - cycles.mean(axis=1, keepdims=True)).reshape(height, width)
    deck = grained_rows(np.asarray(parts["deck_fill"])[:height, :width, :3], np.clip(1.5*relief, -2, 2))
    band = deck[-(split-bottom):]
    for suffix, x, length in (("cap_left", 0, cap), ("fill", cap, width),
                              ("cap_right", geometry["screen"][0]-cap, cap)):
        put_rail_rgb(parts["band_"+suffix], (0, bottom-top), length, band, x-cap)
        put_rail_rgb(parts["deck_"+suffix], (0, 0), length, deck, x-cap)

    # The shared deck joint has four placements. The individual heads can match each texel below.
    joint_width = 2*height+2
    columns = np.asarray(geometry["joints"])[:, None] - joint_width//2 + np.arange(joint_width)
    joint_face = np.rint(np.median(deck[:, (columns-cap) % width], axis=1)).astype(np.uint8)
    put_rail_rgb(parts["deck_joint"], ((sizes["joint"]-joint_width)//2, 0), joint_width, joint_face)
    for entry in pack["entries"]:
        if entry["anchor"].endswith("_top"):
            x, _ = product_position(entry, geometry)
            put_rail_rgb(pack["ornaments"][entry["anchor"]], (0, 0), entry["width"], deck, x-cap)
    pack["record"]["operations"].append(dict(label="chat-top", operation="remove-phase-locked-stone-relief",
                                             world_rows=[bottom, split+height-1], native_fill_width=width,
                                             suppressed_period=period, max_grain_offset=2))


def pack_preset(theme, preset, chat):
    atlas = Atlas(atlas_path(theme, preset), preset)
    if preset == "qhd":
        register_qhd_windows(atlas)
    pack = pack_imagegen_preset(theme, preset, chat, atlas=atlas)
    geometry = GEOM[preset]
    grain = stone_grain(atlas, geometry["border"], geometry["part_sizes"]["fill"])
    straighten_bottom(pack, geometry, grain)
    finish_chat_top(pack, geometry, grain)
    return pack


if __name__ == "__main__":
    build = build_imagegen("undead", "#101211", pack_preset=pack_preset)
    for preset, geometry in GEOM.items():
        _, layer = complete_layer("undead", preset, build["entries"][preset], build["output"])
        top, split = geometry["surface_bounds"]["top"], geometry["surface_bounds"]["split"]
        bottom, border = int(geometry["desired_surround_outer"][3]), geometry["border"]
        box = (0, bottom-border-8-top, layer.width, split+border+8-top)
        current = layer.crop(box)
        with Image.open(build["output"]/f"{preset}-rails-0256-1x.png") as reviewed:
            if reviewed.size != current.size:
                raise ValueError(f"{preset}: reviewed and current rail crops have different bounds")
            pair = Image.new("RGBA", (layer.width, current.height*2+4), "#555555")
            pair.paste(reviewed, (0, 0))
            pair.paste(current, (0, reviewed.height+4))
        save_image(build["output"]/f"{preset}-rails-1x.png", pair)
