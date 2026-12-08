"""Whole HUD frame images per theme and preset (development tool, not shipped).

Usage:
  python -I Collection/tools/hud_whole_art.py --build            # write Themes/<theme>/Whole/<preset>/ and WholeFrames.lua
  python -I Collection/tools/hud_whole_art.py --check            # pixel gates (whole draw == parts draw, pieces == whole)
  python -I Collection/tools/hud_whole_art.py --preview OUT      # one PNG per preset, every theme's whole image stacked

Composition.lua runs in the Lua 5.1 harness of Collection/tests/composition/parts.py (production
registration, OrnamentsData.lua, Dominos bars 1-3 with Onyx Normals of the preset). The whole image of a
theme and preset is every part placement Composition:GetPartsPlan returns except the rivets and the crest
(those stay parts; the ornaments and the bar surround stay as they are), pasted in draw order (layer, then
sublevel, then plan order) on a transparent canvas covering x 0..width, y top..bottom of the plan bounds.
It is cut at 1:1 into a grid of pieces whose widths and heights are powers of two (the binary parts
of the image width and height, at most MAX_PIECE), so each piece fills its canvas exactly; each is
written as a 32-bit uncompressed TGA ``Themes/<theme>/Whole/<preset>/frame_<n>.tga``. ``WholeFrames.lua`` lists the pieces with the plan
bounds and the count and signature of the replaced placements (Composition.lua draws the pieces only
when they match today's plan).

``--check`` renders, per theme and preset, everything the game shows on the frame (composition frame,
ornaments, surround; draw order strata, level, layer, sublevel, creation order) over an opaque background
once with WholeFrames.lua loaded and once without, and compares pixel for pixel; it also re-joins the
piece files and compares them with a fresh assembly from today's part files. Exit 1 on any difference.

``--build --with-surround OUT`` (test only, not shipped; OUT outside Collection/AddOns) also builds today's
bar surround as a separate ring image (``ring_<n>.tga``, the same power-of-two cutting, covering the ring's
outer rectangle; manifest ``ring = {rect = {x1, y1, x2, y2}, pieces = {...}}``) and writes the pieces and
WholeFrames.lua under OUT. ``--check --root OUT`` checks such a set: the ring pieces must be drawn in place
of the surround parts and the render must still equal today's.

Repaint hand-off (outside Collection/AddOns unless ``--ship``):
``--export THEME OUT`` writes OUT/input/concept-<preset>.png (today's frame image with today's ring, no
ornaments, no rivets/crest; RGBA, exactly the frame rectangle), ornaments-<preset>.png (the ornament layer
alone on the same canvas) and spec.json (rectangles and rules per preset).
``--ingest THEME SRC [--root OUT | --ship]`` reads SRC/whole-<preset>.png (frame + ring, no ornaments), puts
the pixels of the ring band (ring outer rectangle minus its inner opening) into a ring image and everything
else into the frame image (the frame keeps today's pixels in the ring band, shown only when the ring is not
drawn), cuts both into power-of-two pieces, writes them and the theme's WholeFrames.lua entries under OUT
(default work/whole-r383/test-root; ``--ship`` = Collection/AddOns/DevilForever_Appearance) and runs the
ingest gates.
``--selftest-ingest THEME`` exports, tints the concept, ingests into a temporary folder and runs the gates.
"""

import argparse
import os
import sys

from PIL import Image, ImageChops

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
KEPT_PARTS = ("rivet", "deck_crest")  # drawn as parts over the whole image
LAYER_RANK = {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2, "OVERLAY": 3}
STRATA = ("BACKGROUND", "LOW", "MEDIUM", "HIGH", "DIALOG", "FULLSCREEN", "FULLSCREEN_DIALOG", "TOOLTIP")
BACKGROUND_COLOUR = (16, 17, 20, 255)
SIGNATURE_MODULUS = 1000000007


def power_of_two(n):
    value = 1
    while value < n:
        value *= 2
    return value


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


def paste(canvas, rows, left, top, where):
    """Pastes placement rows 1:1 onto canvas with (left, top) at its corner; every row must lie inside."""
    for r in rows:
        for key in ("x", "y", "width", "height"):
            if r[key] != int(r[key]):
                raise ValueError("%s %s: non-integer %s %r" % (where, r["part"], key, r[key]))
        if (r["x"] < left or r["y"] < top or r["x"] + r["width"] > left + canvas.size[0]
                or r["y"] + r["height"] > top + canvas.size[1]):
            raise ValueError("%s %s outside the image rectangle" % (where, r["part"]))
        piece = drawing(file_of(r["path"]), r["coords"], int(r["width"]), int(r["height"]))
        canvas.alpha_composite(piece, (int(r["x"] - left), int(r["y"] - top)))


def assemble(theme, preset, with_surround=False):
    """(whole RGBA image, plan bounds, replaced placement rows, ring) from today's plan and part files; ring =
    (ring RGBA image, outer rect [x1, y1, x2, y2]) of today's single surround ring with ``with_surround``, else None."""
    lua = session(theme, preset, whole=False)
    comp = lua.globals().DevilForever_Composition
    plan = comp.partsPlan
    bounds = plain(plan.bounds)
    rows = [plain(plan.placements[i]) for i in range(1, len(plan.placements) + 1)]
    rows = [r for r in rows if r["part"] not in KEPT_PARTS]
    top, bottom, width = bounds["top"], bounds["bottom"], bounds["width"]
    canvas = Image.new("RGBA", (int(width), int(bottom - top)), (0, 0, 0, 0))
    order = sorted(range(len(rows)), key=lambda i: (LAYER_RANK[rows[i]["layer"]], rows[i]["sublevel"], i))
    paste(canvas, [rows[i] for i in order], 0, top, "%s %s" % (theme, preset))
    ring = None
    if with_surround:
        surround = plain(comp.surroundPlan)
        if len(surround["groups"]) != 1:
            raise ValueError("%s %s: surround is not one ring" % (theme, preset))
        rect = [int(surround["groups"][0]["outer"][k]) for k in ("x1", "y1", "x2", "y2")]
        sur = surround["placements"]
        image = Image.new("RGBA", (rect[2] - rect[0], rect[3] - rect[1]), (0, 0, 0, 0))
        paste(image, [sur[i] for i in sorted(range(len(sur)), key=lambda i: (sur[i]["sublevel"], i))],
              rect[0], rect[1], "%s %s ring" % (theme, preset))
        ring = (image, rect)
    return canvas, bounds, rows, ring


def signature(rows):
    """(count, signature) of the replaced placements; Composition.lua computes the same values."""
    value = 0
    for r in rows:
        for key in ("x", "y", "width", "height"):
            value = (value * 31 + int(r[key])) % SIGNATURE_MODULUS
    return len(rows), value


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


def write_pieces(root, theme, preset, name, image, left, top, indent):
    """Writes the power-of-two pieces of image (corner at root pixel left, top); manifest lines."""
    lines = []
    for number, (x, y, width, height) in enumerate(pieces_of(*image.size), 1):
        rel = piece_file(theme, preset, name, number)
        with open(os.path.join(root, *rel.split("\\")), "wb") as fh:
            fh.write(hud_parts.tga_bytes(image.crop((x, y, x + width, y + height))))
        lines.append('%s{file = "%s", x = %d, y = %d, width = %d, height = %d, canvas = {%d, %d}},'
                     % (indent, rel.replace("\\", "\\\\"), left + x, top + y, width, height, width, height))
    return lines


def build(root=APPEARANCE, with_surround=False):
    lines = ["-- Whole HUD frame images per theme and preset, generated by Collection/tools/hud_whole_art.py; do not edit.",
             "-- One image holds every part the frame draws except the rivets and the crest, cut into power-of-two",
             "-- pieces (at most %d pixels a side); each piece is the top-left width x height of its canvas and lies"
             % MAX_PIECE,
             "-- at x, y (root pixels). top, bottom, width = plan bounds; count, signature = the replaced part",
             "-- placements (Composition.lua draws the pieces only when today's plan gives the same values).",
             "-- ring (optional) = a separate bar surround image for outer rectangle rect (x1, y1, x2, y2), drawn in",
             "-- place of the surround parts only while today's surround is one ring with exactly that rectangle.",
             "DevilForever_WholeFrames = {"]
    written = 0
    for theme in THEMES:
        lines.append("  [%s] = {" % ('"' + theme + '"'))
        for preset in PRESETS:
            image, bounds, rows, ring = assemble(theme, preset, with_surround)
            count, value = signature(rows)
            top = int(bounds["top"])
            folder = os.path.join(root, "Themes", theme, "Whole", preset)
            os.makedirs(folder, exist_ok=True)
            lines.append("    %s = {top = %d, bottom = %d, width = %d, count = %d, signature = %d, pieces = {"
                         % (preset, top, int(bounds["bottom"]), int(bounds["width"]), count, value))
            frame = write_pieces(root, theme, preset, "frame", image, 0, top, "      ")
            lines += frame + ["    }},"]
            written += len(frame)
            if ring:
                rect = ring[1]
                lines[-1] = "    },"
                lines.append("      ring = {rect = {%d, %d, %d, %d}, pieces = {" % tuple(rect))
                pieces = write_pieces(root, theme, preset, "ring", ring[0], rect[0], rect[1], "        ")
                lines += pieces + ["      }},", "    },"]
                written += len(pieces)
            print("whole %s %s %dx%d pieces=%d replaced=%d ring=%s"
                  % (theme, preset, image.size[0], image.size[1], len(frame), count, ring and ring[1]))
        lines.append("  },")
    lines.append("}")
    with open(os.path.join(root, "WholeFrames.lua"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    print("pieces=%d data=%s" % (written, os.path.join(root, "WholeFrames.lua")))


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


def render(lua, preset):
    """(screen image, drawn names): every drawn Appearance texture over an opaque background."""
    g = lua.globals()
    width, height = harness.GEOMETRY[preset]["screen"]
    canvas = Image.new("RGBA", (width, height), BACKGROUND_COLOUR)
    items = []
    for index in range(1, len(g.TEST_objects) + 1):
        o = g.TEST_objects[index]
        if o.kind != "texture" or not o.path or not shown(o):
            continue
        items.append((frame_order(o.parent) + (LAYER_RANK[o.layer], o.sublevel or 0, o.id), o))
    names = set()
    for _key, o in sorted(items, key=lambda item: item[0]):
        base = o.path.rsplit("\\", 1)[1][:-4]
        names.add(("ring" if base.startswith("ring_") else "whole") if "\\Whole\\" in o.path else base)
        piece = drawing(file_of(o.path), [o.coords[i] for i in range(1, 5)], int(o.width), int(o.height))
        canvas.alpha_composite(piece, (int(o.x), int(-o.y)))
    return canvas, names


def difference(a, b):
    """(largest channel difference, number of differing pixels)."""
    import numpy
    diff = numpy.asarray(ImageChops.difference(a, b))
    return int(diff.max()), int(diff.any(axis=2).sum())


def joined_difference(root, pieces, image, left, top):
    """Re-joins manifest pieces (Lua table) into image's rectangle and compares with image."""
    joined = Image.new("RGBA", image.size, (0, 0, 0, 0))
    for i in range(1, len(pieces) + 1):
        p = pieces[i]
        problems, art = hud_parts.read_tga(os.path.join(root, *p.file.split("\\")))
        if problems or art.size != (p.canvas[1], p.canvas[2]):
            raise SystemExit("%s: %s canvas %r" % (p.file, problems, art and art.size))
        outside = art.copy()
        outside.paste((0, 0, 0, 0), (0, 0, p.width, p.height))
        if outside.getchannel("A").getextrema()[1]:
            raise SystemExit("%s: visible pixels outside the drawing" % p.file)
        joined.paste(art.crop((0, 0, p.width, p.height)), (p.x - left, p.y - top))
    return difference(image, joined)


def check(root=APPEARANCE):
    """Pixel gates for the whole set under ``root``: the render with the set equals today's; a set with a
    ring image draws its pieces in place of the surround parts."""
    _whole_root[0] = root
    failures = 0
    for theme in THEMES:
        for preset in PRESETS:
            before, _names = render(session(theme, preset, whole=False), preset)
            lua = session(theme, preset, whole=True)
            after, names = render(lua, preset)
            used = "whole" in names and not (names & {"band_fill", "deck_fill", "deck_joint", "band_cap_left"})
            peak, count = difference(before, after)
            entry = lua.globals().DevilForever_WholeFrames[theme][preset]
            has_ring = entry.ring is not None
            image, bounds, _rows, ring = assemble(theme, preset, has_ring)
            jpeak, jcount = joined_difference(root, entry.pieces, image, 0, int(bounds["top"]))
            if has_ring:
                rpeak, rcount = joined_difference(root, entry.ring.pieces, ring[0], ring[1][0], ring[1][1])
                jpeak, jcount = max(jpeak, rpeak), jcount + rcount
            ring_parts = bool(names & {"surround_edge_top", "surround_corner_tl"})
            ring_drawn = "ring" in names
            ok = used and jcount == 0 and count == 0 and ring_drawn == has_ring and ring_parts != has_ring
            failures += not ok
            print("%s %s %s whole_drawn=%s ring_drawn=%s surround_parts_drawn=%s render max=%d differing=%d"
                  " | pieces max=%d differing=%d"
                  % ("PASS" if ok else "FAIL", theme, preset, used, ring_drawn, ring_parts, peak, count, jpeak, jcount))
    print("whole checks=%d failed=%d" % (len(THEMES) * len(PRESETS), failures))
    return 1 if failures else 0


def preview(out):
    if hud_parts.inside(out, hud_parts.ADDONS):
        raise SystemExit("--preview OUT must be outside Collection/AddOns")
    os.makedirs(out, exist_ok=True)
    for preset in PRESETS:
        images = [assemble(theme, preset)[0] for theme in THEMES]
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


# Repaint hand-off: export, ingest ---------------------------------------------------------------

TEST_ROOT = os.path.join(REPO, "work", "whole-r383", "test-root")
ALPHA_RULE = ("RGBA at exactly canvas size (frame rectangle, 1 pixel = 1 screen pixel). Paint the frame and the "
              "bar surround ring as one picture; alpha 255 where the frame is solid, 0 outside it. Keep the ring "
              "inner opening fully transparent ONLY for the ring: the frame behind the bars stays painted there. "
              "Do not paint ornaments (ornaments-<preset>.png shows where they go) nor the rivets/crest (kept_parts). "
              "Pixels inside ring.outer minus ring.inner become the ring image; every other pixel the frame image.")


def ring_inner(theme, preset, outer):
    border = harness.runtime().globals().DevilForever_Composition.parts.SurroundBorder(theme, preset)
    return [outer[0] + border, outer[1] + border, outer[2] - border, outer[3] - border]


def ornament_layer(lua, bounds):
    """(RGBA ornament layer on the frame canvas, ornament boxes) of today's plan, in draw order."""
    top = int(bounds["top"])
    canvas = Image.new("RGBA", (int(bounds["width"]), int(bounds["bottom"] - top)), (0, 0, 0, 0))
    plan = lua.globals().DevilForever_Composition.partsPlan
    rows = [plain(plan.ornaments[i]) for i in range(1, len(plan.ornaments) + 1)]
    rows = sorted(rows, key=lambda r: (bool(r["above"]), r["sublevel"]))
    boxes = []
    for r in rows:
        art = drawing(file_of(r["path"]), r["coords"], int(r["width"]), int(r["height"]))
        x, y = int(r["x"]), int(r["y"]) - top
        layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        layer.paste(art, (x, y))  # paste clips at the canvas edge
        canvas.alpha_composite(layer)
        boxes.append({"file": r["path"][len(PREFIX):].replace("\\", "/"), "x": x, "y": y + top,
                      "width": int(r["width"]), "height": int(r["height"]), "above_surround": bool(r["above"])})
    return canvas, boxes


def concept(theme, preset):
    """(concept RGBA = frame + ring, frame image, ring image, ring outer, bounds, rows, lua) of today."""
    image, bounds, rows, ring = assemble(theme, preset, True)
    ring_image, outer = ring
    top = int(bounds["top"])
    full = image.copy()
    full.alpha_composite(ring_image, (outer[0], outer[1] - top))
    return full, image, ring_image, outer, bounds, rows


def export(theme, out):
    if hud_parts.inside(out, hud_parts.ADDONS):
        raise SystemExit("--export OUT must be outside Collection/AddOns")
    folder = os.path.join(out, "input")
    os.makedirs(folder, exist_ok=True)
    spec = {"theme": theme, "alpha_rule": ALPHA_RULE, "presets": {}}
    for preset in PRESETS:
        full, _frame, _ring, outer, bounds, _rows = concept(theme, preset)
        lua = session(theme, preset, whole=False)
        ornaments, boxes = ornament_layer(lua, bounds)
        plan = lua.globals().DevilForever_Composition.partsPlan
        kept = [plain(plan.placements[i]) for i in range(1, len(plan.placements) + 1)]
        kept = [{k: r[k] for k in ("part", "x", "y", "width", "height")} for r in kept if r["part"] in KEPT_PARTS]
        full.save(os.path.join(folder, "concept-%s.png" % preset))
        ornaments.save(os.path.join(folder, "ornaments-%s.png" % preset))
        items = harness.GEOMETRY[preset]["items"]
        panels = {k: {"x": v["x"], "y": -v["y"], "width": v["width"], "height": v["height"]} for k, v in items.items()}
        top = int(bounds["top"])
        spec["presets"][preset] = {
            "screen": list(harness.GEOMETRY[preset]["screen"]),
            "frame_rect": {"x": 0, "y": top, "width": full.size[0], "height": full.size[1]},
            "canvas": {"width": full.size[0], "height": full.size[1], "origin_on_screen": [0, top]},
            "ring": {"outer": outer, "inner": ring_inner(theme, preset, outer)},
            "bars_visible": harness.GEOMETRY[preset]["visible"],
            "panels": panels, "kept_parts": kept, "ornaments": boxes,
            "return_file": "whole-%s.png" % preset,
            "coordinates": "screen pixels; canvas pixel = screen pixel minus origin_on_screen"}
        print("export %s %s concept=%dx%d ring=%s ornaments=%d" % (theme, preset, full.size[0], full.size[1], outer, len(boxes)))
    import json
    with open(os.path.join(folder, "spec.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(spec, fh, indent=1)
        fh.write("\n")
    print("export %s -> %s" % (theme, folder))


def load_manifest(root):
    path = os.path.join(root, "WholeFrames.lua")
    if not os.path.isfile(path):
        return {}
    from lupa import lua51
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    with open(path, "rb") as fh:
        fn = lua.globals().loadstring(fh.read(), b"@WholeFrames.lua")
    (fn[0] if isinstance(fn, tuple) else fn)()
    return plain(lua.globals().DevilForever_WholeFrames)


def piece_lines(pieces, indent):
    return ['%s{file = "%s", x = %d, y = %d, width = %d, height = %d, canvas = {%d, %d}},'
            % (indent, p["file"].replace("\\", "\\\\"), p["x"], p["y"], p["width"], p["height"], p["canvas"][0],
               p["canvas"][1]) for p in pieces]


def write_manifest(root, data):
    lines = ["-- Whole HUD frame images per theme and preset, generated by Collection/tools/hud_whole_art.py; do not edit.",
             "-- pieces = power-of-two pieces of the frame image (rivets, crest, ornaments and surround not included);",
             "-- top, bottom, width = plan bounds; count, signature = the replaced part placements; ring (optional) =",
             "-- a separate bar surround image for outer rectangle rect, drawn only on a single ring with that rect.",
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
            lines += piece_lines(e["pieces"], "      ")
            if e.get("ring"):
                lines.append("    }, ring = {rect = {%d, %d, %d, %d}, pieces = {" % tuple(e["ring"]["rect"]))
                lines += piece_lines(e["ring"]["pieces"], "      ")
                lines.append("    }}},")
            else:
                lines.append("    }},")
        lines.append("  },")
    lines.append("}")
    with open(os.path.join(root, "WholeFrames.lua"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")


def cut_write(root, theme, preset, name, image, left, top):
    pieces = []
    for number, (x, y, w, h) in enumerate(pieces_of(*image.size), 1):
        rel = piece_file(theme, preset, name, number)
        with open(os.path.join(root, *rel.split("\\")), "wb") as fh:
            fh.write(hud_parts.tga_bytes(image.crop((x, y, x + w, y + h))))
        pieces.append({"file": rel, "x": left + x, "y": top + y, "width": w, "height": h, "canvas": [w, h]})
    return pieces


def rejoin(root, pieces, size, left, top):
    joined = Image.new("RGBA", size, (0, 0, 0, 0))
    for p in pieces:
        problems, art = hud_parts.read_tga(os.path.join(root, *p["file"].split("\\")))
        if problems:
            raise SystemExit("%s: %s" % (p["file"], problems))
        joined.paste(art.crop((0, 0, p["width"], p["height"])), (p["x"] - left, p["y"] - top))
    return joined


def ingest(theme, src, root):
    """Ingest SRC/whole-<preset>.png for a theme into root; returns the number of failed gates."""
    import numpy
    os.makedirs(root, exist_ok=True)
    data = load_manifest(root)
    failures, ingested = 0, []
    for preset in PRESETS:
        today_full, today_frame, _ring, outer, bounds, rows = concept(theme, preset)
        inner = ring_inner(theme, preset, outer)
        top = int(bounds["top"])
        painted = Image.open(os.path.join(src, "whole-%s.png" % preset)).convert("RGBA")
        size_ok = painted.size == today_full.size
        if not size_ok:
            print("FAIL %s %s size %r, spec %r" % (theme, preset, painted.size, today_full.size))
            failures += 1
            continue
        band = Image.new("L", painted.size, 0)
        band.paste(255, (outer[0], outer[1] - top, outer[2], outer[3] - top))
        band.paste(0, (inner[0], inner[1] - top, inner[2], inner[3] - top))
        ring_full = Image.composite(painted, Image.new("RGBA", painted.size, (0, 0, 0, 0)), band)
        frame = Image.composite(today_frame, painted, band)
        ring_image = ring_full.crop((outer[0], outer[1] - top, outer[2], outer[3] - top))
        folder = os.path.join(root, "Themes", theme, "Whole", preset)
        os.makedirs(folder, exist_ok=True)
        count, value = signature(rows)
        frame_pieces = cut_write(root, theme, preset, "frame", frame, 0, top)
        ring_pieces = cut_write(root, theme, preset, "ring", ring_image, outer[0], outer[1])
        data.setdefault(theme, {})[preset] = {"top": top, "bottom": int(bounds["bottom"]), "width": int(bounds["width"]),
                                              "count": count, "signature": value, "pieces": frame_pieces,
                                              "ring": {"rect": outer, "pieces": ring_pieces}}
        opening = numpy.asarray(ring_image)[inner[1] - outer[1]:inner[3] - outer[1], inner[0] - outer[0]:inner[2] - outer[0], 3]
        _fp, fcount = difference(frame, rejoin(root, frame_pieces, frame.size, 0, top))
        _rp, rcount = difference(ring_image, rejoin(root, ring_pieces, ring_image.size, outer[0], outer[1]))
        was = numpy.asarray(today_full)[:, :, 3] > 0
        now = numpy.asarray(painted)[:, :, 3] > 0
        coverage = float((was & now).sum()) / max(1, int(was.sum()))
        extra = float((now & ~was).sum()) / max(1, int(was.sum()))
        preset_gates = {"size": size_ok, "opening_transparent": int(opening.max()) == 0,
                        "frame_rejoin": fcount == 0, "ring_rejoin": rcount == 0, "coverage>=0.99": coverage >= 0.99}
        print("%s %s %s gates %s coverage=%.4f outside_concept=%.4f"
              % ("PASS" if all(preset_gates.values()) else "FAIL", theme, preset,
                 " ".join("%s=%s" % kv for kv in preset_gates.items()), coverage, extra))
        failures += not all(preset_gates.values())
        if all(preset_gates.values()):
            ingested.append(preset)
        else:  # a preset that fails its gates gets no entry: the game keeps today's parts for it
            data[theme].pop(preset, None)
    write_manifest(root, data)
    _whole_root[0] = root
    for preset in ingested:
        today, _n = render(session(theme, preset, whole=False), preset)
        lua = session(theme, preset, whole=True)
        after, names = render(lua, preset)
        ring_now = "ring" in names
        parts_now = bool(names & {"surround_edge_top", "surround_corner_tl"})
        whole_now = "whole" in names
        _peak, changed = difference(today, after)
        g = lua.globals()
        g.DominosFrame1.x1, g.DominosFrame1.x2 = g.DominosFrame1.x1 - 40, g.DominosFrame1.x2 - 40
        lua.execute("DominosFrame1:Layout()")
        _moved, moved_names = render(lua, preset)
        moved_ring = "ring" in moved_names
        moved_parts = bool(moved_names & {"surround_edge_top", "surround_corner_tl"})
        ok = whole_now and ring_now and not parts_now and not moved_ring and moved_parts
        failures += not ok
        print("%s %s %s render whole=%s ring=%s surround_parts=%s differs_from_today=%d | bar moved: ring=%s "
              "surround_parts=%s" % ("PASS" if ok else "FAIL", theme, preset, whole_now, ring_now, parts_now, changed,
                                     moved_ring, moved_parts))
    print("ingest %s root=%s failed=%d" % (theme, root, failures))
    return failures


def selftest_ingest(theme):
    """Export, tint the concept (a non-identical repaint), ingest into a temporary folder, run the gates."""
    import tempfile
    work = tempfile.mkdtemp(prefix="whole-selftest-")
    export(theme, work)
    src = os.path.join(work, "src")
    os.makedirs(src)
    for preset in PRESETS:
        image = Image.open(os.path.join(work, "input", "concept-%s.png" % preset)).convert("RGBA")
        r, g, b, a = image.split()
        tinted = Image.merge("RGBA", (r.point(lambda v: v * 3 // 4), g, b.point(lambda v: min(255, v + 30)), a))
        tinted.save(os.path.join(src, "whole-%s.png" % preset))
    failures = ingest(theme, src, os.path.join(work, "root"))
    print("selftest-ingest %s folder=%s failed=%d" % (theme, work, failures))
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--build", action="store_true", help="write the whole images and WholeFrames.lua")
    group.add_argument("--check", action="store_true", help="pixel gates")
    group.add_argument("--preview", metavar="OUT", help="write stacked preview PNGs")
    group.add_argument("--export", nargs=2, metavar=("THEME", "OUT"), help="write repaint inputs under OUT/input")
    group.add_argument("--ingest", nargs=2, metavar=("THEME", "SRC"), help="ingest SRC/whole-<preset>.png")
    group.add_argument("--selftest-ingest", metavar="THEME", help="export, tint, ingest into a temporary folder")
    parser.add_argument("--ship", action="store_true", help="with --ingest: write into Collection/AddOns")
    parser.add_argument("--with-surround", metavar="OUT",
                        help="with --build: also build today's surround as a ring image, written under OUT (test only)")
    parser.add_argument("--root", help="with --check: folder of WholeFrames.lua and the pieces")
    args = parser.parse_args()
    if args.with_surround and not args.build:
        parser.error("--with-surround goes with --build only")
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
        if args.with_surround:
            if hud_parts.inside(args.with_surround, hud_parts.ADDONS):
                raise SystemExit("--with-surround writes test images only; OUT must be outside Collection/AddOns")
            build(args.with_surround, True)
        else:
            build()
        return 0
    if args.check:
        return check(args.root or APPEARANCE)
    preview(args.preview)
    return 0


if __name__ == "__main__":
    sys.exit(main())
