"""Register each native Undercity pool and watercourse on its actual HUD parts."""
import hashlib
import json

import numpy as np
from PIL import Image, ImageFilter

from chat_top_rail import horizontal_corners
from native_paint import Atlas, solid_box
from native_redraw import (GEOM, atlas_path, build_imagegen, complete_layer, pack_imagegen_preset,
                           output_for, product_position, save_image)


def plague_colours(image):
    pixels = np.array(image, dtype=float)
    red, green, blue = pixels[:, :, :3].transpose(2, 0, 1)
    # Shift the painted sulphur reflection into plague green. Neutral knuckles
    # and cool stone have no shared red/green chroma above blue.
    water = np.maximum(0, np.minimum(red, green) - blue - 8)
    red -= .62 * water
    green += .48 * water
    blue += .06 * water
    return Image.fromarray(np.uint8(np.clip(np.rint(pixels), 0, 255)))


def violet_stone(rgb):
    light = np.asarray(rgb) @ [.2126, .7152, .0722]
    channels = light[:, :, None] * [1.018, .977, 1.175] + [1, -1, 7]
    return np.uint8(np.clip(np.rint(channels), 0, 255))


def fit_pillar(cell, width, height):
    """Keep the stone lip and foot in proportion and fit the uninterrupted wet shaft between them."""
    ground = Image.new("RGBA", cell.size, "#231e2b")
    ground.alpha_composite(cell)
    face = ground.convert("RGB")
    cap, foot = round(.10 * face.height), round(.07 * face.height)
    cap_rows = max(2, round(cap * width / face.width))
    foot_rows = max(2, round(foot * width / face.width))
    result = Image.new("RGB", (width, height))
    for lo, hi, y0, y1 in ((0, cap, 0, cap_rows),
                            (cap, face.height-foot, cap_rows, height-foot_rows),
                            (face.height-foot, face.height, height-foot_rows, height)):
        strip = face.crop((0, lo, face.width, hi))
        result.paste(strip.resize((width, y1-y0), Image.Resampling.LANCZOS), (0, y0))
    return result


def fit_pool(cell, box, side, width, fit):
    """Register the cut stone face and wrist spacing from the same-preset painting."""
    alpha = cell.getchannel("A")
    support = alpha.point(lambda a: 255 if a >= 80 else 0).filter(ImageFilter.MaxFilter(5))
    cell.putalpha(Image.fromarray(np.where(np.asarray(support), np.asarray(alpha), 0).astype("uint8")))
    dock = fit["dock_x"] - box[0]
    lip = fit["dock_top"] - box[1]
    x0, x1 = (0, dock) if side == "left" else (dock, cell.width)
    # A compact FHD hand can fan past the bevel in the original. Register its
    # upper silhouette separately and meet the square-cut rim at the same texel.
    air = fit.get("finger_margin", 0)
    upper = cell.transform((x1-x0, lip), Image.Transform.QUAD,
                           (x0-air if side == "right" else x0, 0, x0, lip, x1, lip,
                            x1+air if side == "left" else x1, 0), Image.Resampling.BICUBIC)
    lower = cell.crop((x0, lip, x1, cell.height))
    hand_rows, rim_rows = fit["rows"]
    # Reserve enough native rows for the textured bank and water below the
    # wrists. The high cut end of the masonry occupies the full rim height.
    bank = round(lower.height*.62)
    bank_y = round(rim_rows*.28)
    courses = ((upper, 0, hand_rows),
               (lower.crop((0, 0, lower.width, bank)), hand_rows, bank_y),
               (lower.crop((0, bank, lower.width, lower.height)), hand_rows+bank_y, rim_rows-bank_y))
    gaps = [(a-box[0]-x0, b-box[0]-x0) for a, b in fit["open_water_x"]]
    stops = [0, *(x for gap in gaps for x in gap), lower.width]
    if any(a >= b for a, b in zip(stops, stops[1:])):
        raise ValueError("open-water intervals must lie between the painted wrists")
    gap_width = sum(b-a for a, b in gaps)
    scale = fit.get("figure_scale", width/lower.width)
    water_scale = (width-scale*(lower.width-gap_width))/gap_width if gaps else scale
    if water_scale <= 0:
        raise ValueError("painted hands exceed the native shoulder span")
    # Register the separate reaches before the final reduction to HUD pixels.
    density = 4
    height = hand_rows+rim_rows
    result = Image.new("RGBA", (width*density, height*density))
    position = 0.
    for i, (a, b) in enumerate(zip(stops, stops[1:])):
        following = position + (b-a)*(water_scale if i % 2 else scale)
        start, end = round(position*density), round(following*density)
        for source, y, rows in courses:
            if end > start:
                result.paste(source.resize((end-start, rows*density), Image.Resampling.LANCZOS,
                                           box=(a, 0, b, source.height)), (start, y*density))
        position = following
    for lo, hi, bank_depth, stretch in fit.get("reaches", []):
        if side == "right":
            lo, hi = width-hi, width-lo
        region = (lo*density, 0, hi*density, (height-bank_depth)*density)
        reach = result.crop(region)
        columns = np.arange(0, reach.width+1, density)
        blend = np.minimum(1., np.minimum(columns, reach.width-columns)/(.14*reach.width))
        source_top = reach.height * (1 - 1/(1+(stretch-1)*blend))
        mesh = [((int(a), 0, int(b), reach.height),
                 (a, ya, a, reach.height, b, reach.height, b, yb))
                for a, b, ya, yb in zip(columns, columns[1:], source_top, source_top[1:])]
        result.paste(reach.transform(reach.size, Image.Transform.MESH, mesh, Image.Resampling.BICUBIC), region[:2])
    return result.resize((width, height), Image.Resampling.LANCZOS)


class UndercityAtlas(Atlas):
    def __init__(self, preset):
        path = atlas_path("undead", preset)
        super().__init__(path, preset, cells=("rail", "status", "rivet", "post"))
        prompts = json.loads(path.with_name("prompt-set.json").read_text(encoding="utf8"))
        design = prompts[prompts["current_art"]]["presets"][preset]
        self.waterworks = {}
        self.basin_fit = design["basin_fit"]
        self.cells_in_sheet = {}
        sources = []
        for art in [design, *design["shoulder_paint"]]:
            source = path.with_name(art["paint"])
            sha = hashlib.sha256(source.read_bytes()).hexdigest()
            if sha != art["sha256"]:
                raise ValueError(f"{preset}: registered ImageGen paint changed: {source.name}")
            with Image.open(source) as raw:
                if raw.mode != "RGBA" or raw.getchannel("A").getextrema() != (0, 255):
                    raise ValueError(f"{preset}: expected transparent ImageGen paint")
                sheet = plague_colours(raw)
            self.waterworks.update({name: sheet.crop(box) for name, box in art["cells"].items()})
            self.cells_in_sheet.update(art["cells"])
            sources.append(dict(file=source.name, sha256=sha, cells=art["cells"]))
        self.record["waterworks"] = dict(sources=sources, hands_per_pool=design["hands_per_pool"], shoulder_boxes={})
        if "jamb_side_stream" in design:
            registration = design["jamb_side_stream"]
            jamb = self.waterworks["surround"]
            stream = self.waterworks["divider"].crop(registration["divider_crop"])
            x0, x1 = registration["jamb_columns"]
            stream = stream.resize((x1-x0, jamb.height), Image.Resampling.LANCZOS)
            jamb.paste(stream, (x0, 0))
            self.record["waterworks"]["jamb_side_stream"] = registration
        geometry = GEOM[preset]
        border = geometry["border"]
        height = geometry["status"][1] - geometry["surface_bounds"]["split"] - 2*border
        self.shaft = fit_pillar(self.waterworks["divider"], 2*border+2, height)

    def strip(self, name, height, period, *, join_status=False):
        return violet_stone(super().strip(name, height, period, join_status=join_status))

    def rivet(self, side):
        return violet_stone(super().rivet(side))

    def upright(self, width, height):
        if self.shaft.size != (width, height):
            raise ValueError(f"{self.preset}: divider registration does not match the native shaft")
        return np.asarray(self.shaft)

    def finial(self, location, width, height):
        if location == "top":
            return self.shaft.crop((0, 0, width, height)).convert("RGBA")
        # The dark foot sits on the lower chat rail. Above the rail the overlay
        # must continue the same final shaft rows as the shared joint underneath.
        mask = super().finial(location, width, height).getchannel("A")
        stone = self.waterworks["divider"]
        foot = stone.crop((0, round(stone.height*.91), stone.width, stone.height))
        image = foot.resize((width, height), Image.Resampling.LANCZOS).convert("RGBA")
        edge = GEOM[self.preset]["border"]
        image.paste(self.shaft.crop((0, self.shaft.height-edge, self.shaft.width, self.shaft.height)),
                    ((width-self.shaft.width)//2, 0))
        image.putalpha(mask)
        return image

    def pools(self, geometry):
        top = geometry["surface_bounds"]["top"]
        split = geometry["surface_bounds"]["split"]
        seat = geometry["ribbon"][1]
        span = int(geometry["desired_surround_outer"][0])
        result = {}
        for side in ("left", "right"):
            pool = fit_pool(self.waterworks[side], self.cells_in_sheet[side], side, span, self.basin_fit[side])
            y = seat-top-pool.height
            canvas = Image.new("RGBA", (span, split-top))
            canvas.alpha_composite(pool, (0, y))
            result[side] = canvas
            world_x = 0 if side == "left" else geometry["screen"][0]-span
            self.record["waterworks"]["shoulder_boxes"][side] = [world_x, top+y, world_x+pool.width, seat]
        return result


def clad_surround(pack, geometry, atlas):
    border = geometry["border"]
    left, top, right, bottom = map(int, geometry["desired_surround_outer"])
    period = geometry["part_sizes"]["edge"]
    run = bottom-top-2*border
    unique = min(run, period)
    face = fit_pillar(atlas.waterworks["surround"], border, border+unique)
    for side, corner in (("left", "tl"), ("right", "tr")):
        painted = face if side == "left" else face.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        contrast = .58 if atlas.preset == "fhd" else .86
        pixels = np.rint(22 + contrast*(np.asarray(painted, dtype=float)-22)).astype(np.uint8)
        overlap = run-unique
        if overlap:
            # These same stone rows occur beneath the cap and again at the foot.
            # Reserve them for a subdued wet track. The source's large drops
            # and its overflowing lip each appear only once in the live column.
            dry = np.median(pixels[-max(2, border//4):], axis=0)
            start = border-2
            entering = pixels[border:border+overlap].astype(float)
            centre = np.median(entering[:, :, 1]-entering[:, :, 0], axis=0).argmax()
            strand = np.exp(-((np.arange(border)-centre)/.9)**2)
            strength = .10 + np.linspace(.72, .23, overlap)[:, None]*strand
            lead = np.vstack([(1+strength[0])/2, strength[0]])
            exit_blend = np.linspace(strength[-1], np.ones(border), border)
            blend = np.vstack([lead, strength, exit_blend])[:, :, None]
            stop = start+len(blend)
            pixels[start:stop] = np.rint(pixels[start:stop]*blend + dry*(1-blend))
        cap = np.array(pack["parts"]["surround_corner_"+corner])
        # The inner column joins the horizontal coping. Keep that exact
        # stone profile and blend into the top lip across its last few texels.
        mix = np.clip(np.arange(border)[::-1]/max(1, border//4), 0, 1)
        if side == "right":
            mix = mix[::-1]
        factor = mix[None, :, None]
        cap[:border, :border, :3] = np.rint(pixels[:border]*factor + cap[:border, :border, :3]*(1-factor))
        pack["parts"]["surround_corner_"+corner] = Image.fromarray(cap)
        tile = np.array(pack["parts"]["surround_edge_"+side])
        body = pixels[border:].copy()
        body[0] = cap[border-1, :border, :3]
        tile[:unique, :border, :3] = body
        # Lua repeats the first 16 rows at UHD. Wrap the stone under the drops
        # to its entering strands without introducing a second carved cap.
        if run >= period:
            start = period-border
            weight = np.linspace(0, 1, border)[:, None, None]
            tile[start:period, :border, :3] = np.rint(body[start:]*(1-weight) + body[:border][::-1]*weight)
        else:
            weight = np.linspace(0, 1, period-unique+1)[1:, None, None]
            tile[unique:period, :border, :3] = np.rint(body[-1]*(1-weight) + body[0]*weight)
        pack["parts"]["surround_edge_"+side] = Image.fromarray(tile)
    atlas.record["waterworks"]["surround"] = dict(visible_edge_rows=run, native_tile_rows=period, cap_rows=border,
                                                   left_x=left, right_x=right-border, width=border)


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
    # Register the violet stone to the approved horizontal light profile.
    preset = pack["record"]["preset"]
    with Image.open(output_for("undead")/f"{preset}-rails-0256-1x.png") as reference:
        reviewed = np.asarray(reference)[8:8+height, :, :3]
        row_light = np.median(reviewed @ [.2126, .7152, .0722], axis=1)
    offset = np.rint(row_light-np.median(material @ [.2126, .7152, .0722], axis=1))
    material = np.uint8(np.clip(material.astype(float)+offset[:, None, None], 0, 255))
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
                                             native_period=period, max_grain_offset=2, tile_world_origin_x=origin,
                                             reviewed_row_luma_offset=offset.astype(int).tolist()))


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
    geometry = GEOM[preset]
    atlas = UndercityAtlas(preset)
    pack = pack_imagegen_preset(theme, preset, chat, atlas=atlas, corners=atlas.pools(geometry))
    clad_surround(pack, geometry, atlas)
    grain = stone_grain(atlas, geometry["border"], geometry["part_sizes"]["fill"])
    straighten_bottom(pack, geometry, grain)
    finish_chat_top(pack, geometry, grain)
    return pack


def native_details(out, preset, geometry):
    left, upper, right, _ = map(int, geometry["desired_surround_outer"])
    top = geometry["surface_bounds"]["top"]
    split = geometry["surface_bounds"]["split"]
    border = geometry["border"]
    width = geometry["screen"][0]
    boxes = json.loads((out/"native-sources.json").read_text(encoding="utf8"))
    shoulders = next(r["waterworks"]["shoulder_boxes"] for r in boxes if r["preset"] == preset)
    with Image.open(out/f"{preset}-gameplay-sample.png") as frame:
        for side, x0, x1 in (("left", 0, left+12*border), ("right", right-12*border, width)):
            crop_top = max(top, min(upper-2*border, shoulders[side][1]-border))
            save_image(out/f"{preset}-corner-{side}-1x.png",
                       frame.crop((x0, crop_top-top, x1, split+6*border-top)))
        centre = geometry["joints"][0]
        save_image(out/f"{preset}-divider-1x.png", frame.crop((centre-7*border, geometry["ribbon"][1]-top,
                                                               centre+7*border, geometry["status"][3]-top)))


if __name__ == "__main__":
    build = build_imagegen("undead", "#101211", pack_preset=pack_preset)
    for preset, geometry in GEOM.items():
        native_details(build["output"], preset, geometry)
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
