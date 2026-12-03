"""Ornament list of DevilForever_Appearance (OrnamentsData.lua) and the shoulder join TGAs (development tool, not shipped).

Usage:
  python -I Collection/tools/ornaments_data.py           # write OrnamentsData.lua and the join TGAs
  python -I Collection/tools/ornaments_data.py --check   # compare them with what would be written and look for
                                                         # join TGAs it does not produce; exit 1 on either

Sources (References/codex-appearance/29-theme-decoration): ornaments.json lists each theme's
Ornaments/<preset>/*.tga with its anchor, drawn size, power-of-two canvas, offset and optional layer;
geometry.json gives each preset's screen width, deck top (split) and default surround box; the box goes
into OrnamentsData.lua as ``surround`` (above-surround entries are shown only on that box). An entry
whose TGA is not in Collection/AddOns/DevilForever_Appearance is left out (the theme is not shipped),
and themes in EXCLUDED_THEMES are left out entirely.

QHD and UHD shoulders also have a join image, <theme folder>/<preset>-proposal-join-<side>.png
(<theme folder> = faction-redraw/<theme> for horde and alliance, race-redraw/<theme> otherwise). Each
is written unchanged as Themes/<theme>/Ornaments/<preset>/join_<side>.tga (drawing at the top-left of a
power-of-two canvas) and listed after the theme's entries, anchored to end_<side> at the screen
position the gameplay samples use:
  horde, alliance: round2-sources.json (alliance without it: sources.json), proposals[side] of the preset;
  otherwise native-sources.json when present; otherwise x = 214 / 320 (left) or the right edge of the
  default surround box, y = top of that box.
Join entries carry layer "join": shown only on the default surround box, on the composition frame over
the end ornaments, or over the surround when the theme declares a thicker surround.
"""

import argparse
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
APPEARANCE = os.path.join(REPO, "Collection", "AddOns", "DevilForever_Appearance")
OUTPUT = os.path.join(APPEARANCE, "OrnamentsData.lua")
DECORATION = os.path.join(REPO, "References", "codex-appearance", "29-theme-decoration")
sys.path.insert(0, HERE)
import hud_parts  # noqa: E402

PRESETS = ("fhd", "qhd", "uhd")
JOIN_PRESETS = ("qhd", "uhd")
EXCLUDED_THEMES = {"troll"}
JOIN_LAYER = "join"
# Left join x without a recorded position: the end ornament box width of the preset.
JOIN_LEFT_LIMIT = {"fhd": 160, "qhd": 214, "uhd": 320}


def theme_folder(theme):
    return os.path.join(DECORATION, "faction-redraw" if theme in ("horde", "alliance") else "race-redraw", theme)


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
            if entries and preset in JOIN_PRESETS:
                g = geometry["presets"][preset]
                width, split = g["screen"][0], g["surface_bounds"]["split"]
                for side in ("left", "right"):
                    png = os.path.join(theme_folder(theme), "%s-proposal-join-%s.png" % (preset, side))
                    if not os.path.isfile(png):
                        continue
                    with Image.open(png) as source:
                        image = source.convert("RGBA")
                    rel = "Themes/%s/Ornaments/%s/join_%s.tga" % (theme, preset, side)
                    files[rel] = hud_parts.tga_bytes(power_canvas(image))
                    x, y = join_position(theme, preset, side, g)
                    base = width if side == "right" else 0
                    entries.append({"anchor": "end_" + side, "file": rel, "width": image.size[0], "height": image.size[1],
                                    "canvas": list(power_canvas(image).size), "offset": [x - base, y - split],
                                    "layer": JOIN_LAYER})
            if entries:
                themes.setdefault(theme, {})[preset] = entries
    return themes, files, notes


def lua_text(themes, geometry):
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
    for theme in sorted(themes):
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
    args = parser.parse_args()
    manifest = read_json(os.path.join(DECORATION, "ornaments.json"))
    geometry = read_json(os.path.join(DECORATION, "geometry.json"))
    themes, files, notes = build(manifest, geometry)
    outputs = dict(files)
    outputs[os.path.relpath(OUTPUT, APPEARANCE).replace(os.sep, "/")] = lua_text(themes, geometry)
    differ = []
    themes_dir = os.path.join(APPEARANCE, "Themes")
    stray = sorted("Themes/%s/Ornaments/%s/%s" % (theme, preset, name)
                   for theme in os.listdir(themes_dir)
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
