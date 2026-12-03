"""Compare the staged weapon pixels and their global coordinates to the approved factions."""
import argparse
import io
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image

import native_redraw_verify as native
from split_weapon_redraw import hammer_band

HERE = native.HERE
STAGE = HERE/"devil2-staging"
FOLDER = HERE/"faction-redraw/devil2"
DEVIL = "d4bcae92"
REFERENCES = {"left": ("horde", "6c1ea488", "doomhammer", "upper"),
              "right": ("alliance", "247b0ca8", "shalamayne", "lower")}


def rgba(data):
    with Image.open(io.BytesIO(data)) as image:
        return image.convert("RGBA")


def assembled(g, entries, joins, image_data, join_data):
    top = g["surface_bounds"]["top"]
    result = Image.new("RGBA", (g["screen"][0], g["surface_bounds"]["split"]-top))
    for entry in entries:
        x, y = native.ornament_position(entry, g)
        im = rgba(image_data(entry["file"]))
        result.alpha_composite(im.crop((0, 0, entry["width"], entry["height"])), (x, y-top))
    for join in joins:
        result.alpha_composite(rgba(join_data(join["file"])), (join["x"], join["y"]-top))
    return result


def world_box(mask, top):
    y, x = np.nonzero(mask)
    return [int(x.min()), top+int(y.min()), int(x.max())+1, top+int(y.max())+1] if x.size else None


def examine_preset(checks, preset, g, entries, baseline, approved_joins, registry, captures, fingerprints):
    width = g["screen"][0]
    top = g["surface_bounds"]["top"]
    x1, y1, x2, y2 = map(int, g["desired_surround_outer"])
    b = g["border"]
    devil_root = native.APPEARANCE/"Themes/devil/Parts"/preset
    before = assembled(g, baseline, approved_joins,
                       lambda n: native.old_bytes(native.APPEARANCE/n, DEVIL),
                       lambda n: native.old_bytes(HERE/"devil-redraw"/n, DEVIL))
    actual = assembled(g, entries, native.proposal_records("devil2", preset, g, FOLDER),
                       lambda n: (STAGE/n).read_bytes(), lambda n: (FOLDER/n).read_bytes())
    # Reconstruct the approved plate and the continuous bottom edge on the full
    # screen, independently of the staged end boxes and proposed join dimensions.
    base = np.array(before)
    placed, _, _ = native.runtime.runtime("devil", preset)
    edge = min((p for p in placed if p["part"] == "surround_edge_bottom"), key=lambda p:p["x"])
    tile = np.asarray(rgba(native.old_bytes(devil_root/"surround_edge_bottom.tga", DEVIL)))
    for start, stop in ((0, x1+b), (x2-b, width)):
        phase = (np.arange(start, stop)-int(edge["x"])) % g["part_sizes"]["edge"]
        base[y2-b-top:y2-top, start:stop] = tile[:b, phase]
    expected = Image.fromarray(base)
    staged_rgba = np.asarray(actual)
    records = registry["presets"][preset]
    required = {side: [ref[2]] for side, ref in REFERENCES.items()}
    assignment = {side: sorted(items) for side, items in records.items()}
    checks.add(f"{preset}-shoulder-weapon-assignment", assignment == required, assignment, required)
    files = sorted(p.name for p in FOLDER.glob(f"{preset}-*-mask-*.png"))
    required_files = sorted(f"{preset}-{label}-mask-{side}.png"
                            for side, (_, _, name, _) in REFERENCES.items() for label in (name, "weapon"))
    checks.add(f"{preset}-weapon-mask-inventory", files == required_files, files, required_files)
    observations = {}
    for side, (theme, revision, name, half) in REFERENCES.items():
        folder = HERE/"faction-redraw"/theme
        source_file = folder/"round2-sources.json"
        proof = next(r["weapon"] for r in json.loads(native.old_bytes(source_file, revision)) if r["preset"] == preset)
        pos = proof["native_placements"][side]
        donor_path = folder/f"{preset}-round2-weapon-{side}.png"
        raw = native.old_bytes(donor_path, revision)
        source = rgba(raw)
        ox, oy = pos["mount_xy"]
        ref = Image.new("RGBA", actual.size)
        ref.alpha_composite(source, (ox, oy-top))
        expected.alpha_composite(ref)
        pixels = np.asarray(ref)
        reference_mask = pixels[:, :, 3]
        manifest = json.loads((HERE/"ornaments.json").read_bytes())["themes"][theme][preset]
        donor_art = assembled(g, manifest, native.proposal_records(theme, preset, g, folder),
                              lambda n: (native.APPEARANCE/n).read_bytes(), lambda n: (folder/n).read_bytes())
        donor_replay = Image.new("RGBA", actual.size)
        if theme == "horde":
            base_path = folder/f"{preset}-round2-base-{side}.png"
            donor_replay.alpha_composite(rgba(native.old_bytes(base_path, revision)), (ox, oy-top))
        donor_replay.alpha_composite(ref)
        occupied = reference_mask > 0
        donor_diff = int(np.any(np.asarray(donor_art)[occupied] != np.asarray(donor_replay)[occupied], axis=1).sum())
        rec = records[side][name]
        expected_file = "doomhammer-upper.png" if side == "left" else "shalamayne-r301-lower.png"
        source_path = HERE/"Codex/weapons"/expected_file
        source_sha = native.digest(source_path.read_bytes())
        registered_sha = (captures[name]["sha256"]["upper"] if side=="left"
                          else captures[name]["r301"]["cutouts"]["lower"]["sha256"])
        mask_path = FOLDER/f"{preset}-{name}-mask-{side}.png"
        with Image.open(mask_path) as image:
            mask = np.array(image.convert("L"))
        with Image.open(FOLDER/f"{preset}-weapon-mask-{side}.png") as image:
            union_ok = np.array_equal(mask, np.asarray(image.convert("L")))
        for path in (donor_path, source_path, mask_path):
            fingerprints[path.relative_to(native.ROOT).as_posix()] = native.digest(path.read_bytes())
        alpha_delta = int(np.count_nonzero(mask != reference_mask))
        opaque = reference_mask == 255
        colour_diff = int(np.any(staged_rgba[opaque] != pixels[opaque], axis=1).sum())
        outside = int(np.count_nonzero((reference_mask > 0) & (np.asarray(before)[:, :, 3] < 230)))
        observation = dict(reference_theme=theme, reference_revision=revision, source=expected_file,
                           reference_layer_sha256=native.digest(raw), source_sha256=source_sha, uniform_scale=pos["uniform_scale"],
                           world_xy=pos["world_xy"], native_half_size=pos["native_half_size"], mask_origin=[0, top],
                           reference_world_bounds_xyxy=world_box(reference_mask, top),
                           staged_world_bounds_xyxy=world_box(mask, top), alpha_different_world_pixels=alpha_delta,
                           occupied_world_pixels=int(occupied.sum()), opaque_weapon_pixels=int(opaque.sum()),
                           different_pixels_in_shipped_faction_weapon=donor_diff,
                           different_opaque_rgba_pixels=colour_diff, outside_devil_ornament_pixels=outside)
        wx, wy = pos["world_xy"]
        if side == "left":
            w, h = pos["native_half_size"]
            measured = hammer_band(actual.crop((wx, wy-top, wx+w, wy-top+h)), side)
            landmarks = [wy+measured[0], wx+measured[2]]
            observation.update(hammer_band_top_y_end_x=landmarks, surround_top_y_outer_x=[y1, x1])
            contact_ok = landmarks == [y1, x1]
        else:
            solid = np.where(mask >= 200)[1]
            hilt = int(solid.min()) if solid.size else None
            occupied_columns = np.where(mask)[1]
            tip = int(occupied_columns.max()) if occupied_columns.size else None
            observation.update(alpha200_hilt_x=hilt, surround_outer_x=x2, visible_tip_x=tip)
            contact_ok = hilt == x2 and (preset != "uhd" or tip == width-1)
        pose_ok = (all(rec[k] == pos[k] for k in ("world_xy", "mount_xy", "native_half_size", "uniform_scale",
                                                    "source_half", "transform", "cut_face_y"))
                   and rec["reference_revision"] == revision and rec["reference_theme"] == theme
                   and rec["reference_layer"] == donor_path.relative_to(native.ROOT).as_posix()
                   and rec["source"] == expected_file and rec["source_half"] == half
                   and rec["weapon_mask"] == mask_path.name and rec["mask_origin"] == [0, top])
        checks.add(f"{preset}-{side}-{name}-faction-pixels",
                   pose_ok and contact_ok and union_ok and donor_path.read_bytes() == raw
                   and source_sha == rec["sha256"] == registered_sha and alpha_delta == colour_diff == donor_diff == 0,
                   observation, "same screen coordinates, alpha, opaque RGB, transform, scale and landmarks as the approved faction")
        observations[side] = observation
    difference = np.any(staged_rgba != np.asarray(expected), axis=2)
    expected_changes = np.any(np.asarray(expected) != base, axis=2)
    actual_changes = np.any(staged_rgba != base, axis=2)
    delta = int(difference.sum())
    changed_coordinates = int(np.count_nonzero(actual_changes != expected_changes))
    checks.add(f"{preset}-complete-staged-ornament-replay", delta == changed_coordinates == 0,
               dict(compared_screen_pixels=int(difference.size), rgba_different_pixels=delta,
                    changed_coordinate_differences=changed_coordinates, subopaque_pixels_included=True),
               "every staged TGA and proposed join pixel equals the two approved native weapons over the approved Devil plate and rail")
    return observations


def extra_checks(checks, geometry, fingerprints):
    manifest = HERE/"ornaments.json"
    previous = json.loads(native.old_bytes(manifest, DEVIL))["themes"]["devil"]
    entries = json.loads(manifest.read_bytes())["themes"]["devil2"]
    registry_path = FOLDER/"weapon-registration.json"
    registry = json.loads(registry_path.read_bytes())
    captures_path = HERE/"Codex/weapons/registration.json"
    captures = json.loads(captures_path.read_bytes())["weapons"]
    for path in (registry_path, captures_path):
        fingerprints[path.relative_to(native.ROOT).as_posix()] = native.digest(path.read_bytes())
    joins = json.loads(native.old_bytes(HERE/"devil-redraw/sources.json", DEVIL))
    result, measured, equal_bytes = {}, 0, 0
    names = native.runtime.hud_parts.load_parts()["required"]
    for preset, g in geometry.items():
        for name in names:
            part = Path(preset)/(name+".tga")
            shipped_path = native.APPEARANCE/"Themes/devil/Parts"/part
            raw = (STAGE/"Themes/devil2/Parts"/part).read_bytes()
            shipped, approved = shipped_path.read_bytes(), native.old_bytes(shipped_path, DEVIL)
            same = raw == shipped == approved
            measured += 1
            equal_bytes += int(same)
            checks.add(f"{preset}-part-raw-bytes-{name}", same and native.digest(raw)==registry["staged_parts"][part.as_posix()],
                       dict(staged_sha256=native.digest(raw), approved_sha256=native.digest(approved), shipped_sha256=native.digest(shipped)),
                       "all bytes identical to both the shipped and approved Devil part")
        result[preset] = examine_preset(checks, preset, g, entries[preset], previous[preset],
                                         next(r["proposals"] for r in joins if r["preset"] == preset),
                                         registry, captures, fingerprints)
    checks.add("devil2-48-parts-identical", measured == equal_bytes == 48,
               dict(measured=measured, equal_approved_and_shipped=equal_bytes), "48 byte-identical Parts")
    return dict(approved_revision=DEVIL, presets=result)


def run(output=None):
    return native.run("devil2", output, appearance=STAGE, layout_theme="devil", baseline_theme="devil",
                      artifact_dir=FOLDER, additional_checks=extra_checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, metavar="FILE")
    sys.exit(1 if run(parser.parse_args().output)["failed"] else 0)
