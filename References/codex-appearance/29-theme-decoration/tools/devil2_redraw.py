"""Ship Devil2's captured weapons and rail, with the shoulder plate removed from its end caps."""
import hashlib
import json
import subprocess
import sys

import numpy as np
from PIL import Image

import native_redraw as native
from chat_top_rail import extend
from split_weapon_redraw import BLADE_START, KEPT_SCALE_PRESETS, PRE_R356

HERE, ROOT = native.HERE, native.ROOT
REVISION = "d4bcae92"
STAGE = HERE / "devil2-staging"
OUT = HERE / "faction-redraw/devil2"


def committed(path, revision):
    return subprocess.check_output(["git", "-C", str(ROOT), "show",
                                    revision+":"+path.relative_to(ROOT).as_posix()])


def read_image(path):
    with Image.open(path) as image:
        return image.convert("RGBA")


def hammer_mount(preset):
    theme, revision, name, source, side = "horde", "6c1ea488", "doomhammer", "doomhammer-upper.png", "left"
    folder = native.output_for(theme)
    image_path = folder/f"{preset}-round2-weapon-{side}.png"
    record_path = folder/"round2-sources.json"
    if image_path.read_bytes() != committed(image_path, revision):
        raise ValueError(f"{theme}/{preset}: weapon pixels differ from the approved mount")
    def placement(records):
        return next(r["weapon"]["native_placements"][side] for r in records if r["preset"] == preset)
    approved = placement(json.loads(committed(record_path, revision)))
    current = placement(json.loads(record_path.read_bytes()))
    if current != approved:
        raise ValueError(f"{theme}/{preset}: weapon registration differs from the approved mount")
    facts = dict(current, source=source, sha256=hashlib.sha256((HERE/"Codex/weapons"/source).read_bytes()).hexdigest(),
                 reference_theme=theme, reference_revision=revision,
                 reference_layer=image_path.relative_to(ROOT).as_posix())
    return name, read_image(image_path), facts


def blade_fit(bounds, outer, width):
    """Largest uniform scale that puts source column BLADE_START at the surround's outer edge
    and keeps the whole sword on screen."""
    scale = (width-outer)/(bounds[2]-BLADE_START)
    while True:
        size = tuple(round(n*scale) for n in (bounds[2]-bounds[0], bounds[3]-bounds[1]))
        x = outer-round((BLADE_START-bounds[0])*scale)
        if x+size[0] <= width:
            return scale, x, size
        scale -= 1e-4


def kept_fit(preset, bounds, width):
    """Scale recorded at PRE_R356, with the sword's last column on the last screen column."""
    record = json.loads(committed(OUT/"weapon-registration.json", PRE_R356))
    scale = record["presets"][preset]["right"]["shalamayne"]["uniform_scale"]
    size = tuple(round(n*scale) for n in (bounds[2]-bounds[0], bounds[3]-bounds[1]))
    return scale, width-size[0], size


def under_frame_cleared(weapon, x, g):
    """Clear every texel left of the surround's outer right edge, at every height, so neither the
    gaps between buttons nor the space above the roof show the hilt. Returns the layer and count."""
    right = int(g["desired_surround_outer"][2])
    pixels = np.array(weapon)
    cols = slice(0, max(0, right-x))
    cleared = int(np.count_nonzero(pixels[:, cols, 3]))
    pixels[:, cols] = 0
    return Image.fromarray(pixels), cleared


def sword_mount(preset):
    g = native.GEOM[preset]
    width, height = g["screen"]
    outer = int(g["desired_surround_outer"][2])
    seat = g["ribbon"][1]
    cut = json.loads((HERE/"Codex/weapons/registration.json").read_bytes())["weapons"]["shalamayne"]["r301"]["cutouts"]["lower"]
    path = HERE/"Codex/weapons"/cut["file"]
    raw = read_image(path).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    if hashlib.sha256(path.read_bytes()).hexdigest() != cut["sha256"]:
        raise ValueError("Lower Shalamayne cut differs from the registered capture")
    bounds = raw.getchannel("A").getbbox()
    kept = preset in KEPT_SCALE_PRESETS
    scale, x, size = kept_fit(preset, bounds, width) if kept else blade_fit(bounds, outer, width)
    subject = raw.crop(bounds)
    weapon = subject.resize(size, Image.Resampling.LANCZOS)
    if weapon.getchannel("A").getbbox() != (0, 0, *size):
        raise ValueError("Native sword has an empty margin at a registered landmark")
    y = seat-weapon.height
    blade_x = x+round((BLADE_START-bounds[0])*scale)
    if x >= outer or x+size[0] != width or (blade_x > outer if kept else blade_x != outer):
        raise ValueError(f"{preset}: sword does not follow its scale rule")
    weapon, cleared = under_frame_cleared(weapon, x, g)
    filename = f"{preset}-shalamayne-right.png"
    native.save_image(OUT/filename, weapon)
    facts = dict(source=path.name, sha256=cut["sha256"], source_half="lower", transform="flip-top-bottom",
                 flipped_alpha_bounds=list(bounds), source_blade_start_x=BLADE_START, uniform_scale=scale,
                 world_xy=[x,y], mount_xy=[x,y], native_half_size=list(size), native_layer=filename,
                 cut_face="bottom", cut_face_y=seat, blade_start_world_x=blade_x, tip_world_x=x+size[0]-1,
                 screen_last_x=width-1, tucked_width=outer-x, clipped_width_px=0, clipped_alpha_texels=0,
                 under_frame_cleared_texels=cleared,
                 **(dict(scale_rule="kept_pre_r356", scale_source_revision=PRE_R356,
                         scale_constraint="scale recorded at "+PRE_R356+"; blade tip on the last screen column; "
                                          "everything left of the surround's outer edge cleared") if kept else
                    dict(scale_rule="blade_start_at_outer_edge",
                         scale_constraint="blade start (source column 272, first column past the gold guard) at the "
                                          "surround's outer edge; blade tip on the last screen column; uniform scale")))
    return "shalamayne", weapon, facts


def rail_layer(preset):
    g = native.GEOM[preset]
    width = g["screen"][0]
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    left, _, right, bottom = map(int, g["desired_surround_outer"])
    b = g["border"]
    plate = Image.new("RGBA", (width, split-top))
    tile = read_image(native.runtime.APPEARANCE/f"Themes/devil/Parts/{preset}/surround_edge_bottom.tga")
    plate = extend(plate, (0, top), g, tile)
    for x in (left, right-b):
        phase = (np.arange(x, x+b)-left-b) % g["part_sizes"]["edge"]
        plate.paste(Image.fromarray(np.asarray(tile)[:b, phase]), (x, bottom-b-top))
    return plate


def stage_mount(preset, side, plate, weapon, facts):
    g = native.GEOM[preset]
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    left, roof, right, _ = map(int, g["desired_surround_outer"])
    x, y = facts["mount_xy"]
    full = plate.copy()
    full.alpha_composite(weapon, (x, y-top))
    mask = Image.new("L", full.size)
    mask.paste(weapon.getchannel("A"), (x, y-top))
    upper = min(y, roof)
    if side == "left":
        start, stop = 0, max(left+g["border"], x+weapon.width)
    else:
        start, stop = min(right-g["border"], x), full.width
    limit = min(stop-start, native.LIMITS[preset]) if side == "left" else stop-start
    end_x = start if side == "left" else stop-limit
    end = full.crop((end_x, upper-top, end_x+limit, split-top))
    # The continuous left mitre goes on its own gated patch where the end page contains the corner.
    separate_lip = side=="left" and stop-start <= limit
    if separate_lip:
        b = g["border"]
        bottom = int(g["desired_surround_outer"][3])
        end.paste((0,0,0,0),(left-end_x,bottom-b-upper,left+b-end_x,bottom-upper))
    entry, padded = native.packed_ornament("devil2", preset, "end_"+side, end,
                                           [0 if side == "left" else -limit, upper-split])
    if side == "right":
        entry["layer"] = "below_surround_and_buttons"
    native.write(native.runtime.APPEARANCE/entry["file"], native.runtime.hud_parts.tga_bytes(padded))
    joins = []
    if side == "right" or separate_lip:
        # This opaque rail patch belongs to the foreground at the old mitred
        # corner. Its first row is below the sword's last visible pixel.
        b = g["border"]
        bottom = int(g["desired_surround_outer"][3])
        corner_x = right-b if side=="right" else left
        filename = f"{preset}-proposal-join-{side}.png"
        join = plate.crop((corner_x, bottom-b-top, corner_x+b, bottom-top))
        native.save_image(OUT/filename, join)
        joins.append(dict(file=filename, side=side, x=corner_x, y=bottom-b, width=b, height=b,
                          layer="foreground_rail"))
    elif stop-start > limit:
        lo, hi = start+limit, stop
        filename = f"{preset}-proposal-join-{side}.png"
        join = full.crop((lo, upper-top, hi, split-top))
        native.save_image(OUT/filename, join)
        joins.append(dict(file=filename, side=side, x=lo, y=upper, width=join.width, height=join.height))
    return entry, joins, mask


def build():
    manifest_path = HERE/"ornaments.json"
    manifest = json.loads(manifest_path.read_bytes())
    devil = json.loads(committed(manifest_path, REVISION))["themes"]["devil"]
    if manifest["themes"]["devil"] != devil:
        raise ValueError("The shipped Devil ornament placement differs from its approved revision")
    proof = dict(approved_revision=REVISION, layout_theme="devil2", staged_parts={}, presets={}, proposals={})
    entries = {}
    for preset, g in native.GEOM.items():
        folder = native.runtime.APPEARANCE/f"Themes/devil/Parts/{preset}"
        targets = sorted(folder.glob("*.tga"))
        if len(targets) != 16:
            raise ValueError("Incomplete approved Devil part inventory")
        for part in targets:
            raw = committed(part, REVISION)
            if raw != part.read_bytes():
                raise ValueError(f"Approved Devil part differs: {part}")
            target = native.runtime.APPEARANCE/f"Themes/devil2/Parts/{preset}"/part.name
            if part.stem in ("band_cap_left", "band_cap_right"):
                pixels = np.array(read_image(part))
                rail = g["ribbon"][1] - g["surface_bounds"]["top"]
                pixels[:rail, :, 3] = 0
                raw = native.runtime.hud_parts.tga_bytes(Image.fromarray(pixels))
                native.write(target, raw)
            elif target.read_bytes() != raw:
                raise ValueError(f"Devil2 Part is no longer byte-identical to the approved Devil Part: {part}")
            proof["staged_parts"][f"{preset}/{part.name}"] = hashlib.sha256(raw).hexdigest()
        plate = rail_layer(preset)
        entries[preset], proof["presets"][preset], proof["proposals"][preset] = [], {}, []
        for side, mount in (("left", hammer_mount), ("right", sword_mount)):
            name, weapon, facts = mount(preset)
            entry, joins_out, mask = stage_mount(preset, side, plate, weapon, facts)
            entries[preset].append(entry)
            proof["proposals"][preset].extend(joins_out)
            filename = f"{preset}-{name}-mask-{side}.png"
            native.save_image(OUT/filename, mask)
            native.save_image(OUT/f"{preset}-weapon-mask-{side}.png", mask)
            facts.update(weapon_mask=filename, mask_origin=[0, g["surface_bounds"]["top"]])
            proof["presets"][preset][side] = {name: facts}
    native.write_json(OUT/"weapon-registration.json", proof)
    manifest["themes"]["devil2"] = entries
    native.write_json(manifest_path, manifest)
    subprocess.run([sys.executable,"-I",str(ROOT/"Collection/tools/ornaments_data.py"),"--themes","devil2"],check=True)
    tree = native.runtime.APPEARANCE/"Themes/devil2"
    for file in tree.rglob("*.tga"):
        native.write(STAGE/"Themes/devil2"/file.relative_to(tree), file.read_bytes())
    from shipped_ornament_samples import render
    render("devil2")
    print("Shipped devil2 weapons and rail; mirrored native parts and all generated joins.")


if __name__ == "__main__":
    build()
