"""Stage the approved Devil plate with the registered Horde and Alliance weapon pixels."""
import hashlib
import json
import subprocess

import numpy as np
from PIL import Image

import native_redraw as native
from chat_top_rail import extend

HERE, ROOT = native.HERE, native.ROOT
REVISION = "d4bcae92"
STAGE = HERE / "devil2-staging"
OUT = HERE / "faction-redraw/devil2"
DONORS = {"left": ("horde", "6c1ea488", "doomhammer", "doomhammer-upper.png"),
          "right": ("alliance", "247b0ca8", "shalamayne", "shalamayne-r301-lower.png")}


def committed(path, revision):
    return subprocess.check_output(["git", "-C", str(ROOT), "show",
                                    revision+":"+path.relative_to(ROOT).as_posix()])


def read_image(path):
    with Image.open(path) as image:
        return image.convert("RGBA")


def faction_mount(preset, side):
    theme, revision, name, source = DONORS[side]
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


def devil_plate(preset, entries, joins):
    g = native.GEOM[preset]
    width = g["screen"][0]
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    left, _, right, bottom = map(int, g["desired_surround_outer"])
    b = g["border"]
    plate = Image.new("RGBA", (width, split-top))
    for entry in entries:
        x, y = native.product_position(entry, g)
        art = read_image(native.runtime.APPEARANCE/entry["file"])
        plate.alpha_composite(art.crop((0, 0, entry["width"], entry["height"])), (x, y-top))
    for join in joins:
        plate.alpha_composite(read_image(HERE/"devil-redraw"/join["file"]), (join["x"], join["y"]-top))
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
    limit = min(stop-start, native.LIMITS[preset])
    end_x = start if side == "left" else stop-limit
    end = full.crop((end_x, upper-top, end_x+limit, split-top))
    entry, padded = native.packed_ornament("devil2", preset, "end_"+side, end,
                                           [0 if side == "left" else -limit, upper-split])
    native.write(STAGE/entry["file"], native.runtime.hud_parts.tga_bytes(padded))
    joins = []
    if stop-start > limit:
        lo, hi = (start+limit, stop) if side == "left" else (start, stop-limit)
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
    records = json.loads((HERE/"devil-redraw/sources.json").read_bytes())
    proof = dict(approved_revision=REVISION, layout_theme="devil", staged_parts={}, presets={}, proposals={})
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
            native.write(STAGE/f"Themes/devil2/Parts/{preset}"/part.name, raw)
            proof["staged_parts"][f"{preset}/{part.name}"] = hashlib.sha256(raw).hexdigest()
        joins = next(r["proposals"] for r in records if r["preset"] == preset)
        plate = devil_plate(preset, devil[preset], joins)
        entries[preset], proof["presets"][preset], proof["proposals"][preset] = [], {}, []
        for side in DONORS:
            name, weapon, facts = faction_mount(preset, side)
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
    background = native.capture(native.CAPTURE)
    for preset in native.GEOM:
        native.previews("devil2", preset, entries[preset], OUT, background, appearance_root=STAGE, layout_theme="devil")
    print("STAGED devil2 parts=48 captured_faction_mounts=6")


if __name__ == "__main__":
    build()
