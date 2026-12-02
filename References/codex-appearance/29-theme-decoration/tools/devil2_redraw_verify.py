"""Measure staged Devil2 bytes using the approved Devil production Lua layout."""
import argparse
import io
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image
from chat_top_rail import extend

import native_redraw_verify as native

HERE = native.HERE
STAGE = HERE / "devil2-staging"
FOLDER = HERE / "faction-redraw/devil2"
APPROVED = "d4bcae92"
WIDTHS = {"fhd": [4, 6], "qhd": [6, 8], "uhd": [8, 12]}


def image_bytes(data):
    with Image.open(io.BytesIO(data)) as image:
        return image.convert("RGBA")


def approved_image(path):
    return image_bytes(native.old_bytes(path, APPROVED))


def alpha_difference(first, second):
    if first.size != second.size:
        return None
    return int(np.count_nonzero(np.asarray(first)[:, :, 3] != np.asarray(second)[:, :, 3]))


def support(geometry, side, entry, end, proposal=None):
    width = int(geometry["desired_surround_outer"][0])
    y = int(geometry["desired_surround_outer"][1])
    height = geometry["surface_bounds"]["split"]-y
    origin = 0 if side == "left" else geometry["screen"][0]-width
    canvas = Image.new("RGBA", (width, height))
    x0, y0 = native.ornament_position(entry, geometry)
    canvas.alpha_composite(end.crop((0, 0, entry["width"], entry["height"])), (x0-origin, y0-y))
    if proposal is not None:
        canvas.alpha_composite(proposal, (entry["width"] if side == "left" else width-entry["width"]-proposal.width, 0))
    return canvas


def transparent_fraction(layer, geometry):
    top = geometry["surface_bounds"]["top"]
    end = geometry["ribbon"][1]-top
    body = np.asarray(layer)[:end, :, 3]
    mask = np.ones(body.shape, dtype=bool)
    x1, y1, x2, y2 = map(int, geometry["desired_surround_outer"])
    mask[max(0, y1-top):min(end, y2-top), x1:x2] = False
    clear, total = int(np.count_nonzero(body[mask] == 0)), int(mask.sum())
    return dict(transparent_pixels=clear, total_pixels=total, fraction=clear/total)


def extra_checks(checks, geometry, fingerprints):
    manifest_path = HERE / "ornaments.json"
    old_manifest = json.loads(native.old_bytes(manifest_path, APPROVED))["themes"]["devil"]
    current_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))["themes"]["devil2"]
    registration_path = FOLDER / "weapon-registration.json"
    try:
        registration = json.loads(registration_path.read_text(encoding="utf-8"))
        fingerprints[registration_path.relative_to(native.ROOT).as_posix()] = native.digest(registration_path.read_bytes())
        checks.add("weapon-registration-present", True, str(registration_path), "actual native weapon registration record")
    except (OSError, ValueError) as error:
        registration = {}
        checks.add("weapon-registration-present", False, str(error), "actual native weapon registration record")
    parts_count, raw_equal_approved, raw_equal_shipped = 0, 0, 0
    result = dict(approved_revision=APPROVED, layout_theme="devil", registered=False, presets={})
    table = native.runtime.hud_parts.load_parts()
    for preset in native.PRESETS:
        try:
            v = geometry[preset]
            base_images = {}
            for name in table["required"]:
                stage_path = STAGE / f"Themes/devil2/Parts/{preset}/{name}.tga"
                base_path = native.APPEARANCE / f"Themes/devil/Parts/{preset}/{name}.tga"
                current, approved, shipped = stage_path.read_bytes(), native.old_bytes(base_path, APPROVED), base_path.read_bytes()
                equal_approved, equal_shipped = current == approved, current == shipped
                parts_count += 1
                raw_equal_approved += int(equal_approved)
                raw_equal_shipped += int(equal_shipped)
                checks.add(f"{preset}-part-raw-bytes-{name}", equal_approved and equal_shipped,
                           dict(staged_sha256=native.digest(current), approved_sha256=native.digest(approved), shipped_sha256=native.digest(shipped),
                                equals_approved=equal_approved, equals_shipped=equal_shipped), dict(approved_revision=APPROVED, shipped_theme="devil", identical=True))
                base_images[name] = image_bytes(approved)
            placed, _, _ = native.runtime.runtime("devil", preset)
            top = v["surface_bounds"]["top"]
            base_layer = native.compose(placed, base_images, (v["screen"][0], v["screen"][1]-top), top)
            base_entries = {entry["anchor"]: entry for entry in old_manifest[preset]}
            stage_entries = {entry["anchor"]: entry for entry in current_manifest[preset]}
            checks.add(f"{preset}-approved-anchor-set", set(stage_entries) == set(base_entries), sorted(stage_entries), sorted(base_entries))
            supports = {}
            for side in ("left", "right"):
                anchor = "end_"+side
                before_entry, entry = base_entries[anchor], stage_entries[anchor]
                before_path = native.APPEARANCE / before_entry["file"]
                stage_path = STAGE / entry["file"]
                before, current = approved_image(before_path), image_bytes(stage_path.read_bytes())
                shipped = image_bytes(before_path.read_bytes())
                differences = alpha_difference(current, before), alpha_difference(current, shipped)
                positions = {key: entry[key] for key in ("width", "height", "canvas", "offset")}
                expected = {key: before_entry[key] for key in positions}
                if preset=="fhd":
                    expected["width"] += v["border"]
                    expected["canvas"] = [1 << (expected["width"]-1).bit_length(), expected["canvas"][1]]
                    expected["offset"] = [expected["offset"][0]-(v["border"] if side=="right" else 0),expected["offset"][1]]
                checks.add(f"{preset}-end-native-registration-{side}", positions == expected,
                           dict(approved_different_pixels=differences[0], shipped_different_pixels=differences[1], placement=positions),
                           dict(placement=expected, approved_revision=APPROVED, alpha_changes_checked_by_source_replay=True))
                x, y = native.ornament_position(before_entry, v)
                base_layer.alpha_composite(before.crop((0, 0, before_entry["width"], before_entry["height"])), (x, y-top))
                before_proposal = current_proposal = None
                if preset != "fhd":
                    name = f"{preset}-proposal-join-{side}.png"
                    base_path = HERE / "devil-redraw" / name
                    path = FOLDER / name
                    before_proposal = approved_image(base_path)
                    current_proposal = image_bytes(path.read_bytes())
                    shipped_proposal = image_bytes(base_path.read_bytes())
                    differences = alpha_difference(current_proposal, before_proposal), alpha_difference(current_proposal, shipped_proposal)
                    new_size = (before_proposal.width+v["border"], before_proposal.height)
                    checks.add(f"{preset}-join-native-registration-{side}", current_proposal.size==new_size and before_proposal.size==shipped_proposal.size,
                               dict(approved_different_pixels=differences[0], shipped_different_pixels=differences[1]),
                               dict(native_size=list(new_size), approved_revision=APPROVED, alpha_changes_checked_by_source_replay=True))
                    px = native.END_WIDTH[preset] if side == "left" else int(v["desired_surround_outer"][2])
                    base_layer.alpha_composite(before_proposal, (px, int(v["desired_surround_outer"][1])-top))
                supports[side] = (support(v, side, before_entry, before, before_proposal), support(v, side, entry, current, current_proposal))
            baseline_body = transparent_fraction(base_layer, v)
            staged_body = next(row["observed"] for row in checks.rows if row["check"] == preset+"-upper-body-transparent")
            checks.add(f"{preset}-upper-body-at-least-approved", staged_body["fraction"] >= baseline_body["fraction"],
                       dict(staged=staged_body, approved=baseline_body, fraction_change=staged_body["fraction"]-baseline_body["fraction"]),
                       dict(approved_revision=APPROVED, minimum_fraction=baseline_body["fraction"]))
            weapons = {}
            for side, (before, current) in supports.items():
                record = registration["presets"][preset][side]
                left = side=="left"
                width, height = before.size
                x1,y1,x2,_ = map(int,v["desired_surround_outer"])
                ox = 0 if left else x2
                support_alpha = np.asarray(base_layer.crop((ox,y1-top,ox+width,y1-top+height)))[:,:,3]
                approved_with_rail = extend(before, (ox, y1), v, base_images["surround_edge_bottom"])
                expected = approved_with_rail.copy()
                occupied = np.zeros((height,width),dtype=bool)
                details = {}
                for name in ("doomhammer","shalamayne"):
                    facts = record[name]
                    half = "upper" if left else "lower"
                    basename = "shalamayne-r301" if name == "shalamayne" else name
                    source_path = HERE/"Codex/weapons"/f"{basename}-{half}.png"
                    source = image_bytes(source_path.read_bytes())
                    if name=="shalamayne":
                        source = source.transpose(Image.Transpose.FLIP_LEFT_RIGHT if left else Image.Transpose.FLIP_TOP_BOTTOM)
                    elif not left:
                        source = source.transpose(Image.Transpose.ROTATE_180)
                    scale = facts["uniform_scale"]
                    dims = tuple(round(n*scale) for n in source.size)
                    fitted = source.resize(dims,Image.Resampling.LANCZOS)
                    dx,dy = facts["world_local_xy"]
                    original = Image.new("RGBA",before.size)
                    original.alpha_composite(fitted,(dx,dy))
                    mask = np.asarray(original)[:,:,3]
                    mask_path = FOLDER/facts["weapon_mask"]
                    with Image.open(mask_path) as m:
                        stored = np.asarray(m.convert("L"))
                    source_digest = native.digest(source_path.read_bytes())
                    fingerprints[source_path.relative_to(native.ROOT).as_posix()] = source_digest
                    fingerprints[mask_path.relative_to(native.ROOT).as_posix()] = native.digest(mask_path.read_bytes())
                    overlap = int(np.count_nonzero(occupied & (mask>0)))
                    outside = int(np.count_nonzero((mask>0) & (support_alpha==0)))
                    clipped = int(np.count_nonzero(np.asarray(fitted)[:,:,3])-np.count_nonzero(mask))
                    x = facts["sample_x"]
                    a,b = facts["sample_rows"]
                    thickness = int(np.count_nonzero(mask[a:b,x]>=128))
                    edge = np.nonzero(mask)[1]
                    hilt_gap = width-1-int(edge.max()) if left else int(edge.min())
                    rec = dict(source=source_path.name,sha256=source_digest,native_size=list(dims),uniform_scale=scale,
                               measured_thickness=thickness,thickness_range=WIDTHS[preset],overlap_pixels=overlap,
                               outside_approved_shoulder_pixels=outside,clipped_weapon_pixels=clipped,inner_tip_gap_px=hilt_gap)
                    ok = (source_digest==facts["sha256"] and list(dims)==facts["native_half_size"] and
                          facts["source_half"]==half and facts["source"]==source_path.name and
                          np.array_equal(mask,stored) and WIDTHS[preset][0]<=thickness<=WIDTHS[preset][1] and
                          thickness==b-a==facts["measured_thickness"] and overlap==outside==clipped==hilt_gap==0)
                    checks.add(f"{preset}-{side}-{name}-inlay",ok,rec,
                               "single oriented source half, actual native thickness, zero clipping, touching inner edge, inside original silhouette and disjoint")
                    expected.alpha_composite(original)
                    occupied |= mask>0
                    details[name]=rec
                different = int(np.count_nonzero(np.any(np.asarray(expected)!=np.asarray(current),axis=2)))
                different_outside = int(np.count_nonzero(np.any(np.asarray(approved_with_rail)!=np.asarray(current),axis=2)&~occupied))
                visible = support_alpha>30
                with Image.open(FOLDER/f"{preset}-weapon-mask-{side}.png") as union:
                    union_ok = np.array_equal(np.asarray(union.convert("L"))>0,occupied)
                unchanged = float(np.count_nonzero(visible & ~occupied)/np.count_nonzero(visible))
                checks.add(f"{preset}-{side}-complete-inlay-pixels",different==different_outside==0 and union_ok,
                           dict(rgba_different_from_replayed_sources=different,changed_outside_inlays=different_outside,
                                approved_visible_fraction_outside_inlays=unchanged),
                           "end TGA and joins exactly reproduce the approved shoulder, its extended bottom edge and both original captures")
                weapons[side] = details
            result["presets"][preset] = dict(approved_body=baseline_body, staged_body=staged_body, weapons=weapons)
        except (OSError, ValueError, KeyError, StopIteration, ZeroDivisionError) as error:
            checks.add(f"{preset}-devil2-special-measurement-completed", False,
                       dict(error_type=type(error).__name__, message=str(error)), "all original-byte, alpha, body and weapon measurements completed")
    checks.add("devil2-48-parts-identical", parts_count == raw_equal_approved == raw_equal_shipped == 48,
               dict(measured=parts_count, equal_approved=raw_equal_approved, equal_shipped=raw_equal_shipped),
               dict(files=48, approved_revision=APPROVED, shipped_theme="devil", raw_bytes_identical=True))
    return result


def run(output=None):
    return native.run("devil2", output, appearance=STAGE, layout_theme="devil", baseline_theme="devil",
                      artifact_dir=FOLDER, additional_checks=extra_checks)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, metavar="FILE")
    args = parser.parse_args()
    report = run(args.output)
    return 1 if report["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
