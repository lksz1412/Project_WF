"""Measure shipped native theme parts against the redraw acceptance specification."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageOps
from chat_top_rail_verify import measure as measure_chat_top

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "28-devil-structure/tools"))
import final_runtime as runtime

APPEARANCE = runtime.APPEARANCE
BASE = "9313a13a"
CREST_BASE = "feaf3e94"
PRESETS = ("fhd", "qhd", "uhd")
CHAT = {"horde": (26, 15, 11), "alliance": (42, 74, 154), "devil2": (17, 19, 20),
        "human": (16, 26, 42), "dwarf": (20, 17, 15), "gnome": (21, 17, 28),
        "nightelf": None, "troll": (15, 22, 21), "undead": (16, 18, 17),
        "skyborne": (14, 22, 34), "skyborne-horde": (22, 15, 12)}
END_WIDTH = {"fhd": 160, "qhd": 214, "uhd": 320}
DIVIDER_HALF = {"fhd": 40, "qhd": 53, "uhd": 80}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def old_bytes(path, revision=BASE):
    relative = path.relative_to(ROOT).as_posix()
    return subprocess.check_output(["git", "-C", str(ROOT), "show", revision + ":" + relative])


def artifact_folder(theme):
    if theme in ("horde", "alliance", "devil2"):
        return HERE / "faction-redraw" / theme
    if theme == "devil":
        return HERE / "devil-redraw"
    return HERE / "race-redraw" / theme


class Checks:
    def __init__(self):
        self.rows = []

    def add(self, name, passed, observed, specification):
        self.rows.append(dict(check=name, passed=bool(passed), observed=observed,
                              specification=specification))


def rectangle(image, box, top):
    x1, y1, x2, y2 = map(int, box)
    return np.asarray(image)[y1-top:y2-top, x1:x2]


def ordered(placements):
    return sorted(placements, key=lambda p: (p["frame"] == "DevilForever_CompositionSurround",
                  {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2}[p["layer"]], p["sublevel"]))


def compose(placements, images, size, top, crest=True):
    layer = Image.new("RGBA", size)
    for p in ordered(placements):
        if p["part"] == "deck_crest" and not crest:
            continue
        piece = images[p["part"]].crop((0, 0, int(p["width"]), int(p["height"])))
        layer.alpha_composite(piece, (int(p["x"]), int(p["y"])-top))
    return layer


def strip_measurements(image, size):
    pixels = np.asarray(image)[:size["height"], :size["width"]].astype(float)
    lines = np.moveaxis(pixels, 1 if size["tile"] == "x" else 0, 0)
    neighbours = np.abs(np.diff(lines, axis=0)).mean(axis=(1, 2))
    median = float(np.sort(neighbours)[len(neighbours)//2]) if len(neighbours) else 0.0
    seam = float(np.abs(lines[0]-lines[-1]).mean())
    quarters = []
    step = max(1, len(lines)//4)
    for start in range(0, len(lines)-step+1, step):
        part = lines[start:start+step]
        visible = part[:, :, 3] > 0
        if visible.any():
            quarters.append(float((part[:, :, :3] @ [.299, .587, .114])[visible].mean()))
    return dict(first_last_difference=seam, neighbour_median=median,
                seam_limit=median*2+8, quarter_brightness=quarters,
                brightness_span=max(quarters)-min(quarters) if quarters else 0.0)


def contacts(image, outer, top):
    x1, y1, x2, y2 = map(int, outer)
    pixels = np.asarray(image)
    result = {}
    for side, x in (("left", x1-1), ("right", x2)):
        alpha = pixels[y1-top:y2-top, x, 3]
        indices = np.flatnonzero(alpha >= 230)
        runs = np.split(indices, np.flatnonzero(np.diff(indices) != 1)+1) if len(indices) else []
        result[side] = dict(x=x, sampled_y=[y1, y2], opaque_pixels=int(len(indices)),
                            continuous_runs=[[int(r[0])+y1, int(r[-1])+y1+1] for r in runs],
                            run_lengths=[int(len(r)) for r in runs])
    return result


def ornament_position(entry, geometry):
    anchor = entry["anchor"]
    width = geometry["screen"][0]
    split = geometry["surface_bounds"]["split"]
    if anchor in ("end_left", "end_right"):
        base_x = width if anchor == "end_right" else 0
        base_y = split
    else:
        match = re.fullmatch(r"divider([1-4])_(top|foot)", anchor)
        if not match:
            raise ValueError("unknown ornament anchor: " + anchor)
        base_x = geometry["joints"][int(match[1])-1]
        base_y = geometry["status"][1] if match[2] == "foot" else split
    return base_x + entry["offset"][0], base_y + entry["offset"][1]


def proposal_records(theme, preset, geometry, folder):
    if theme == "devil2":
        return json.loads((folder/"weapon-registration.json").read_text(encoding="utf8"))["proposals"][preset]
    mounts = folder / "round2-sources.json"
    if theme in ("alliance", "horde") and (mounts.exists() or theme=="alliance"):
        records = json.loads((mounts if mounts.exists() else folder/"sources.json").read_text(encoding="utf-8"))
        return next(r["proposals"] for r in records if r["preset"] == preset)
    if theme not in ("alliance","horde") and (folder/"native-sources.json").is_file():
        records = json.loads((folder/"native-sources.json").read_text(encoding="utf8"))
        return next(r["proposals"] for r in records if r["preset"]==preset)
    outer = list(map(int, geometry["desired_surround_outer"]))
    width = geometry["screen"][0]
    limit = END_WIDTH[preset]
    gap = max(0, outer[0]-limit)
    if not gap:
        return []
    return [dict(file=f"{preset}-proposal-join-{side}.png", side=side,
                 x=limit if side == "left" else outer[2], y=outer[1],
                 width=gap, height=geometry["surface_bounds"]["split"]-outer[1])
            for side in ("left", "right")]


def decorations(checks, theme, preset, v, manifest, images, baseline, placed, fingerprints, appearance=None, folder=None):
    appearance = APPEARANCE if appearance is None else Path(appearance)
    folder = artifact_folder(theme) if folder is None else Path(folder)
    width, height = v["screen"]
    top, split = v["surface_bounds"]["top"], v["surface_bounds"]["split"]
    size = (width, height-top)
    added = Image.new("RGBA", size)
    ends = Image.new("RGBA", size)
    sources = []
    anchors = []
    for entry in manifest:
        anchor = entry["anchor"]
        anchors.append(anchor)
        path = appearance / entry["file"]
        errors, art = runtime.hud_parts.read_tga(path)
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
        checks.add(f"{preset}-ornament-format-{anchor}", not errors, errors, "32-bit uncompressed RGBA TGA")
        if art is None:
            raise ValueError(str(path) + ": " + "; ".join(errors))
        w, h = entry["width"], entry["height"]
        x, y = ornament_position(entry, v)
        canvas = [1 << (w-1).bit_length(), 1 << (h-1).bit_length()]
        checks.add(f"{preset}-ornament-native-{anchor}", list(art.size) == entry["canvas"] == canvas,
                   dict(actual_canvas=list(art.size), manifest_canvas=entry["canvas"], drawn=[w, h], x=x, y=y),
                   dict(canvas=canvas, resampling=False))
        a = np.array(art.getchannel("A"))
        padding = int(np.count_nonzero(a[h:])) + int(np.count_nonzero(a[:h, w:]))
        checks.add(f"{preset}-ornament-padding-{anchor}", padding == 0, padding, 0)
        tucked = theme == "devil2" and anchor == "end_right" and entry.get("layer") == "below_surround_and_buttons"
        if theme=="alliance" and Path(entry["file"]).stem=="raised_step":
            box=[0,top,width,v["desired_surround_outer"][1]]
        elif tucked:
            rightmost_cell = max(int(button["onyx_alpha"][0]) for bar in v["bars"] for button in bar["buttons"])
            box = [rightmost_cell, top, width, split+3*v["border"]]
        elif anchor.startswith("end_"):
            box = [0 if anchor == "end_left" else width-END_WIDTH[preset], top,
                   END_WIDTH[preset] if anchor == "end_left" else width, split+3*v["border"]]
        else:
            match = re.fullmatch(r"divider([1-4])_(top|foot)", anchor)
            centre = v["joints"][int(match[1])-1]
            half = DIVIDER_HALF[preset]
            ys = [v["ribbon"][1], split+3*v["border"]] if match[2] == "top" else [v["status"][1]-3*v["border"], v["status"][1]]
            box = [centre-half, ys[0], centre+half, ys[1]]
        checks.add(f"{preset}-ornament-box-{anchor}", box[0] <= x and box[1] <= y and x+w <= box[2] and y+h <= box[3],
                   [x, y, x+w, y+h], box)
        piece = art.crop((0, 0, w, h))
        sources.append((anchor, piece, x, y))
        if tucked:
            surround = [p for p in placed if p["frame"] == "DevilForever_CompositionSurround"]
            foreground = compose(surround, images, size, top).getchannel("A")
            pen = ImageDraw.Draw(foreground)
            for bar in v["bars"]:
                for button in bar["buttons"]:
                    x0,y0,x1,y1 = map(int,button["onyx_alpha"])
                    pen.rectangle((x0,y0-top,x1-1,y1-top-1), fill=255)
            coverage = foreground.crop((x,y-top,x+w,y-top+h))
            visible = piece.copy()
            visible.putalpha(ImageChops.multiply(piece.getchannel("A"), ImageOps.invert(coverage)))
            piece = visible
        added.alpha_composite(piece, (x, y-top))
        if anchor.startswith("end_"):
            ends.alpha_composite(piece, (x, y-top))
    checks.add(f"{preset}-ornament-anchor-set", {"end_left", "end_right"} <= set(anchors), anchors,
               "both screen ends are registered; a layout anchor can be shared")
    product_contact = contacts(ends, v["desired_surround_outer"], top)
    from ornament_page_checks import runtime_entries
    registered = runtime_entries(APPEARANCE,theme)[preset]
    products = {e["file"] for e in manifest}
    for join in (e for e in registered if e["file"] not in products):
        x,y = ornament_position(join,v)
        record = dict(file=join["file"], width=join["width"], height=join["height"], side=join["anchor"][4:], x=x, y=y)
        path = appearance / record["file"]
        with Image.open(path) as raw:
            art = raw.convert("RGBA").crop((0,0,join["width"],join["height"]))
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
        expected = [record["width"], record["height"]]
        checks.add(f"{preset}-proposal-native-{record['side']}", list(art.size) == expected,
                   dict(size=list(art.size), x=record["x"], y=record["y"]), dict(size=expected, resampling=False))
        added.alpha_composite(art, (record["x"], record["y"]-top))
        ends.alpha_composite(art, (record["x"], record["y"]-top))
        sources.append((record["file"], art, record["x"], record["y"]))
    measured_contact = contacts(ends, v["desired_surround_outer"], top)
    for side, observed in measured_contact.items():
        lengths = observed["run_lengths"]
        if theme == "alliance":
            x = observed["x"]
            y1, y2 = observed["sampled_y"]
            tip = np.flatnonzero(np.asarray(ends)[y1-top:y2-top, x, 3])
            observed["nonzero_tip_rows"] = (tip+y1).tolist()
        fits = len(lengths) == 1 and lengths[0] >= v["border"]
        expected = dict(alpha_at_least=230, runs=1, minimum_length=v["border"], product_only_is_gate=False)
        if theme=="alliance":
            fits=bool(lengths and max(lengths)>=v["border"])
            expected=dict(minimum_continuous_cast_contact=v["border"])
        if theme=="devil2" and side=="right":
            # The two lobes of the approved hooked sword touch a bare jamb separately.
            reg=json.loads((folder/"weapon-registration.json").read_bytes())["presets"][preset][side]["shalamayne"]
            with Image.open(folder/reg["native_layer"]) as blade:
                aa=np.asarray(blade.convert("RGBA"))[:,:,3]
            y1,y2=observed["sampled_y"]
            rows=np.arange(y1,y2)-reg["mount_xy"][1]
            x=observed["x"]-reg["mount_xy"][0]
            ink=(rows>=0)&(rows<aa.shape[0])
            signature=np.zeros(len(rows),dtype=bool)
            signature[ink]=aa[rows[ink],x]>=230
            signature[-v["border"]:]=True
            actual_mask=np.asarray(ends)[y1-top:y2-top,observed["x"],3]>=230
            fits=bool(np.array_equal(actual_mask,signature) and signature[-v["border"]:].all())
            expected=dict(captured_hook_and_continuous_rail=True,extent_rows=len(rows))
        checks.add(f"{preset}-surround-contact-{side}", fits, dict(combined=observed, product_only=product_contact[side]), expected)
    for p in placed:
        if not p["part"].startswith("band_cap_"):
            continue
        w, h = int(p["width"]), int(p["height"])
        art = images[p["part"]].crop((0, 0, w, h))
        a = np.array(art)
        rail = np.asarray(baseline["band_fill"])[0:h, :w, 3] > 0
        a[rail] = 0
        custom = Image.fromarray(a)
        added.alpha_composite(custom, (int(p["x"]), int(p["y"])-top))
        sources.append((p["part"] + "-custom-outside-baseline-rails", custom, int(p["x"]), int(p["y"])))
    protected = dict(surround=v["desired_surround_outer"], aux=v["aux"], status=v["status"])
    protected.update({name: panel["inner"] for name, panel in v["panels"].items()})
    for name, box in protected.items():
        active = rectangle(added, box, top)[:, :, 3] > 0
        corner_texels = 0
        if theme=="devil2" and name=="surround":
            b = v["border"]
            left, _, right, bottom = map(int, box)
            for x, offset in ((left,0), (right-b,right-left-b)):
                tile = np.asarray(images["surround_edge_bottom"])
                phase = (np.arange(x,x+b)-left-b) % v["part_sizes"]["edge"]
                pixels = rectangle(added,(x,bottom-b,x+b,bottom),top)
                correct = np.all(pixels==tile[:b,phase],axis=2)
                corner_texels += int(correct.sum())
                active[-b:,offset:offset+b] &= ~correct
        overlap = int(np.count_nonzero(active))
        by_source = {}
        x1, y1, x2, y2 = map(int, box)
        for label, art, x, y in sources:
            left, upper, right, lower = max(x1, x), max(y1, y), min(x2, x+art.width), min(y2, y+art.height)
            count = 0 if left >= right or upper >= lower else int(np.count_nonzero(np.asarray(art)[upper-y:lower-y, left-x:right-x, 3]))
            by_source[label] = count
        checks.add(f"{preset}-protected-{name}", overlap == 0, dict(overlap_pixels=overlap, registered_rail_replacement=corner_texels,
                   raw_coverage_by_source=by_source), dict(box=box, overlap_pixels=0))
    return added


def actual_seams(checks, preset, v, layer, placed, sizes, horizontal_bottom=None, images=None):
    pixels = np.asarray(layer).astype(float)
    top, split, b = v["surface_bounds"]["top"], v["surface_bounds"]["split"], v["border"]
    seams = []
    def across(axis, coordinate, start, end, label):
        if axis == "x":
            strip = pixels[start-top:end-top]
            neighbours = np.abs(np.diff(strip, axis=1)).mean(axis=(0, 2))
            difference = float(np.abs(strip[:, coordinate-1]-strip[:, coordinate]).mean())
        else:
            strip = pixels[:, start:end]
            neighbours = np.abs(np.diff(strip, axis=0)).mean(axis=(1, 2))
            difference = float(np.abs(strip[coordinate-top-1]-strip[coordinate-top]).mean())
        median = float(np.median(neighbours))
        seams.append(dict(label=label, axis=axis, coordinate=coordinate, span=[start, end],
                          difference=difference, neighbour_median=median, limit=median*2+8))
    for name in ("band_fill", "deck_fill", "surround_edge_top", "surround_edge_bottom", "surround_edge_left", "surround_edge_right"):
        size = sizes[name]
        axis = size["tile"]
        group = sorted((p for p in placed if p["part"] == name), key=lambda p: p[axis])
        for first, second in zip(group, group[1:]):
            coordinate = int(second[axis])
            end = first[axis] + first["width" if axis == "x" else "height"]
            checks.add(f"{preset}-tile-contiguous-{name}-{coordinate}", end == coordinate, end, coordinate)
        positions = [int(p[axis]) for p in group[1:]]
        if name in ("band_fill", "deck_fill") and group:
            positions = [int(group[0]["x"])] + positions + [int(group[-1]["x"]+group[-1]["width"])]
        for coordinate in positions:
            if name == "band_fill":
                spans = [(v["ribbon"][1], split)]
            elif name == "deck_fill":
                spans = [(split, split+b), (v["status"][1]-b, v["status"][1]), (v["status"][1], v["status"][3])]
            else:
                other, extent = ("y", "height") if axis == "x" else ("x", "width")
                spans = [(int(group[0][other]), int(group[0][other]+group[0][extent]))]
            for start, end in spans:
                across(axis, coordinate, start, end, name)
    checks.add(f"{preset}-actual-repeat-cap-seams", bool(seams) and all(s["difference"] <= s["limit"] for s in seams), seams,
               "actual adjacent RGBA mean difference <= neighbour median * 2 + 8")
    corners = []
    t=sizes["surround_corner_tl"]["width"]
    for p in placed:
        if not p["part"].startswith("surround_corner_"):
            continue
        x, y = int(p["x"]), int(p["y"])-top
        right, bottom = p["part"].endswith(("tr", "br")), p["part"].endswith(("bl", "br"))
        for axis in ("x", "y"):
            if axis == "x":
                inside, edge = (x, x-1) if right else (x+t-1, x+t)
                one, two = pixels[y:y+t, inside], pixels[y:y+t, edge]
                strip = pixels[y:y+t, x-64:x] if right else pixels[y:y+t, x+t:x+t+64]
                neighbours = np.abs(np.diff(strip, axis=1)).mean(axis=(0, 2))
            else:
                inside, edge = (y, y-1) if bottom else (y+t-1, y+t)
                one, two = pixels[inside, x:x+t], pixels[edge, x:x+t]
                length = min(64, int(v["desired_surround_outer"][3]-v["desired_surround_outer"][1])-2*t)
                strip = pixels[y-length:y, x:x+t] if bottom else pixels[y+t:y+t+length, x:x+t]
                neighbours = np.abs(np.diff(strip, axis=0)).mean(axis=(1, 2))
            median = float(np.median(neighbours))
            difference = float(np.abs(one-two).mean())
            record = dict(part=p["part"], axis=axis, raw_difference=difference, neighbour_median=median, limit=median*2+8)
            if horizontal_bottom is not None and bottom and axis=="y":
                # The vertical jamb terminates on the face of the continuous rail.
                # Compare both materials at this junction to their own native texels.
                edge = next(q for q in placed if q["part"]=="surround_edge_bottom")
                phase = (np.arange(x,x+t)-int(edge["x"])) % v["part_sizes"]["edge"]
                expected_face = horizontal_bottom[0,phase]
                jamb_name = "surround_edge_right" if right else "surround_edge_left"
                jamb = max((q for q in placed if q["part"]==jamb_name),key=lambda q:q["y"])
                expected_jamb = np.asarray(images[jamb_name])[int(jamb["height"])-1,:t]
                difference = max(float(np.abs(one-expected_face).max()), float(np.abs(two-expected_jamb).max()))
                record.update(junction="vertical jamb terminating on horizontal tile", limit=0)
            record["difference"] = difference
            corners.append(record)
    checks.add(f"{preset}-actual-surround-corner-seams", len(corners) == 8 and all(s["difference"] <= s["limit"] for s in corners), corners,
               "eight junctions: matching material across a continuous face; terminating jamb and foreground rail each match their native texture")
    shoulders = []
    for y1, y2 in ((split, split+b), (v["status"][1]-b, v["status"][1])):
        for centre in v["joints"]:
            for x in (centre-b-1, centre+b+1):
                before = len(seams)
                across("x", x, y1, y2, "joint-shoulder")
                shoulders.extend(seams[before:])
    checks.add(f"{preset}-actual-joint-rail-seams", all(s["difference"] <= s["limit"] for s in shoulders), shoulders,
               "actual joint/rail boundary difference <= neighbour median * 2 + 8")


def status_repeat(checks, theme, preset, v, placed, images, product, folder):
    """Inspect every repeat phase, including painted swatch joins inside deck_fill."""
    rect = rectangle(product, v["status"], v["surface_bounds"]["top"])
    width = rect.shape[1]
    origin = min(int(p["x"]) for p in placed if p["part"] == "deck_fill")
    period = v["part_sizes"]["fill"]
    rows = v["status"][1]-v["surface_bounds"]["split"]
    face = np.asarray(images["deck_fill"])[rows:rows+rect.shape[0], :period, :3]
    tile = face[:, (np.arange(period)-origin) % period]
    usable = np.ones(width, dtype=bool)
    for p in placed:
        if p["part"] in ("deck_joint", "rivet", "deck_cap_left", "deck_cap_right"):
            usable[int(p["x"]):int(p["x"]+p["width"])] = False
    x = np.flatnonzero(usable)
    different = int(np.any(rect[:, x, :3] != tile[:, x % period], axis=2).sum())
    # Median across the height distinguishes a vertical stripe from a single
    # scratch or a stud at one edge of the material. Test all 256 phases.
    light = tile @ [.2126, .7152, .0722]
    nearby = np.median([np.roll(light, k, axis=1) for k in (-4,-3,-2,2,3,4)], axis=0)
    profile = np.abs(np.median(light-nearby, axis=0))
    circular = np.arange(period)
    sensitive = np.minimum(circular, period-1-circular) < 4
    if theme != "devil2":
        records = json.loads((folder/"native-sources.json").read_text(encoding="utf8"))
        ops = next(r["operations"] for r in records if r["preset"] == preset)
        source_w = next(op["output_size"][0] for op in ops if op["label"] == "status" and "output_size" in op)
        start = next(op["native_window_x"] for op in ops if op["label"] == "status" and "native_window_x" in op)
        source_x = (circular+start) % source_w
        sensitive |= np.minimum(source_x,source_w-1-source_x) < 6
    cap_mismatches = {}
    if theme != "devil2":
        for p in placed:
            if p["part"] in ("deck_cap_left","deck_cap_right"):
                xx = np.arange(int(p["x"]),int(p["x"]+p["width"]))
                cap_mismatches[p["part"]] = int(np.any(rect[:,xx,:3] != tile[:,xx % period],axis=2).sum())
    bad = np.flatnonzero((profile > 12) | (sensitive & (profile > 4)))
    measured = dict(period_px=period, fill_origin_x=origin, composed_width=width,
                    composed_columns_compared=len(x), samples_per_phase_min=int(np.bincount(x%period,minlength=period).min()),
                    rgba_alpha_min=int(rect[:,:,3].min()), fill_rgb_mismatches=different, cap_rgb_mismatches=cap_mismatches,
                    peak_luma_residual=float(profile.max()), peak_near_join=float(profile[sensitive].max()),
                    luma_residual_by_world_phase=np.round(profile,3).tolist(),
                    inspected_join_phases=circular[sensitive].tolist(), failing_world_phases=bad.tolist())
    checks.add(f"{preset}-status-256px-repeat",
               measured["samples_per_phase_min"] >= 3 and not different and not any(cap_mismatches.values()) and not len(bad),
               measured, "all displayed fill phases match the native texture; coherent luma residual at most 4 at swatch joins and 12 across the tile")


def verify_preset(checks, theme, preset, v, table, manifest, fingerprints, appearance=None, layout_theme=None, baseline_theme=None, artifact_dir=None):
    appearance = APPEARANCE if appearance is None else Path(appearance)
    layout_theme = theme if layout_theme is None else layout_theme
    baseline_theme = theme if baseline_theme is None else baseline_theme
    has_crest = layout_theme not in ("devil","devil2")
    images, baseline = {}, {}
    folder = appearance / f"Themes/{theme}/Parts/{preset}"
    from shipped_ornament_samples import native_layout, extension
    declared = extension(theme)
    placed, surround, plan = native_layout(theme, preset, appearance)
    expected_names = set(plan["part_sizes"])
    native_outer = [surround["groups"][0]["outer"][k] for k in ("x1","y1","x2","y2")]
    growth = declared.get("surround",{}).get(preset,v["border"])-v["border"]
    expected_outer = [int(value+growth*sign) for value,sign in zip(v["desired_surround_outer"],(-1,-1,1,1))]
    v = dict(v,desired_surround_outer=expected_outer)
    actual_names = {p.stem for p in folder.glob("*.tga")}
    checks.add(f"{preset}-part-inventory", actual_names == expected_names, sorted(actual_names), sorted(expected_names))
    sizes = plan["part_sizes"]
    split, top = v["surface_bounds"]["split"], v["surface_bounds"]["top"]
    status_start = v["status"][1]-split
    for name in sorted(expected_names):
        path = folder / (name + ".tga")
        errors, art = runtime.hud_parts.read_tga(path)
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
        checks.add(f"{preset}-format-{name}", not errors, errors, "32-bit uncompressed RGBA TGA")
        if art is None:
            raise ValueError(str(path) + ": " + "; ".join(errors))
        images[name] = art
        size = sizes[name]
        w, h = size["width"], size["height"]
        checks.add(f"{preset}-native-{name}", art.size == (size["canvasWidth"], size["canvasHeight"]),
                   dict(canvas=list(art.size), drawn=[w, h]), dict(canvas=[size["canvasWidth"], size["canvasHeight"]], drawn=[w, h]))
        a = np.asarray(art)[:, :, 3]
        padding = int(np.count_nonzero(a[h:])) + int(np.count_nonzero(a[:h, w:]))
        checks.add(f"{preset}-padding-{name}", padding == 0, padding, 0)
        baseline_path = APPEARANCE / f"Themes/{baseline_theme}/Parts/{preset}/{name}.tga"
        if name in declared.get("parts",[]):
            if size.get("tile")=="xy":
                checks.add(f"{preset}-tile-both-axes-{name}",
                           np.array_equal(a[0],a[-1]) and np.array_equal(a[:,0],a[:,-1]),
                           dict(size=list(art.size)),"native 256px tile is continuous along both alpha boundaries")
            continue
        old = Image.open(io.BytesIO(old_bytes(baseline_path))).convert("RGBA")
        baseline[name] = old
        expected = np.asarray(old)[:, :, 3].copy()
        fixed = np.zeros_like(a, dtype=bool)
        if "pane_backing" in declared.get("parts",[]) and name in ("deck_fill","deck_cap_left","deck_cap_right"):
            expected[expected==92] = 0
        if growth and name.startswith("surround_"):
            # The extension explicitly replaces the complete surround shape and its alpha.
            expected = np.zeros_like(a)
        if name.startswith(("deck_fill", "deck_cap_", "deck_joint", "surround_")) or name == "rivet":
            fixed[:] = not (growth and name.startswith("surround_"))
            if name in ("deck_fill", "deck_cap_left", "deck_cap_right", "deck_joint"):
                fixed[status_start:h, :w] = False
            if name == "rivet" and theme == "alliance":
                expected[:] = 0
        elif name == "band_fill":
            fixed[v["ribbon"][1]-top:h, :w] = True
        count = int(np.count_nonzero((a != expected) & fixed))
        if fixed.any():
            checks.add(f"{preset}-fixed-alpha-{name}", count == 0,
                       dict(different_pixels=count, compared_pixels=int(fixed.sum())), dict(revision=BASE, different_pixels=0))
        if name in ("deck_fill", "deck_cap_left", "deck_cap_right"):
            strip = np.asarray(art)[status_start:h, :w]
            minimum = int(strip[:, :, 3].min())
            rgb = strip[:, :, :3].astype(float)/255
            linear = np.where(rgb <= .04045, rgb/12.92, ((rgb+.055)/1.055)**2.4)
            ratio = 1.05/(float(np.percentile(linear @ [.2126, .7152, .0722], 95))+.05)
            checks.add(f"{preset}-status-part-{name}", minimum == 255 and ratio >= 4.5,
                       dict(alpha_min=minimum, nonopaque_pixels=int(np.count_nonzero(strip[:, :, 3] != 255)), white_text_contrast_p95=ratio),
                       dict(alpha_min=255, white_text_contrast_p95_at_least=4.5))
        if name == "rivet":
            active = a[:h, :w]
            symmetric = np.array_equal(active, active.T) and np.array_equal(active, active[::-1]) and np.array_equal(active, active[:, ::-1])
            checks.add(f"{preset}-rivet-alpha-symmetry", symmetric, dict(horizontal=bool(np.array_equal(active, active[:, ::-1])),
                       vertical=bool(np.array_equal(active, active[::-1])), diagonal=bool(np.array_equal(active, active.T))), "all three alpha symmetries")
        if size.get("tile"):
            measure = strip_measurements(art, size)
            checks.add(f"{preset}-strip-seam-{name}", measure["first_last_difference"] <= measure["seam_limit"], measure, "first/last mean RGBA difference <= neighbour median * 2 + 8")
            checks.add(f"{preset}-strip-fours-{name}", measure["brightness_span"] <= 24, measure["quarter_brightness"], dict(maximum_span=24))
    outer = [surround["groups"][0]["outer"][k] for k in ("x1", "y1", "x2", "y2")]
    checks.add(f"{preset}-Lua-outer", len(surround["groups"]) == 1 and outer == v["desired_surround_outer"], outer, v["desired_surround_outer"])
    bounds = {k: plan["bounds"][k] for k in ("top", "split", "bottom", "width")}
    checks.add(f"{preset}-Lua-bounds", bounds == {k: v["surface_bounds"][k] for k in bounds}, bounds, {k: v["surface_bounds"][k] for k in bounds})
    coordinates = []
    for p in placed:
        s = sizes[p["part"]]
        expected = [0, p["width"]/s["canvasWidth"], 0, p["height"]/s["canvasHeight"]]
        coordinates.append(dict(part=p["part"], x=p["x"], y=p["y"], width=p["width"], height=p["height"], coords=p["coords"],
                                native=p["coords"] == expected and p["width"] <= s["width"] and p["height"] <= s["height"] and
                                all(float(p[k]).is_integer() for k in ("x", "y", "width", "height"))))
    checks.add(f"{preset}-Lua-native-placements", bool(coordinates) and all(p["native"] for p in coordinates), coordinates, "integer native texels; top-left crop without scaling")
    size = (v["screen"][0], v["screen"][1]-top)
    before_crest = compose(placed, images, size, top, crest=False)
    layer = compose(placed, images, size, top)
    status = rectangle(layer, v["status"], top)[:, :, 3]
    checks.add(f"{preset}-actual-status", int(status.min()) == 255,
               dict(alpha_min=int(status.min()), nonopaque_pixels=int(np.count_nonzero(status != 255)), layer="Lua-only-before-ornaments"),
               dict(box=v["status"], alpha_min=255))
    added = decorations(checks, theme, preset, v, manifest, images, baseline, placed, fingerprints, appearance, artifact_dir)
    chat_layer = before_crest.copy()
    chat_layer.alpha_composite(added)
    rgba = list(CHAT[theme])+[92] if CHAT.get(theme) is not None else None
    first = None
    for name in ("chat1", "chat2", "chat3"):
        pane = rectangle(chat_layer, v["panels"][name]["inner"], top)
        observed_first = pane[0, 0].tolist()
        if "pane_backing" in declared.get("parts",[]):
            tile = np.asarray(images["pane_backing"])
            yy,xx=np.indices(pane.shape[:2])
            reference=tile[yy%tile.shape[0],xx%tile.shape[1]]
            different=int(np.any(reference!=pane,axis=2).sum())
            checks.add(f"{preset}-chat-before-crest-{name}",different==0,
                       dict(different_pixels=different,alpha_range=[int(pane[:,:,3].min()),int(pane[:,:,3].max())]),
                       "every pane texel is the unscaled backing tile at the Lua panel origin")
            continue
        if theme in ("undead","dwarf"):
            if theme=="dwarf":
                from dwarf_redraw import glass_rgb as glass
            else:
                from undead_backplates import glass_rgb as glass
            left,upper,right,lower = map(int,v["panels"][name]["inner"])
            yy,xx = np.indices((lower-upper,right-left))
            expected = glass(preset,xx+left-v["part_sizes"]["cap"],yy+upper-split-v["border"])
            mismatch = int(np.any(pane[:,:,:3]!=expected,axis=2).sum())
            checks.add(f"{preset}-chat-before-crest-{name}", mismatch==0 and np.all(pane[:,:,3]==92),
                       dict(total_pixels=int(pane.shape[0]*pane.shape[1]),source_rgb_differences=mismatch,
                            native_alpha_range=[int(pane[:,:,3].min()),int(pane[:,:,3].max())],requested_alpha=150 if theme=="alliance" else 92),
                       "every frozen glass pixel equals the registered native painted material")
            continue
        if first is None:
            first = observed_first
        target = rgba if rgba is not None else first
        mismatch = int(np.count_nonzero(np.any(pane != target, axis=2)))
        checks.add(f"{preset}-chat-before-crest-{name}", mismatch == 0 and target[3] == 92,
                   dict(total_pixels=int(pane.shape[0]*pane.shape[1]), different_pixels=mismatch, first_rgba=observed_first),
                   dict(rgba=target, rgb_source="brief" if rgba is not None else "measured common chat colour; no RGB specified in brief", different_pixels=0))
    crest_path = folder / "deck_crest.tga"
    crests = [p for p in placed if p["part"] == "deck_crest"]
    checks.add(f"{preset}-crest-count", len(crests) == int(has_crest), len(crests), int(has_crest))
    if has_crest:
        current, original = crest_path.read_bytes(), old_bytes(crest_path, CREST_BASE)
        checks.add(f"{preset}-crest-fixed-bytes", current == original, dict(sha256=digest(current), baseline_sha256=digest(original)), dict(revision=CREST_BASE, identical=True))
        for c in crests:
            anchor = [c["x"]+c["width"], c["y"]+c["height"]]
            target = v["panels"]["chat3"]["inner"][2:]
            checks.add(f"{preset}-crest-placement", anchor == target, anchor, target)
            try:
                proof = runtime.verify_crest(theme, preset, c, v["border"], runtime.parts.GEOMETRY[preset]["items"]["chat3"])
                checks.add(f"{preset}-crest-crop-alpha", True, proof, "exact source left/top 70%; alpha <=55; inside chat3")
            except AssertionError as exc:
                checks.add(f"{preset}-crest-crop-alpha", False, str(exc), "exact source left/top 70%; alpha <=55; inside chat3")
    from native_redraw import complete_layer
    _, product = complete_layer(theme,preset,appearance_root=appearance)
    if not growth:
        measure_chat_top(checks, theme, preset, v, placed, images, layer, added, product,
                         artifact_dir or artifact_folder(theme), HERE / "Codex/weapons")
    if theme not in ("horde","alliance"):
        status_repeat(checks, theme, preset, v, placed, images, product, artifact_dir or artifact_folder(theme))
    status = rectangle(product, v["status"], top)[:, :, 3]
    checks.add(f"{preset}-decorated-status", int(status.min()) == 255,
               dict(alpha_min=int(status.min()), nonopaque_pixels=int(np.count_nonzero(status != 255)), layer="Lua parts, registered ornaments and generated joins in draw order"),
               dict(box=v["status"], alpha_min=255))
    yend = v["ribbon"][1]-top
    body = np.asarray(product)[:yend, :, 3]
    mask = np.ones(body.shape, dtype=bool)
    x1, y1, x2, y2 = map(int, v["desired_surround_outer"])
    mask[max(0, y1-top):min(yend, y2-top), x1:x2] = False
    clear, total = int(np.count_nonzero(body[mask] == 0)), int(mask.sum())
    fraction = clear/total
    checks.add(f"{preset}-upper-body-transparent", fraction >= .75, dict(transparent_pixels=clear, total_pixels=total, fraction=fraction), dict(minimum_fraction=.75, excludes=v["desired_surround_outer"], ends_at=v["ribbon"][1]))
    joint = np.asarray(images["deck_joint"])[v["border"]:status_start-v["border"], :sizes["deck_joint"]["width"], 3] >= 230
    joint_rows = []
    expected_width = 2*v["border"]+2
    for p in (p for p in placed if p["part"] == "deck_joint"):
        firsts = np.argmax(joint, axis=1)+int(p["x"])
        lasts = joint.shape[1]-np.argmax(joint[:, ::-1], axis=1)+int(p["x"])
        counts = joint.sum(axis=1)
        centre = min(v["joints"], key=lambda x: abs(x-(p["x"]+p["width"]/2)))
        bad = (counts != expected_width) | (firsts != centre-v["border"]-1) | (lasts != centre+v["border"]+1)
        joint_rows.append(dict(centre=centre, rows=len(joint), minimum_width=int(counts.min()), maximum_width=int(counts.max()), bad_rows=int(bad.sum()),
                               left_min=int(firsts.min()), right_max_exclusive=int(lasts.max())))
    checks.add(f"{preset}-divider-fixed-widths", len(joint_rows) == 4 and all(r["bad_rows"] == 0 for r in joint_rows), joint_rows, dict(opaque_width=expected_width, alpha_at_least=230))
    horizontal = None if theme in ("horde","devil2","alliance") else np.asarray(images["surround_edge_bottom"])
    actual_seams(checks, preset, v, layer, placed, sizes, horizontal, images)


def status_command(checks, theme, geometry, parts_root=None):
    command = [sys.executable, "-B", "-X", "utf8", str(HERE / "tools/status_strip_check.py"), theme]
    if parts_root is not None:
        command = [sys.executable, "-B", "-X", "utf8", str(HERE / "tools/staged_status_strip_check.py"), theme, "--parts", str(parts_root)]
    checker = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, encoding="utf-8")
    lines = checker.stdout.strip().splitlines()
    parsed = []
    prefix = re.escape(theme) + r" (fhd|qhd|uhd) "
    for line in lines:
        part = re.fullmatch(prefix + r"(deck_fill|deck_cap_left|deck_cap_right) alpha_min=(\d+) white_text_contrast_p95=([\d.]+) (PASS|FAIL)", line)
        composite = re.fullmatch(prefix + r"composited_status_rect (\d+)x(\d+) alpha_min=(\d+) (PASS|FAIL)", line)
        if part:
            parsed.append(dict(preset=part[1], part=part[2], alpha_min=int(part[3]),
                               white_text_contrast_p95=float(part[4]), result=part[5], output_line=line))
        elif composite:
            parsed.append(dict(preset=composite[1], part="composited_status_rect", width=int(composite[2]), height=int(composite[3]),
                               alpha_min=int(composite[4]), result=composite[5], output_line=line))
    observed = dict(command=command, cwd=str(ROOT), returncode=checker.returncode, stdout=checker.stdout,
                    stderr=checker.stderr, final_line=lines[-1] if lines else None, parsed=parsed)
    if parts_root is not None:
        original = HERE / "tools/status_strip_check.py"
        observed["staged_binding"] = dict(parts=str(parts_root), original_script=str(original), original_sha256=digest(original.read_bytes()),
                                         method="runpy original code; main.__globals__['PARTS'] bound to staged Themes")
    checks.add("section5-status-command", checker.returncode == 0 and bool(lines) and lines[-1] == "RESULT PASS",
               observed, "exit 0 and final line RESULT PASS")
    expected = {(preset, part) for preset in PRESETS for part in ("deck_fill", "deck_cap_left", "deck_cap_right", "composited_status_rect")}
    actual = [(row["preset"], row["part"]) for row in parsed]
    checks.add("section5-status-output-complete", len(actual) == len(expected) and set(actual) == expected,
               dict(parsed_rows=len(actual), keys=[list(key) for key in actual]), dict(rows=12, keys=[list(key) for key in sorted(expected)]))
    status = {}
    for preset in PRESETS:
        lua = next((row["observed"] for row in checks.rows if row["check"] == preset + "-actual-status"), None)
        decorated = next((row["observed"] for row in checks.rows if row["check"] == preset + "-decorated-status"), None)
        composite = [row for row in parsed if row["preset"] == preset and row["part"] == "composited_status_rect"]
        independent = composite[0] if len(composite) == 1 else None
        expected_size = [geometry[preset]["status"][2]-geometry[preset]["status"][0],
                         geometry[preset]["status"][3]-geometry[preset]["status"][1]]
        agrees = (lua is not None and independent is not None and lua["alpha_min"] == independent["alpha_min"] and
                  [independent["width"], independent["height"]] == expected_size)
        values = dict(lua_only=lua, with_added_art=decorated, section5_composite=independent,
                      section5_parts=[row for row in parsed if row["preset"] == preset and row["part"] != "composited_status_rect"],
                      minimum_matches_section5=agrees)
        checks.add(preset + "-status-section5-agreement", agrees, values,
                   dict(minimums_equal=True, section5_size=expected_size, both_measurements_required=True))
        status[preset] = values
    if checker.stdout:
        print(checker.stdout, end="" if checker.stdout.endswith("\n") else "\n")
    return observed, status


def run(theme, output=None, *, appearance=None, layout_theme=None, baseline_theme=None, artifact_dir=None, additional_checks=None):
    """Write checks.json (or output FILE) and return measured results without changing product art."""
    if theme not in CHAT:
        raise ValueError("theme has no redraw acceptance configuration: " + theme)
    appearance = APPEARANCE if appearance is None else Path(appearance)
    layout_theme = theme if layout_theme is None else layout_theme
    baseline_theme = theme if baseline_theme is None else baseline_theme
    folder = artifact_folder(theme) if artifact_dir is None else Path(artifact_dir)
    destination = Path(output) if output is not None else folder / "checks.json"
    checks, fingerprints = Checks(), {}
    geometry_path, manifest_path = HERE / "geometry.json", HERE / "ornaments.json"
    geometry = json.loads(geometry_path.read_text(encoding="utf-8"))["presets"]
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))["themes"][theme]
    for path in (geometry_path, manifest_path, APPEARANCE / "Composition.lua"):
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
    declared = [entry["file"] for entries in manifest.values() for entry in entries]
    disk = {p.relative_to(appearance).as_posix() for p in (appearance / f"Themes/{theme}/Ornaments").rglob("*.tga")}
    registry_ok, integrated = True, {}
    if (appearance/"OrnamentsData.lua").is_file():
        from ornament_page_checks import check_runtime_joins
        declared, registry_ok, integrated = check_runtime_joins(theme,appearance,geometry,manifest,folder,fingerprints)
    checks.add("ornament-inventory", registry_ok and set(declared)==disk,
               dict(declared=sorted(declared),disk=sorted(disk),runtime_joins=integrated),
               "each shipped TGA has one registered entry; integrated joins equal their approved source pixels and placement")
    table = runtime.hud_parts.load_parts()
    for preset in PRESETS:
        try:
            verify_preset(checks, theme, preset, geometry[preset], table, manifest[preset], fingerprints, appearance, layout_theme, baseline_theme, folder)
        except (OSError, ValueError, KeyError, AssertionError, subprocess.CalledProcessError) as exc:
            checks.add(preset + "-measurement-completed", False, dict(error_type=type(exc).__name__, message=str(exc)), "every required measurement completed")
    extra = {}
    if additional_checks is not None:
        extra = additional_checks(checks, geometry, fingerprints)
    section5, status = status_command(checks, theme, geometry, appearance / "Themes" if appearance != APPEARANCE else None)
    failed = [row for row in checks.rows if not row["passed"]]
    report = dict(schema="native-theme-redraw-checks/1", theme=theme, game_observed=False,
                  actual_Lua_Apply=True, measurements=checks.rows, failed=failed,
                  total=len(checks.rows), passed=len(checks.rows)-len(failed),
                  input_sha256=fingerprints, baseline_alpha_revision=BASE,
                  status_strip_check=section5, status=status,
                  unmeasured=["artistic concept approval", "independent review", "section6 unchanged-file and composition commands (master-owned)"])
    if appearance != APPEARANCE or layout_theme != theme:
        report["staging"] = dict(appearance_root=str(appearance), layout_theme=layout_theme, baseline_theme=baseline_theme,
                                 theme_registered=False, registration_overridden=True,
                                 disclosure="approved Devil production Lua Apply placements applied to unregistered staged Devil2 bytes")
    if extra:
        report["additional_measurements"] = extra
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(report, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(f"{theme} redraw checks={report['total']} passed={report['passed']} failed={len(failed)} actual_Lua_Apply=True game_observed=False")
    for row in failed:
        print("FAIL " + row["check"] + " " + json.dumps(row["observed"], ensure_ascii=False))
    print("RESULT", "FAIL" if failed else "PASS")
    return report


def main(theme=None, *, additional_checks=None):
    parser = argparse.ArgumentParser(description=__doc__)
    if theme is None:
        parser.add_argument("theme", choices=tuple(CHAT))
    parser.add_argument("--output", type=Path, metavar="FILE", help="write measurement JSON to FILE instead of the theme checks.json")
    args = parser.parse_args()
    report = run(theme if theme is not None else args.theme, args.output, additional_checks=additional_checks)
    return 1 if report["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
