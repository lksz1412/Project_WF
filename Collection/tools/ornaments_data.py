"""Ornament list of DevilForever_Appearance (OrnamentsData.lua) and the shoulder join TGAs (development tool, not shipped).

Usage:
  python -I Collection/tools/ornaments_data.py           # write OrnamentsData.lua and the join TGAs
  python -I Collection/tools/ornaments_data.py --check   # compare them with what would be written and look for
                                                         # join TGAs it does not produce; exit 1 on either
  python -I Collection/tools/ornaments_data.py --themes devil2   # regenerate only these themes: their
                                                         # join TGAs and blocks; other blocks of the current
                                                         # OrnamentsData.lua are kept as they are

Sources (References/codex-appearance/29-theme-decoration): ornaments.json lists each theme's
Ornaments/<preset>/*.tga with its anchor, drawn size, power-of-two canvas, offset and optional layer;
geometry.json gives each preset's screen width, deck top (split) and default surround box; the box goes
into OrnamentsData.lua as ``surround`` (above-surround entries are shown only on that box). An entry
whose TGA is not in Collection/AddOns/DevilForever_Appearance is left out (the theme is not shipped),
and retired themes (build.py RETIRED_THEMES) are left out entirely.

Shoulders also have join images in <theme folder> (JOIN_FOLDERS for themes whose approved sample lives
elsewhere, else faction-redraw/<theme> when that folder exists, else race-redraw/<theme>). Each is written
unchanged as Themes/<theme>/Ornaments/<preset>/join_<side>.tga (drawing at the top-left of a power-of-two
canvas) and listed after the theme's entries, anchored to end_<side> at the screen position the approved
sample uses:
  a theme folder with weapon-registration.json: its proposals[preset] rows (file, side, x, y), any preset;
  JOIN_FOLDERS "sources": the proposals rows (file, side, x, y) of the preset's sources.json record;
  JOIN_FOLDERS "adjacent": QHD and UHD <preset>-proposal-join-<side>.png right next to the end ornament
    (left: x = end_left width; right: x = screen width - end_right width - join width; y = end ornament top);
  otherwise QHD and UHD <preset>-proposal-join-<side>.png at
    horde, alliance: round2-sources.json (alliance without it: sources.json), proposals[side] of the preset;
    otherwise native-sources.json when present; otherwise x = 214 / 320 (left) or the right edge of the
    default surround box, y = top of that box.
A join with a visible pixel (alpha > 0) inside the default surround box gets layer "above_surround" (it
covers the surround); the
others get layer "join": shown only on the default surround box, on the composition frame over the end
ornaments, or over the surround when the theme declares a thicker surround. ornaments.json entries keep
their own layer (none: the composition frame).
"""

import argparse
import json
import os
import re
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
APPEARANCE = os.path.join(REPO, "Collection", "AddOns", "DevilForever_Appearance")
OUTPUT = os.path.join(APPEARANCE, "OrnamentsData.lua")
DECORATION = os.path.join(REPO, "References", "codex-appearance", "29-theme-decoration")
sys.path.insert(0, HERE)
import build as release  # noqa: E402
import hud_parts  # noqa: E402

PRESETS = ("fhd", "qhd", "uhd")
JOIN_PRESETS = ("qhd", "uhd")
EXCLUDED_THEMES = set(release.RETIRED_THEMES)
JOIN_LAYER, COVER_LAYER = "join", "above_surround"
# Left join x without a recorded position: the end ornament box width of the preset.
JOIN_LEFT_LIMIT = {"fhd": 160, "qhd": 214, "uhd": 320}
# Themes whose approved sample (and join images) live outside faction-redraw / race-redraw:
# theme -> (folder under DECORATION, how the sample placed the joins).
JOIN_FOLDERS = {"devil": ("devil-redraw", "sources"), "orc": ("orc-pilot", "adjacent"),
                "tauren": ("tauren-pilot", "adjacent")}


def theme_folder(theme):
    if theme in JOIN_FOLDERS:
        return os.path.join(DECORATION, JOIN_FOLDERS[theme][0])
    faction = os.path.join(DECORATION, "faction-redraw", theme)
    return faction if os.path.isdir(faction) else os.path.join(DECORATION, "race-redraw", theme)


def read_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def join_position(theme, preset, side, geometry):
    """Screen (x, y) of a join image's top-left, as the gameplay samples place it."""
    folder = theme_folder(theme)
    mounts = os.path.join(folder, "round2-sources.json")
    if theme in ("alliance", "horde") and (os.path.isfile(mounts) or theme == "alliance"):
        source_file = mounts if os.path.isfile(mounts) else os.path.join(folder, "sources.json")
        source = next(s for s in read_json(source_file) if s["preset"] == preset)
        pos = next(p for p in source["proposals"] if p["side"] == side)
        return int(pos["x"]), int(pos["y"])
    native = os.path.join(folder, "native-sources.json")
    if os.path.isfile(native):
        pos = next(p for rec in read_json(native) if rec["preset"] == preset for p in rec["proposals"] if p["side"] == side)
        return int(pos["x"]), int(pos["y"])
    outer = geometry["desired_surround_outer"]
    return int(JOIN_LEFT_LIMIT[preset] if side == "left" else outer[2]), int(outer[1])


def join_rows(theme, preset, geometry, entries):
    """[(side, PNG path, screen x, screen y)] of a theme's join images in a preset; ``entries`` are the
    theme's ornament entries of the preset (the "adjacent" placement reads the end ornaments)."""
    folder = theme_folder(theme)
    registration = os.path.join(folder, "weapon-registration.json")
    if os.path.isfile(registration):
        return [(row["side"], os.path.join(folder, row["file"]), int(row["x"]), int(row["y"]))
                for row in read_json(registration)["proposals"].get(preset, [])]
    method = JOIN_FOLDERS.get(theme, (None, None))[1]
    if method == "sources":
        record = next(r for r in read_json(os.path.join(folder, "sources.json")) if r["preset"] == preset)
        return [(row["side"], os.path.join(folder, row["file"]), int(row["x"]), int(row["y"]))
                for row in record.get("proposals", [])]
    if preset not in JOIN_PRESETS:
        return []
    rows = []
    for side in ("left", "right"):
        png = os.path.join(folder, "%s-proposal-join-%s.png" % (preset, side))
        if not os.path.isfile(png):
            continue
        if method == "adjacent":
            end = next(e for e in entries if e["anchor"] == "end_" + side)
            with Image.open(png) as image:
                join_width = image.size[0]
            split = geometry["surface_bounds"]["split"]
            x = end["width"] if side == "left" else geometry["screen"][0] - end["width"] - join_width
            rows.append((side, png, x, split + end["offset"][1]))
        else:
            rows.append((side, png) + join_position(theme, preset, side, geometry))
    return rows




def covers(image, x, y, box):
    """Whether a visible pixel (alpha > 0) of ``image`` placed at screen (x, y) lies inside ``box``."""
    left, top = max(int(box[0]) - x, 0), max(int(box[1]) - y, 0)
    right, bottom = min(int(box[2]) - x, image.size[0]), min(int(box[3]) - y, image.size[1])
    if left >= right or top >= bottom:
        return False
    return image.getchannel("A").crop((left, top, right, bottom)).getbbox() is not None


def power_canvas(image):
    width, height = image.size
    canvas = Image.new("RGBA", (1 << (width - 1).bit_length(), 1 << (height - 1).bit_length()), (0, 0, 0, 0))
    canvas.paste(image, (0, 0))
    return canvas


def build(manifest, geometry):
    """({theme: {preset: [entry]}}, {relative TGA path: bytes}, [skipped notes])."""
    themes, files, notes = {}, {}, []
    for theme in sorted(manifest["themes"]):
        if theme in EXCLUDED_THEMES:
            notes.append("left out theme %s" % theme)
            continue
        for preset in PRESETS:
            entries = []
            for entry in manifest["themes"][theme].get(preset, []):
                if not os.path.isfile(os.path.join(APPEARANCE, entry["file"])):
                    notes.append("left out %s (not in the addon)" % entry["file"])
                    continue
                kept = {key: entry[key] for key in ("anchor", "file", "width", "height", "canvas", "offset")}
                if entry.get("layer"):
                    kept["layer"] = entry["layer"]
                entries.append(kept)
            if entries:
                g = geometry["presets"][preset]
                width, split = g["screen"][0], g["surface_bounds"]["split"]
                for side, png, x, y in join_rows(theme, preset, g, entries):
                    with Image.open(png) as source:
                        image = source.convert("RGBA")
                    rel = "Themes/%s/Ornaments/%s/join_%s.tga" % (theme, preset, side)
                    files[rel] = hud_parts.tga_bytes(power_canvas(image))
                    base = width if side == "right" else 0
                    cover = covers(image, x, y, g["desired_surround_outer"])
                    entries.append({"anchor": "end_" + side, "file": rel, "width": image.size[0], "height": image.size[1],
                                    "canvas": list(power_canvas(image).size), "offset": [x - base, y - split],
                                    "layer": COVER_LAYER if cover else JOIN_LAYER})
            if entries:
                themes.setdefault(theme, {})[preset] = entries
    return themes, files, notes


class FormatError(Exception):
    pass


def current_blocks(path=OUTPUT):
    """{theme: [lines]} of the theme blocks in the current OrnamentsData.lua (empty when absent);
    FormatError when the themes section is not exactly a sequence of such blocks."""
    if not os.path.isfile(path):
        return {}
    lines = open(path, encoding="utf-8").read().split("\n")
    try:
        start, end = lines.index("  themes = {") + 1, len(lines) - 1 - lines[::-1].index("  },")
    except ValueError:
        raise FormatError("%s: no themes section" % path)
    blocks = parse_blocks(lines[start:end])
    if ([line for block in blocks.values() for line in block] != lines[start:end]
            or any(block[-1] != "    }," for block in blocks.values())):
        raise FormatError("%s: themes section is not a sequence of theme blocks" % path)
    return blocks


def parse_blocks(lines):
    blocks, theme = {}, None
    for line in lines:
        if theme is None:
            match = re.fullmatch(r'    \[("[^"]+")\] = \{', line)
            if match:
                theme = json.loads(match.group(1))
                blocks[theme] = [line]
        else:
            blocks[theme].append(line)
            if line == "    },":
                theme = None
    return blocks


def lua_text(themes, geometry, kept=None):
    lines = ["-- Ornament list per theme and preset, generated by Collection/tools/ornaments_data.py; do not edit.",
             "-- anchor: end_left / end_right (screen end at the deck top), dividerN_top / dividerN_foot (panel joint N",
             "-- at the deck top / status strip top); offset: drawing top-left from the anchor point (pixels);",
             "-- canvas: power-of-two TGA size; layer: \"join\" (shoulder join) or \"above_surround\" (over the",
             "-- surround) are shown only on the default surround box; other entries lie on the composition frame",
             "-- over the parts. surround: default surround box per preset (x1, y1, x2, y2; half-open).",
             "DevilForever_OrnamentsData = {", "  surround = {"]
    for preset in PRESETS:
        lines.append("    %s = {%s}," % (preset, ", ".join("%d" % v for v in geometry["presets"][preset]["desired_surround_outer"])))
    lines += ["  },", "  themes = {"]
    kept = kept or {}
    for theme in sorted(set(themes) | set(kept)):
        if theme in kept:
            lines.extend(kept[theme])
            continue
        lines.append("    [%s] = {" % json.dumps(theme))
        for preset in PRESETS:
            if preset not in themes[theme]:
                continue
            lines.append("      %s = {" % preset)
            for e in themes[theme][preset]:
                fields = ["anchor = %s" % json.dumps(e["anchor"]),
                          "file = %s" % json.dumps(e["file"].replace("/", "\\")),
                          "width = %d" % e["width"], "height = %d" % e["height"],
                          "canvas = {%d, %d}" % tuple(e["canvas"]), "offset = {%d, %d}" % tuple(e["offset"])]
                if e.get("layer"):
                    fields.append("layer = %s" % json.dumps(e["layer"]))
                lines.append("        {%s}," % ", ".join(fields))
            lines.append("      },")
        lines.append("    },")
    lines += ["  },", "}", ""]
    return "\n".join(lines).encode("utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="compare only; write nothing")
    parser.add_argument("--themes", help="comma-separated themes to regenerate; other blocks are kept")
    args = parser.parse_args()
    manifest = read_json(os.path.join(DECORATION, "ornaments.json"))
    geometry = read_json(os.path.join(DECORATION, "geometry.json"))
    themes, files, notes = build(manifest, geometry)
    kept = None
    selected = None
    if args.themes:
        selected = {name.strip() for name in args.themes.split(",") if name.strip()}
        themes = {theme: value for theme, value in themes.items() if theme in selected}
        files = {rel: data for rel, data in files.items() if rel.split("/")[1] in selected}
        try:
            current = current_blocks()
        except FormatError as exc:
            print("ERROR %s; regenerate every theme (no --themes)" % exc)
            return 2
        kept = {theme: lines for theme, lines in current.items()
                if theme not in selected and theme not in EXCLUDED_THEMES}
    outputs = dict(files)
    outputs[os.path.relpath(OUTPUT, APPEARANCE).replace(os.sep, "/")] = lua_text(themes, geometry, kept)
    differ = []
    themes_dir = os.path.join(APPEARANCE, "Themes")
    stray = sorted("Themes/%s/Ornaments/%s/%s" % (theme, preset, name)
                   for theme in os.listdir(themes_dir) if selected is None or theme in selected
                   for preset in PRESETS if os.path.isdir(os.path.join(themes_dir, theme, "Ornaments", preset))
                   for name in os.listdir(os.path.join(themes_dir, theme, "Ornaments", preset))
                   if name.lower().startswith("join_") and "Themes/%s/Ornaments/%s/%s" % (theme, preset, name) not in files)
    for rel, data in sorted(outputs.items()):
        path = os.path.join(APPEARANCE, rel)
        current = open(path, "rb").read() if os.path.isfile(path) else None
        if current == data:
            continue
        differ.append(rel)
        if not args.check:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as fh:
                fh.write(data)
    for note in notes:
        print("NOTE " + note)
    joins = sorted({rel.split("/")[1] for rel in files})
    print("themes=%d entries=%d join files=%d join themes=%s %s=%d stray joins=%d" % (
        len(themes), sum(len(v) for t in themes.values() for v in t.values()), len(files), ",".join(joins),
        "differing" if args.check else "written", len(differ), len(stray)))
    for rel in differ:
        print(("DIFFERS " if args.check else "WROTE ") + rel)
    for rel in stray:
        print("STRAY " + rel)
    return 1 if (args.check and differ) or stray else 0


if __name__ == "__main__":
    sys.exit(main())
