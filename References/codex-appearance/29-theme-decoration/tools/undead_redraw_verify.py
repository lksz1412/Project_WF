"""Measure the shipped Forsaken stonework and its continuous bottom rail."""
import io
import json
import sys

import numpy as np
from PIL import Image

from native_redraw import HERE, ROOT, complete_layer, output_for
from native_redraw_verify import digest, main, old_bytes, rectangle


def check_windows(checks, layer, geometry):
    # Inspect each lancet on the shipped end ornament, clear of the 15 px connector.
    top = geometry["surface_bounds"]["top"]
    y = geometry["ribbon"][1]-43
    right = int(geometry["desired_surround_outer"][2])
    for side, centre in (("left", 192), ("right", right+35)):
        box = [centre-10, y, centre+11, y+35]
        pixels = rectangle(layer, box, top)
        light = pixels[:, :, :3] @ [.2126, .7152, .0722]
        # Measure the two lit jambs at the point, down the arch and twice on the straight legs.
        rows = light[[5, 9, 19, 27]]
        left_rim = rows[:, :10].argmax(axis=1)
        right_rim = 10 + rows[:, 10:].argmax(axis=1)
        widths = right_rim-left_rim
        rim = np.minimum(rows[np.arange(4), left_rim], rows[np.arange(4), right_rim])
        recess_contrast = float((rim-rows[:, 10]).min())
        sill_contrast = float(light[31, 5:16].mean()-light[27, 5:16].mean())
        straight = max(abs(left_rim[3]-left_rim[2]), abs(right_rim[3]-right_rim[2])) <= 2
        ok = (widths[0]+3 <= widths[1] and widths[1]+2 <= widths[2] and straight
              and recess_contrast >= 30 and sill_contrast >= 30 and pixels[:, :, 3].min() >= 230)
        checks.add("qhd-pointed-window-"+side, ok,
                   dict(world_box=box, sampled_y=[y+k for k in (5, 9, 19, 27)],
                        rim_separation_px=widths.tolist(), min_rim_minus_recess_luma=recess_contrast,
                        sill_minus_recess_luma=sill_contrast, alpha_min=int(pixels[:, :, 3].min())),
                   "two lit sides widen from the pointed crown into parallel jambs above a continuous sill")


def rail_signal(pixels, first_y, probes):
    rgb = pixels[:, :, :3].astype(float)
    light = rgb @ [.2126, .7152, .0722]
    # Median by world x mod 64 captures repeated dots and their harmonics. The
    # Fourier amplitude of the mean by phase measures the 64 px wave itself.
    cycles = light.reshape(len(light), -1, 64)
    phases = np.median(cycles, axis=1)
    fundamental = 2*np.abs(np.fft.rfft(cycles.mean(axis=1), axis=1)[:, 1])/64
    signal = dict(phase64_luma_span=np.ptp(phases, axis=1).round(6).tolist(),
                  fundamental64_luma_amplitude=fundamental.round(6).tolist(),
                  row_luma_std=light.std(axis=1).round(6).tolist(),
                  row_max_rgb_std=rgb.std(axis=1).max(axis=1).round(6).tolist(),
                  row_max_rgb_span=np.ptp(rgb, axis=1).max(axis=1).astype(int).tolist())
    if probes:
        signal["reported_dots"] = []
        for y, x in probes:
            row = y-first_y
            residual = phases[row, x]-np.median(light[row])
            signal["reported_dots"].append(dict(world_y=y, world_x_mod64=x,
                                                phase_minus_row_median_luma=round(float(residual), 6)))
    return signal


def check_rails(checks, preset, geometry, layer, fingerprints):
    folder = output_for("undead")
    bottom = int(geometry["desired_surround_outer"][3])
    border = geometry["border"]
    split, top = geometry["surface_bounds"]["split"], geometry["surface_bounds"]["top"]
    first_y, end_y = bottom-border-8, split+border+8
    current = rectangle(layer, (0, first_y, layer.width, end_y), top)
    before_path = folder/f"{preset}-rails-0256-1x.png"
    proof_path = folder/f"{preset}-rails-1x.png"
    for path in (before_path, proof_path):
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
    with Image.open(before_path) as reference, Image.open(proof_path) as pair:
        before = np.array(reference.convert("RGBA"))
        proof = np.asarray(pair.convert("RGBA"))
    if before.shape != current.shape:
        raise ValueError(f"{preset}: 02:56 reference is not the full-width native rail crop")
    proof_matches = (len(proof) == 2*len(current)+4 and np.array_equal(proof[:len(current)], before)
                     and np.array_equal(proof[len(current)+4:], current))
    context_matches = np.array_equal(before[:8], current[:8]) and np.array_equal(before[-8:], current[-8:])
    checks.add(preset+"-native-rail-comparison", proof_matches and context_matches,
               dict(world_box=[0, first_y, layer.width, end_y], before_0256=before_path.name, comparison=proof_path.name,
                    unscaled_pair_matches=proof_matches, adjacent_context_matches=context_matches),
               "02:56 above the current Lua composite, separated by four pixels, with eight context rows on each side")

    for name, y0, y1 in (("straight-surround-bottom", bottom-border, bottom), ("chat-top-64px-repeat", bottom, split+border)):
        surround = name == "straight-surround-bottom"
        probes = [(860, 34), (861, 31)] if preset == "fhd" and not surround else []
        earlier, later = before[y0-first_y:y1-first_y], current[y0-first_y:y1-first_y]
        old = rail_signal(earlier, y0, probes)
        new = rail_signal(later, y0, probes)
        median_shift = np.abs(np.median(earlier[:, :, :3], axis=1)-np.median(later[:, :, :3], axis=1)).max()
        alpha_min = int(later[:, :, 3].min())
        span_limit = 4 if surround else 2
        ok = (alpha_min == 255 and median_shift <= 1 and max(new["row_max_rgb_span"]) <= 4
              and max(new["phase64_luma_span"]) <= span_limit and max(new["fundamental64_luma_amplitude"]) <= .5)
        limits = dict(method="Luma uses 0.2126R + 0.7152G + 0.0722B. Each row records the span of its 64 phase "
                             "medians and the Fourier peak amplitude at 1/64 cycles per pixel.",
                      phase64_luma_span_max=span_limit, fundamental64_luma_amplitude_max=.5, row_rgb_span_max=4,
                      max_row_median_rgb_change=1, alpha_min=255)
        if surround:
            ok = ok and min(new["row_luma_std"]) > 0 and max(new["row_max_rgb_std"]) <= 4
            limits.update(row_luma_std_must_be_positive=True, row_max_rgb_std=4)
        checks.add(preset+"-"+name, ok,
                   dict(world_box=[0, y0, layer.width, y1], first_world_y=y0, cycles_per_row=layer.width//64,
                        before_0256=old, after=new, max_row_median_rgb_change=float(median_shift), alpha_min=alpha_min),
                   limits)


def check_undead(checks, geometry, fingerprints):
    manifest = json.loads((HERE/"ornaments.json").read_text(encoding="utf8"))["themes"]["undead"]
    for preset, g in geometry.items():
        _, layer = complete_layer("undead", preset, manifest[preset], output_for("undead"))
        check_rails(checks, preset, g, layer, fingerprints)
        if preset == "qhd":
            check_windows(checks, layer, g)

    # The previous review also fixes the alpha of painted ends and proposed connectors.
    revision = "910f4e87"
    differences = {}
    for name in fingerprints:
        path = ROOT/name
        if path.suffix == ".tga" or "-proposal-join-" in path.name:
            with Image.open(path) as current, Image.open(io.BytesIO(old_bytes(path, revision))) as previous:
                actual = np.asarray(current.getchannel("A"))
                original = np.asarray(previous.getchannel("A"))
                differences[name] = int(np.count_nonzero(actual != original)) if actual.shape == original.shape else None
    checks.add("undead-reviewed-alpha", bool(differences) and all(n == 0 for n in differences.values()),
               dict(revision=revision, images_compared=len(differences), changed_alpha_pixels=differences),
               "all shipped parts, ornaments and proposal joins have the reviewed dimensions and per-pixel alpha")


if __name__ == "__main__":
    sys.exit(main("undead", additional_checks=check_undead))
