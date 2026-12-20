"""Whole HUD images per theme and preset (development tool, not shipped).

Usage:
  python -I Collection/tools/hud_whole_art.py --build            # write Themes/<theme>/Whole/<preset>/ and WholeFrames.lua
  python -I Collection/tools/hud_whole_art.py --check            # whole gates + spec gate (exit 1 on a failure)
  python -I Collection/tools/hud_whole_art.py --preview OUT      # one PNG per preset, every theme's whole image stacked
  python -I Collection/tools/hud_whole_art.py --sheets OUT [--presets qhd,uhd]
                                                                 # per theme and preset: the drawn bottom HUD, and the
                                                                 # same with the spec openings outlined

Composition.lua runs in the Lua 5.1 harness of Collection/tests/composition/parts.py (production
registration, OrnamentsData.lua, Dominos bars 1-3 with Onyx Normals at the preset's visible button rectangles:
the design layout the art was made for). The whole image of a theme and preset is everything the composition
draws there — every part placement of Composition:GetPartsPlan (rivets and crest included), every ornament, and
the bar surround ring — rendered in the game's draw order (strata, level, layer, sublevel, creation order) on a
transparent canvas covering x 0..width and y from the highest to the lowest drawn pixel row. It is cut at 1:1
into a grid of pieces whose widths and heights are powers of two (the binary parts of the image width and height,
at most MAX_PIECE), so each piece fills its canvas exactly; each is written as a 32-bit uncompressed TGA
``Themes/<theme>/Whole/<preset>/frame_<n>.tga``. ``WholeFrames.lua`` lists the pieces with the plan bounds and the
count and signature of the part and ornament placements (Composition.lua draws the pieces, and nothing else of the
composition, only when they match today's plan). Pieces of an earlier build that the new list no longer names are
moved to Collection/retired/whole/<theme>/<preset>/ (not shipped).

``--check`` per theme and preset: the render with WholeFrames.lua equals the design render without it (each
channel within ROUNDING), shows nothing but the whole pieces, and stays so with bar 1 moved and the Onyx skin gone; the piece files
re-join to a fresh assembly; and the spec gate: the ring's inner opening equals the preset's Dominos bar 1-3 button
rectangles, and no decoration (anything but the frame parts' band, deck, panel borders and pane backings: ring,
shoulders, joins, ornaments, rivets, crest) has a visible pixel inside a chat pane, the minimap (each inset by the
section border) or a Dominos button rectangle. The crest inside chat 3 is reported as a designed exception.

Repaint hand-off (outside Collection/AddOns unless ``--ship``):
``--export THEME OUT`` writes OUT/whole-<preset>.png (today's whole image, RGBA, exactly the canvas),
OUT/frame-<preset>.png (the frame parts alone on the same canvas, for reference) and OUT/spec.json (canvas,
openings, ring, keep-out rules per preset).
``--ingest THEME SRC [--root OUT | --ship]`` reads SRC/whole-<preset>.png (the whole image, same canvas), checks
its size, the keep-out rule (every pixel inside the openings equals today's) and the ring band (every pixel opaque
in today's image between ring outer and inner stays opaque), cuts it into power-of-two pieces in a staging folder,
re-joins them, and only then writes them and the theme's WholeFrames.lua entries under OUT (default
work/whole-r383/test-root; ``--ship`` = Collection/AddOns/DevilForever_Appearance) and runs the render gate. A preset
that fails a gate leaves OUT as it was for that preset.
``--selftest-ingest THEME`` exports, tints the whole image outside the openings, ingests into a temporary folder
and runs the gates, then ingests a uhd ring band gap and a wrong-size qhd image, which must fail and leave the
folder unchanged for that preset.
"""

import argparse
import json
import os
import shutil
import sys

from PIL import Image, ImageChops, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(REPO, "Collection", "tests", "composition"))
import hud_parts  # noqa: E402
import parts as harness  # noqa: E402

APPEARANCE = hud_parts.APPEARANCE
PREFIX = "Interface\\AddOns\\DevilForever_Appearance\\"
THEMES = hud_parts.THEMES
PRESETS = hud_parts.PRESETS
MAX_PIECE = 2048
FRAME_EXCLUDED = ("rivet", "deck_crest")  # parts that are decorations for the spec gate
LAYER_RANK = {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2, "OVERLAY": 3}
STRATA = ("BACKGROUND", "LOW", "MEDIUM", "HIGH", "DIALOG", "FULLSCREEN", "FULLSCREEN_DIALOG", "TOOLTIP")
BACKGROUND_COLOUR = (16, 17, 20, 255)
CLEAR = (0, 0, 0, 0)
SIGNATURE_MODULUS = 1000000007
# Largest channel difference allowed between the design render and the whole render: the whole image composites
# the layers over transparency first, so 8-bit rounding can differ by one step where layers overlap translucently.
ROUNDING = 1
RETIRED = os.path.join(REPO, "Collection", "retired", "whole")
PANES = ("chat1", "chat2", "chat3", "minimap")


def plain(value):
    if hasattr(value, "items"):
        keys = list(value.keys())
        if keys and all(isinstance(k, int) for k in keys):
            return [plain(value[k]) for k in sorted(keys)]
        return {k: plain(v) for k, v in value.items()}
    return value


_whole_root = [APPEARANCE]  # folder holding WholeFrames.lua and the Themes/<theme>/Whole pieces


def session(theme, preset, whole=True):
    """Lua state after Composition:Apply with the production registration, the shipped ornaments and the
    preset's Dominos bars with Onyx Normals; ``whole`` loads WholeFrames.lua of the whole root."""
    lua = harness.session(registered=True)
    g = lua.globals()
    if whole:  # the client knows the piece files of the whole root (test set or files written in this run)
        themes = os.path.join(_whole_root[0], "Themes")
        for dirpath, _dirs, files in os.walk(themes):
            for name in files:
                rel = os.path.relpath(os.path.join(dirpath, name), _whole_root[0])
                g.TEST_known[PREFIX + rel.replace(os.sep, "\\")] = True
    for name in ("OrnamentsData.lua",) + (("WholeFrames.lua",) if whole else ()):
        with open(os.path.join(_whole_root[0] if name == "WholeFrames.lua" else APPEARANCE, name), "rb") as fh:
            fn = g.loadstring(fh.read(), ("@" + name).encode())
        (fn[0] if isinstance(fn, tuple) else fn)()
    g.TEST_theme, g.TEST_preset, g.TEST_masque = theme, preset, True
    base = harness.GEOMETRY[preset]
    harness.place_bars(lua, preset, bars=base["bars"])
    for index, rect in enumerate(base["visible"], 1):
        g.TEST_attachOnyx(g["DominosFrame%d" % index], rect["x1"], rect["y1"], rect["x2"], rect["y2"],
                          base["pixels"], harness.ONYX_PATH, None, False)
    lua.execute("TEST_log={}; DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    if not g.DevilForever_Composition.partsShown:
        raise SystemExit("%s %s: Apply did not draw the parts" % (theme, preset))
    return lua


def file_of(path):
    if not path.startswith(PREFIX):
        raise ValueError("texture outside DevilForever_Appearance: %s" % path)
    rel = path[len(PREFIX):].split("\\")
    return os.path.join(_whole_root[0] if "Whole" in rel[2:3] else APPEARANCE, *rel)


_textures = {}


def texture(path):
    if path not in _textures:
        problems, image = hud_parts.read_tga(path)
        if problems:
            raise ValueError("%s: %s" % (path, "; ".join(problems)))
        _textures[path] = image
    return _textures[path]


def drawing(path, coords, width, height):
    """The width x height texels a placement shows (1:1, no scaling)."""
    image = texture(path)
    cw, ch = image.size
    u1, u2, v1, v2 = coords
    box = (round(u1 * cw), round(v1 * ch), round(u2 * cw), round(v2 * ch))
    if (box[2] - box[0], box[3] - box[1]) != (width, height):
        raise ValueError("%s: texcoords %r show %dx%d texels for a %dx%d placement"
                         % (path, coords, box[2] - box[0], box[3] - box[1], width, height))
    return image.crop(box)


def cuts(length):
    """[(start, size)] of a length split into powers of two, largest first, each at most MAX_PIECE."""
    result, start = [], 0
    while start < length:
        size = MAX_PIECE
        while size > length - start:
            size //= 2
        result.append((start, size))
        start += size
    return result


def pieces_of(width, height):
    """[(x, y, width, height)] grid of power-of-two pieces covering width x height, row by row."""
    return [(x, y, w, h) for y, h in cuts(height) for x, w in cuts(width)]


def piece_file(theme, preset, name, number):
    return "Themes\\%s\\Whole\\%s\\%s_%d.tga" % (theme, preset, name, number)


def shown(obj):
    """A texture is drawn when it and every frame above it are shown (a frame never hidden is shown)."""
    if obj.shown is not True:
        return False
    parent = obj.parent
    while parent is not None and parent.kind == "frame":
        if parent.shown is False:
            return False
        parent = parent.parent
    return True


def frame_order(frame):
    """(strata rank, level) of a frame: its own values, else the nearest parent's."""
    strata, level, node = None, None, frame
    while node is not None and node.kind == "frame":
        strata = strata or node.strata
        level = node.level if level is None else level
        node = node.parent
    return STRATA.index(strata or "BACKGROUND"), level or 0


def drawn(lua):
    """Every drawn Appearance texture, in draw order."""
    g = lua.globals()
    items = []
    for index in range(1, len(g.TEST_objects) + 1):
        o = g.TEST_objects[index]
        if o.kind != "texture" or not o.path or not shown(o):
            continue
        items.append((frame_order(o.parent) + (LAYER_RANK[o.layer], o.sublevel or 0, o.id), o))
    return [o for _key, o in sorted(items, key=lambda item: item[0])]


def texture_name(o):
    base = o.path.rsplit("\\", 1)[1][:-4]
    return "whole" if "\\Whole\\" in o.path else base


def render(lua, preset, background=BACKGROUND_COLOUR):
    """(screen image, drawn names): every drawn Appearance texture over the background."""
    width, height = harness.GEOMETRY[preset]["screen"]
    canvas = Image.new("RGBA", (width, height), background)
    names = set()
    for o in drawn(lua):
        names.add(texture_name(o))
        piece = drawing(file_of(o.path), [o.coords[i] for i in range(1, 5)], int(o.width), int(o.height))
        canvas.alpha_composite(piece, (int(o.x), int(-o.y)))
    return canvas, names


def difference(a, b):
    """(largest channel difference, number of differing pixels)."""
    import numpy
    diff = numpy.asarray(ImageChops.difference(a, b))
    return int(diff.max()), int(diff.any(axis=2).sum())


def signature(lists):
    """(count, signature) of the part and ornament placements; Composition.lua computes the same values."""
    count, value = 0, 0
    for rows in lists:
        for r in rows:
            count += 1
            for key in ("x", "y", "width", "height"):
                value = (value * 31 + int(r[key])) % SIGNATURE_MODULUS
    return count, value


def design(theme, preset):
    """Today's design draw of a theme and preset as a dict: image (RGBA canvas), top (canvas top row on the
    screen), bounds, count, signature, frame (the frame parts alone on the canvas), crest (rect or None),
    ring (outer, inner) and lua (the session)."""
    lua = session(theme, preset, whole=False)
    comp = lua.globals().DevilForever_Composition
    plan = comp.partsPlan
    if plan.whole:
        raise SystemExit("%s %s: design session drew a whole image" % (theme, preset))
    bounds = plain(plan.bounds)
    rows = [plain(plan.placements[i]) for i in range(1, len(plan.placements) + 1)]
    ornaments = [plain(plan.ornaments[i]) for i in range(1, len(plan.ornaments) + 1)]
    items = drawn(lua)
    if not items:
        raise SystemExit("%s %s: nothing drawn" % (theme, preset))
    width = int(bounds["width"])
    top = min([int(-o.y) for o in items] + [int(bounds["top"])])
    bottom = max([int(-o.y) + int(o.height) for o in items] + [int(bounds["bottom"])])
    for o in items:
        if int(o.x) < 0 or int(o.x) + int(o.width) > width or int(-o.y) < 0:
            raise SystemExit("%s %s: %s drawn outside the screen" % (theme, preset, o.path))
    full, _names = render(lua, preset, CLEAR)
    image = full.crop((0, top, width, bottom))
    frame = Image.new("RGBA", image.size, CLEAR)
    order = sorted(range(len(rows)), key=lambda i: (LAYER_RANK[rows[i]["layer"]], rows[i]["sublevel"], i))
    for r in (rows[i] for i in order):
        if r["part"] in FRAME_EXCLUDED:
            continue
        piece = drawing(file_of(r["path"]), r["coords"], int(r["width"]), int(r["height"]))
        frame.alpha_composite(piece, (int(r["x"]), int(r["y"]) - top))
    crest = next(([int(r["x"]), int(r["y"]), int(r["x"] + r["width"]), int(r["y"] + r["height"])]
                  for r in rows if r["part"] == "deck_crest"), None)
    surround = plain(comp.surroundPlan)
    ring = None
    if surround and len(surround["groups"]) == 1:
        outer = [int(surround["groups"][0]["outer"][k]) for k in ("x1", "y1", "x2", "y2")]
        border = int(comp.parts.SurroundBorder(theme, preset))
        ring = (outer, [outer[0] + border, outer[1] + border, outer[2] - border, outer[3] - border])
    count, value = signature([rows, ornaments])
    return {"image": image, "top": top, "bounds": bounds, "count": count, "signature": value, "frame": frame,
            "crest": crest, "ring": ring, "lua": lua, "ornaments": ornaments}


def openings(preset):
    """{name: [x1, y1, x2, y2]} screen rectangles that decorations must leave clear: the chat panes and the minimap
    inset by the section border, and the Dominos bar 1-3 button rectangles of the preset."""
    geometry = harness.GEOMETRY[preset]
    border = int(harness.runtime().globals().DevilForever_Composition.parts.sizes[preset].border)
    result = {}
    for key in PANES:
        it = geometry["items"][key]
        x1, y1 = int(it["x"]), int(-it["y"])
        result[key] = [x1 + border, y1 + border, x1 + int(it["width"]) - border, y1 + int(it["height"]) - border]
    for index, rect in enumerate(geometry["visible"], 1):
        result["bar%d" % index] = [int(rect["x1"]), int(rect["y1"]), int(rect["x2"]), int(rect["y2"])]
    return result


def bars_union(preset):
    v = harness.GEOMETRY[preset]["visible"]
    return [min(r["x1"] for r in v), min(r["y1"] for r in v), max(r["x2"] for r in v), max(r["y2"] for r in v)]


def spec_gate(theme, preset, d):
    """(ok, problems, notes) of the spec gate on a design dict."""
    import numpy
    problems, notes = [], []
    top = d["top"]
    image, frame = numpy.asarray(d["image"]), numpy.asarray(d["frame"])
    deco = (image != frame).any(axis=2)
    height = deco.shape[0]
    crest = d["crest"]
    for name, (x1, y1, x2, y2) in openings(preset).items():
        if y1 < top or y2 > top + height:
            problems.append("%s opening %r outside the canvas rows %d..%d" % (name, [x1, y1, x2, y2], top, top + height))
            continue
        mask = numpy.zeros_like(deco)
        mask[y1 - top:y2 - top, x1:x2] = True
        inside = deco & mask
        if crest and name == "chat3":
            cmask = numpy.zeros_like(deco)
            cmask[crest[1] - top:crest[3] - top, crest[0]:crest[2]] = True
            crest_pixels = int((inside & cmask).sum())
            if crest_pixels:
                notes.append("chat3: crest %r covers %d px inside the pane (designed crest)" % (crest, crest_pixels))
            inside = inside & ~cmask
        count = int(inside.sum())
        if count:
            ys, xs = numpy.nonzero(inside)
            problems.append("%s: %d decoration px inside %r (box x %d..%d y %d..%d)"
                            % (name, count, [x1, y1, x2, y2], xs.min(), xs.max() + 1, ys.min() + top, ys.max() + 1 + top))
    union = [int(v) for v in bars_union(preset)]
    if not d["ring"]:
        problems.append("no single surround ring at the design layout")
    elif d["ring"][1] != union:
        problems.append("ring inner %r != Dominos bars 1-3 %r" % (d["ring"][1], union))
    return not problems, problems, notes


def cut_write(root, theme, preset, name, image, left, top):
    folder = os.path.join(root, "Themes", theme, "Whole", preset)
    os.makedirs(folder, exist_ok=True)
    pieces = []
    for number, (x, y, w, h) in enumerate(pieces_of(*image.size), 1):
        rel = piece_file(theme, preset, name, number)
        with open(os.path.join(root, *rel.split("\\")), "wb") as fh:
            fh.write(hud_parts.tga_bytes(image.crop((x, y, x + w, y + h))))
        pieces.append({"file": rel, "x": left + x, "y": top + y, "width": w, "height": h, "canvas": [w, h]})
    return pieces


def retire_stale(root, theme, preset, pieces):
    """Moves Whole/<preset> files the piece list does not name out of the shipped tree (root = Appearance) or
    into root/retired (test roots); returns the moved names."""
    folder = os.path.join(root, "Themes", theme, "Whole", preset)
    named = {p["file"].rsplit("\\", 1)[1] for p in pieces}
    moved = []
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if name in named:
            continue
        target = os.path.join(RETIRED if root == APPEARANCE else os.path.join(root, "retired"), theme, preset)
        os.makedirs(target, exist_ok=True)
        shutil.move(os.path.join(folder, name), os.path.join(target, name))
        moved.append(name)
    return moved


def rejoin(root, pieces, size, left, top):
    joined = Image.new("RGBA", size, CLEAR)
    for p in pieces:
        problems, art = hud_parts.read_tga(os.path.join(root, *p["file"].split("\\")))
        if problems or art.size != tuple(p["canvas"]):
            raise SystemExit("%s: %s canvas %r" % (p["file"], problems, art and art.size))
        outside = art.copy()
        outside.paste(CLEAR, (0, 0, p["width"], p["height"]))
        if outside.getchannel("A").getextrema()[1]:
            raise SystemExit("%s: visible pixels outside the drawing" % p["file"])
        joined.paste(art.crop((0, 0, p["width"], p["height"])), (p["x"] - left, p["y"] - top))
    return joined


def load_manifest(root):
    path = os.path.join(root, "WholeFrames.lua")
    if not os.path.isfile(path):
        return {}
    from lupa import lua51
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    with open(path, "rb") as fh:
        fn = lua.globals().loadstring(fh.read(), b"@WholeFrames.lua")
    (fn[0] if isinstance(fn, tuple) else fn)()
    return plain(lua.globals().DevilForever_WholeFrames) or {}


def write_manifest(root, data):
    lines = ["-- Whole HUD images per theme and preset, generated by Collection/tools/hud_whole_art.py; do not edit.",
             "-- One image holds everything the composition draws at the design layout (frame parts, pane backings,",
             "-- rivets, crest, every ornament and the bar surround ring), cut into power-of-two pieces (at most %d"
             % MAX_PIECE,
             "-- pixels a side); each piece is the top-left width x height of its canvas and lies at x, y (root pixels).",
             "-- top, bottom, width = plan bounds; count, signature = the part and ornament placements (Composition.lua",
             "-- draws the pieces, and nothing else of the composition, only when today's plan gives the same values).",
             "DevilForever_WholeFrames = {"]
    for theme in THEMES:
        if theme not in data:
            continue
        lines.append('  ["%s"] = {' % theme)
        for preset in PRESETS:
            e = data[theme].get(preset)
            if not e:
                continue
            lines.append("    %s = {top = %d, bottom = %d, width = %d, count = %d, signature = %d, pieces = {"
                         % (preset, e["top"], e["bottom"], e["width"], e["count"], e["signature"]))
            lines += ['      {file = "%s", x = %d, y = %d, width = %d, height = %d, canvas = {%d, %d}},'
                      % (p["file"].replace("\\", "\\\\"), p["x"], p["y"], p["width"], p["height"], p["canvas"][0],
                         p["canvas"][1]) for p in e["pieces"]]
            lines.append("    }},")
        lines.append("  },")
    lines.append("}")
    with open(os.path.join(root, "WholeFrames.lua"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def entry_of(d, pieces):
    b = d["bounds"]
    return {"top": int(b["top"]), "bottom": int(b["bottom"]), "width": int(b["width"]), "count": d["count"],
            "signature": d["signature"], "pieces": pieces}


def build(root=APPEARANCE):
    data, written = {}, 0
    for theme in THEMES:
        for preset in PRESETS:
            d = design(theme, preset)
            pieces = cut_write(root, theme, preset, "frame", d["image"], 0, d["top"])
            moved = retire_stale(root, theme, preset, pieces)
            data.setdefault(theme, {})[preset] = entry_of(d, pieces)
            written += len(pieces)
            print("whole %s %s %dx%d top=%d pieces=%d placements=%d retired=%s"
                  % (theme, preset, d["image"].size[0], d["image"].size[1], d["top"], len(pieces), d["count"],
                     ",".join(moved) or "-"))
    write_manifest(root, data)
    print("pieces=%d data=%s" % (written, os.path.join(root, "WholeFrames.lua")))


def whole_state(lua, preset):
    """(render, names, surround shown) of a session now."""
    image, names = render(lua, preset)
    comp = lua.globals().DevilForever_Composition
    return image, names, bool(comp.surround and comp.surround.shown)


def check(root=APPEARANCE):
    """Whole gates and the spec gate for the whole set under ``root``."""
    _whole_root[0] = root
    failures, spec_failures = 0, 0
    data = load_manifest(root)
    for theme in THEMES:
        for preset in PRESETS:
            d = design(theme, preset)
            before, _names = render(d["lua"], preset)
            lua = session(theme, preset, whole=True)
            after, names, surround = whole_state(lua, preset)
            peak, count = difference(before, after)
            entry = data.get(theme, {}).get(preset)
            jcount = -1
            if entry:
                _jp, jcount = difference(d["image"], rejoin(root, entry["pieces"], d["image"].size, 0, d["top"]))
            g = lua.globals()
            g.DominosFrame1.x1, g.DominosFrame1.x2 = g.DominosFrame1.x1 - 40, g.DominosFrame1.x2 - 40
            g.TEST_masque = False
            lua.execute("DominosFrame1:Layout()")
            moved, moved_names, moved_surround = whole_state(lua, preset)
            _mp, mcount = difference(after, moved)
            ok = (names == {"whole"} and not surround and peak <= ROUNDING and jcount == 0
                  and moved_names == {"whole"} and not moved_surround and mcount == 0)
            failures += not ok
            print("%s %s %s drawn=%s surround=%s render max=%d differing=%d | pieces differing=%d | bar moved, no Onyx:"
                  " drawn=%s surround=%s differing=%d"
                  % ("PASS" if ok else "FAIL", theme, preset, ",".join(sorted(names)), surround, peak, count, jcount,
                     ",".join(sorted(moved_names)), moved_surround, mcount))
            sok, problems, notes = spec_gate(theme, preset, d)
            spec_failures += not sok
            print("SPEC %s %s %s%s" % ("PASS" if sok else "FAIL", theme, preset,
                                       "".join(" | " + p for p in problems) + "".join(" | note: " + n for n in notes)))
    total = len(THEMES) * len(PRESETS)
    print("whole checks=%d failed=%d spec checks=%d failed=%d" % (total, failures, total, spec_failures))
    return 1 if failures or spec_failures else 0


def preview(out):
    if hud_parts.inside(out, hud_parts.ADDONS):
        raise SystemExit("--preview OUT must be outside Collection/AddOns")
    os.makedirs(out, exist_ok=True)
    for preset in PRESETS:
        images = [design(theme, preset)["image"] for theme in THEMES]
        width, gap = images[0].size[0], 8
        sheet = Image.new("RGBA", (width, sum(i.size[1] + gap for i in images)), (16, 17, 20, 255))
        y = 0
        for image in images:
            sheet.alpha_composite(image, (0, y))
            y += image.size[1] + gap
        if width != 1920:
            sheet = sheet.resize((1920, round(sheet.size[1] * 1920 / width)), Image.LANCZOS)
        path = os.path.join(out, "whole-%s-1920.png" % preset)
        sheet.convert("RGB").save(path)
        print("preview %s themes=%s" % (path, ",".join(THEMES)))


def sheets(out, presets):
    """Per theme and preset: <theme>-<preset>.png = the drawn bottom HUD with the shipped whole set (opaque
    background, canvas rows); <theme>-<preset>-openings.png = the same with the openings outlined (chat panes and
    minimap red, Dominos bars cyan, ring inner yellow)."""
    if hud_parts.inside(out, hud_parts.ADDONS):
        raise SystemExit("--sheets OUT must be outside Collection/AddOns")
    os.makedirs(out, exist_ok=True)
    for theme in THEMES:
        for preset in presets:
            d = design(theme, preset)
            lua = session(theme, preset, whole=True)
            image, names = render(lua, preset)
            top, bottom = d["top"], d["top"] + d["image"].size[1]
            crop = image.crop((0, top, image.size[0], bottom)).convert("RGB")
            crop.save(os.path.join(out, "%s-%s.png" % (theme, preset)))
            draw = ImageDraw.Draw(crop)
            for name, (x1, y1, x2, y2) in openings(preset).items():
                draw.rectangle((x1, y1 - top, x2 - 1, y2 - 1 - top), outline=(0, 255, 255) if name.startswith("bar")
                               else (255, 40, 40))
            if d["ring"]:
                x1, y1, x2, y2 = d["ring"][1]
                draw.rectangle((x1 - 1, y1 - 1 - top, x2, y2 - top), outline=(255, 230, 0))
            crop.save(os.path.join(out, "%s-%s-openings.png" % (theme, preset)))
            print("sheet %s %s %dx%d drawn=%s" % (theme, preset, crop.size[0], crop.size[1], ",".join(sorted(names))))


# Repaint hand-off: export, ingest ---------------------------------------------------------------

TEST_ROOT = os.path.join(REPO, "work", "whole-r383", "test-root")
KEEP_OUT = ("The image is the whole bottom HUD at 1 image pixel = 1 screen pixel, RGBA, exactly canvas.width x "
            "canvas.height; canvas pixel (x, y) = screen pixel (x, y + canvas.origin_on_screen[1]). Every pixel "
            "inside each rectangle of 'openings' (chat panes and minimap inset by the section border, Dominos bar 1-3 "
            "button rectangles) must stay exactly as in the given whole image: no decoration, ring, shoulder or "
            "ornament may reach into them. The ring's inner edge must stay at ring.inner (= the Dominos bars): inside "
            "the ring band (ring.outer minus ring.inner) every pixel that is opaque (alpha 255) in the given image must "
            "stay opaque, so the painted ring meets the bar openings on all four sides. "
            "Alpha 0 where nothing is drawn; keep the canvas size.")


def export(theme, out):
    if hud_parts.inside(out, hud_parts.ADDONS):
        raise SystemExit("--export OUT must be outside Collection/AddOns")
    os.makedirs(out, exist_ok=True)
    spec = {"theme": theme, "rules": KEEP_OUT, "presets": {}}
    for preset in PRESETS:
        d = design(theme, preset)
        image, top = d["image"], d["top"]
        image.save(os.path.join(out, "whole-%s.png" % preset))
        d["frame"].save(os.path.join(out, "frame-%s.png" % preset))
        geometry = harness.GEOMETRY[preset]
        panels = {k: {"x": v["x"], "y": -v["y"], "width": v["width"], "height": v["height"]}
                  for k, v in geometry["items"].items()}
        sok, problems, notes = spec_gate(theme, preset, d)
        spec["presets"][preset] = {
            "screen": list(geometry["screen"]),
            "canvas": {"width": image.size[0], "height": image.size[1], "origin_on_screen": [0, top]},
            "plan_bounds": {k: d["bounds"][k] for k in ("top", "split", "bottom", "width")},
            "openings": openings(preset),
            "ring": {"outer": d["ring"][0], "inner": d["ring"][1]} if d["ring"] else None,
            "bars_visible": geometry["visible"],
            "panels": panels,
            "ornaments": [{"file": o["path"][len(PREFIX):].replace("\\", "/"), "x": int(o["x"]), "y": int(o["y"]),
                           "width": int(o["width"]), "height": int(o["height"]), "above_surround": bool(o["above"])}
                          for o in d["ornaments"]],
            "spec_gate_today": {"pass": sok, "problems": problems, "notes": notes},
            "return_file": "whole-%s.png" % preset,
            "coordinates": "screen pixels [x1, y1, x2, y2] half-open; canvas pixel = screen pixel minus origin_on_screen"}
        print("export %s %s whole=%dx%d top=%d spec=%s" % (theme, preset, image.size[0], image.size[1], top,
                                                           "PASS" if sok else "FAIL"))
    with open(os.path.join(out, "spec.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("export %s -> %s" % (theme, out))


def ring_band_gaps(d, painted):
    """{side: pixels} of the ring band (outer minus inner) that are opaque in today's image but not in painted;
    sides = the four strips between the outer and the inner rectangle (corners count to top and bottom)."""
    import numpy
    if not d["ring"]:
        return {}
    (ox1, oy1, ox2, oy2), (ix1, iy1, ix2, iy2) = d["ring"]
    top = d["top"]
    was = numpy.asarray(d["image"])[:, :, 3] == 255
    now = numpy.asarray(painted)[:, :, 3] == 255
    gap = was & ~now
    strips = {"top": (ox1, oy1, ox2, iy1), "bottom": (ox1, iy2, ox2, oy2), "left": (ox1, iy1, ix1, iy2),
              "right": (ix2, iy1, ox2, iy2)}
    result = {}
    for side, (x1, y1, x2, y2) in strips.items():
        n = int(gap[y1 - top:y2 - top, x1:x2].sum())
        if n:
            result[side] = n
    return result


def ingest(theme, src, root):
    """Ingest SRC/whole-<preset>.png for a theme into root; returns the number of failed gates. A preset that
    fails a gate leaves root as it was for that preset (its manifest entry and piece files untouched)."""
    import numpy
    import tempfile
    os.makedirs(root, exist_ok=True)
    data = load_manifest(root)
    failures, ingested = 0, {}
    for preset in PRESETS:
        _whole_root[0] = APPEARANCE
        d = design(theme, preset)
        top = d["top"]
        painted = Image.open(os.path.join(src, "whole-%s.png" % preset)).convert("RGBA")
        gates, detail = {"size": painted.size == d["image"].size}, []
        if gates["size"]:
            new, old = numpy.asarray(painted), numpy.asarray(d["image"])
            changed = []
            for name, (x1, y1, x2, y2) in openings(preset).items():
                n = int((new[y1 - top:y2 - top, x1:x2] != old[y1 - top:y2 - top, x1:x2]).any(axis=2).sum())
                if n:
                    changed.append("%s=%d" % (name, n))
            gaps = ring_band_gaps(d, painted)
            gates["openings_unchanged"] = not changed
            gates["ring_band_opaque"] = not gaps
            if changed:
                detail.append("changed " + ",".join(changed))
            if gaps:
                detail.append("ring band gaps " + ",".join("%s=%d" % kv for kv in gaps.items()))
        else:
            detail.append("size %r, canvas %r" % (painted.size, d["image"].size))
        pieces = None
        if all(gates.values()):  # staged first: root changes only when every gate passes
            stage = tempfile.mkdtemp(prefix="whole-ingest-")
            pieces = cut_write(stage, theme, preset, "frame", painted, 0, top)
            _fp, fcount = difference(painted, rejoin(stage, pieces, painted.size, 0, top))
            gates["rejoin"] = fcount == 0
            if gates["rejoin"]:
                folder = os.path.join(root, "Themes", theme, "Whole", preset)
                os.makedirs(folder, exist_ok=True)
                for p in pieces:
                    rel = os.path.join(*p["file"].split("\\"))
                    shutil.copyfile(os.path.join(stage, rel), os.path.join(root, rel))
                retire_stale(root, theme, preset, pieces)
        ok = all(gates.values())
        print("%s %s %s gates %s%s" % ("PASS" if ok else "FAIL", theme, preset,
                                       " ".join("%s=%s" % kv for kv in gates.items()),
                                       "".join(" | " + x for x in detail)))
        failures += not ok
        if ok:
            data.setdefault(theme, {})[preset] = entry_of(d, pieces)
            ingested[preset] = (painted, top)
    write_manifest(root, data)
    _whole_root[0] = root
    for preset, (painted, top) in ingested.items():
        lua = session(theme, preset, whole=True)
        after, names, surround = whole_state(lua, preset)
        expected = Image.new("RGBA", after.size, BACKGROUND_COLOUR)
        expected.alpha_composite(painted, (0, top))
        _peak, count = difference(expected, after)
        ok = names == {"whole"} and not surround and count == 0
        failures += not ok
        print("%s %s %s render drawn=%s surround=%s differs_from_painted=%d"
              % ("PASS" if ok else "FAIL", theme, preset, ",".join(sorted(names)), surround, count))
    _whole_root[0] = APPEARANCE
    print("ingest %s root=%s failed=%d" % (theme, root, failures))
    return failures


def root_state(root, theme, preset):
    """(manifest entry, {file name: bytes}) of one theme and preset under root."""
    folder = os.path.join(root, "Themes", theme, "Whole", preset)
    files = {}
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        with open(os.path.join(folder, name), "rb") as fh:
            files[name] = fh.read()
    return load_manifest(root).get(theme, {}).get(preset), files


def selftest_ingest(theme):
    """Export, tint the whole image outside the openings (a non-identical repaint), ingest into a temporary folder,
    run the gates; then two repaints that must fail and leave that root unchanged for their preset: a gap in the
    uhd ring band (the innermost opaque column of its left side cleared) and a qhd image of the wrong size."""
    import tempfile
    work = tempfile.mkdtemp(prefix="whole-selftest-")
    export(theme, os.path.join(work, "input"))
    spec = json.load(open(os.path.join(work, "input", "spec.json"), encoding="utf-8"))
    src = os.path.join(work, "src")
    os.makedirs(src)
    for preset in PRESETS:
        image = Image.open(os.path.join(work, "input", "whole-%s.png" % preset)).convert("RGBA")
        r, g, b, a = image.split()
        tinted = Image.merge("RGBA", (r.point(lambda v: v * 3 // 4), g, b.point(lambda v: min(255, v + 30)), a))
        top = spec["presets"][preset]["canvas"]["origin_on_screen"][1]
        for x1, y1, x2, y2 in spec["presets"][preset]["openings"].values():
            tinted.paste(image.crop((x1, y1 - top, x2, y2 - top)), (x1, y1 - top))
        tinted.save(os.path.join(src, "whole-%s.png" % preset))
    root = os.path.join(work, "root")
    failures = ingest(theme, src, root)
    print("selftest-ingest %s positive failed=%d" % (theme, failures))
    negatives = 0
    for preset, label in (("uhd", "ring band gap"), ("qhd", "wrong size")):
        bad = os.path.join(work, "src-" + preset)
        shutil.copytree(src, bad)
        path = os.path.join(bad, "whole-%s.png" % preset)
        image = Image.open(path).convert("RGBA")
        if preset == "uhd":
            ring = spec["presets"][preset]["ring"]
            top = spec["presets"][preset]["canvas"]["origin_on_screen"][1]
            ix1, iy1, _ix2, iy2 = ring["inner"]
            alpha = image.getchannel("A")
            x = next(x for x in range(ix1 - 1, ring["outer"][0] - 1, -1)  # innermost opaque column of the left side
                     if alpha.crop((x, iy1 - top, x + 1, iy2 - top)).getextrema()[1] == 255)
            image.paste(CLEAR, (x, iy1 - top, x + 1, iy2 - top))
        else:
            image = image.crop((0, 0, image.size[0], image.size[1] - 1))
        image.save(path)
        before = root_state(root, theme, preset)
        failed = ingest(theme, bad, root)
        unchanged = root_state(root, theme, preset) == before
        ok = failed == 1 and unchanged
        negatives += not ok
        print("%s selftest-ingest %s negative %s %s: failed gates=%d root unchanged=%s"
              % ("PASS" if ok else "FAIL", theme, preset, label, failed, unchanged))
    print("selftest-ingest %s folder=%s failed=%d negative failed=%d" % (theme, work, failures, negatives))
    return 1 if failures or negatives else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true", help="write the whole images and WholeFrames.lua")
    group.add_argument("--check", action="store_true", help="whole gates and spec gate")
    group.add_argument("--preview", metavar="OUT", help="write stacked preview PNGs")
    group.add_argument("--sheets", metavar="OUT", help="write per-theme bottom HUD sheets")
    group.add_argument("--export", nargs=2, metavar=("THEME", "OUT"), help="write repaint inputs into OUT")
    group.add_argument("--ingest", nargs=2, metavar=("THEME", "SRC"), help="ingest SRC/whole-<preset>.png")
    group.add_argument("--selftest-ingest", metavar="THEME", help="export, tint, ingest into a temporary folder")
    parser.add_argument("--ship", action="store_true", help="with --ingest: write into Collection/AddOns")
    parser.add_argument("--root", help="with --check or --ingest: folder of WholeFrames.lua and the pieces")
    parser.add_argument("--presets", default="qhd,uhd", help="with --sheets: comma-separated presets")
    args = parser.parse_args()
    if args.root and not (args.check or args.ingest):
        parser.error("--root goes with --check or --ingest only")
    if args.ship and not args.ingest:
        parser.error("--ship goes with --ingest only")
    if args.ship and args.root:
        parser.error("--ship and --root exclude each other")
    for theme in [t for t in ((args.export or [None])[0], (args.ingest or [None])[0], args.selftest_ingest) if t]:
        if theme not in THEMES:
            parser.error("unknown theme %s" % theme)
    if args.export:
        export(*args.export)
        return 0
    if args.ingest:
        root = APPEARANCE if args.ship else (args.root or TEST_ROOT)
        if not args.ship and hud_parts.inside(root, hud_parts.ADDONS):
            parser.error("writing into Collection/AddOns needs --ship")
        return 1 if ingest(args.ingest[0], args.ingest[1], root) else 0
    if args.selftest_ingest:
        return selftest_ingest(args.selftest_ingest)
    if args.build:
        build()
        return 0
    if args.check:
        return check(args.root or APPEARANCE)
    if args.sheets:
        presets = [p for p in args.presets.split(",") if p]
        if any(p not in PRESETS for p in presets):
            parser.error("unknown preset in %s" % args.presets)
        sheets(args.sheets, presets)
        return 0
    preview(args.preview)
    return 0


if __name__ == "__main__":
    sys.exit(main())
