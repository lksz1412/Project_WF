"""Paint native-pixel HUD parts and render their actual Lua placements."""

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import sys

from PIL import Image, ImageChops, ImageDraw

ROOT = Path(__file__).resolve().parents[4]
REFERENCE = Path(__file__).resolve().parents[1]
APPEARANCE = ROOT / "Collection/AddOns/DevilForever_Appearance"
ARTWORK = REFERENCE / "artwork"
TINT = (12, 15, 18, 92)
AA = 6
PALETTES = {
    "devil": {"metal": (95, 92, 85), "light": (161, 157, 145), "dark": (23, 25, 27),
              "accent": (130, 111, 82), "tint": TINT, "motif": "devil", "grain": "metal"},
    "horde": {"metal": (91, 68, 54), "light": (171, 123, 85), "dark": (28, 23, 22),
              "accent": (125, 42, 35), "tint": (25, 12, 11, 92), "motif": "cleaver", "grain": "leather"},
    "alliance": {"metal": (122, 109, 72), "light": (211, 195, 139), "dark": (22, 30, 44),
                 "accent": (39, 70, 117), "tint": (10, 19, 35, 92), "motif": "royal", "grain": "metal"},
    "human": {"metal": (119, 125, 128), "light": (207, 207, 193), "dark": (33, 38, 43),
              "accent": (49, 81, 121), "tint": (16, 24, 34, 92), "motif": "tower", "grain": "stone"},
    "dwarf": {"metal": (127, 87, 50), "light": (203, 153, 86), "dark": (37, 38, 39),
              "accent": (80, 89, 95), "tint": (26, 20, 15, 92), "motif": "rune", "grain": "stone"},
    "gnome": {"metal": (140, 108, 58), "light": (222, 187, 110), "dark": (35, 28, 36),
              "accent": (113, 72, 151), "tint": (26, 17, 34, 92), "motif": "gear", "grain": "metal"},
    "nightelf": {"metal": (91, 78, 106), "light": (157, 152, 179), "dark": (27, 26, 38),
                 "accent": (85, 121, 103), "tint": (21, 15, 31, 92), "motif": "leaf", "grain": "wood"},
    "orc": {"metal": (96, 83, 70), "light": (177, 151, 116), "dark": (27, 24, 22),
            "accent": (142, 53, 39), "tint": (26, 15, 11, 92), "motif": "spike", "grain": "hammered"},
    "tauren": {"metal": (122, 80, 45), "light": (198, 152, 94), "dark": (38, 27, 20),
               "accent": (204, 193, 153), "tint": (27, 19, 12, 92), "motif": "horn", "grain": "wood"},
    "troll": {"metal": (110, 86, 52), "light": (186, 153, 91), "dark": (26, 34, 31),
              "accent": (46, 120, 119), "tint": (10, 28, 28, 92), "motif": "rope", "grain": "wood"},
    "undead": {"metal": (91, 83, 100), "light": (165, 150, 177), "dark": (28, 25, 34),
               "accent": (105, 125, 76), "tint": (23, 17, 30, 92), "motif": "arch", "grain": "corroded"},
    "skyborne": {"metal": (133, 150, 168), "light": (222, 234, 239), "dark": (29, 42, 59),
                 "accent": (96, 158, 199), "tint": (12, 26, 40, 92), "motif": "wind", "grain": "metal"},
    "skyborne-horde": {"metal": (128, 95, 62), "light": (204, 169, 112), "dark": (31, 34, 32),
                       "accent": (91, 139, 134), "tint": (24, 24, 17, 92), "motif": "sail", "grain": "wood"},
}
CAP_SHAPES = {
    "cleaver": [[(0, 1), (.17, .82), (.31, .73), (.38, .37), (.59, .63), (.75, .23), (1, .49), (1, 1)],
                [(.16, .96), (.38, .75), (.42, .55), (.55, .70), (.74, .42), (.80, .56), (.53, .91)]],
    "royal": [[(0, 1), (.15, .83), (.43, .74), (.52, .39), (.68, .64), (.85, .34), (1, .53), (1, 1)],
              [(.16, .96), (.37, .86), (.58, .87), (.77, .65), (1, .62), (1, .81), (.70, 1)]],
    "tower": [[(0, 1), (0, .71), (.17, .71), (.17, .53), (.36, .53), (.36, .68), (.56, .68),
               (.56, .40), (.77, .40), (.77, .64), (1, .64), (1, 1)],
              [(.06, .93), (.06, .80), (.31, .80), (.31, .72), (.83, .72), (.83, 1)]],
    "rune": [[(0, 1), (.18, .74), (.40, .75), (.57, .42), (.85, .48), (1, .67), (1, 1)],
             [(.20, .95), (.45, .72), (.62, .57), (.82, .63), (.93, .79), (.64, .77), (.46, 1)]],
    "gear": [[(0, 1), (.13, .87), (.35, .88), (.61, .66), (1, .73), (1, 1)],
             [(.15, .96), (.53, .77), (.81, .81), (.96, .94), (.67, 1)]],
    "leaf": [[(0, 1), (.15, .80), (.39, .82), (.69, .37), (.76, .64), (1, .49), (.93, .83), (1, 1)],
             [(.17, .95), (.27, .70), (.60, .48), (.51, .78), (.88, .56), (.67, .91)]],
    "spike": [[(0, 1), (.11, .78), (.32, .83), (.37, .32), (.58, .72), (.78, .20), (.83, .66), (1, .45), (1, 1)],
              [(.10, .98), (.29, .90), (.59, .58), (.67, .72), (.43, 1)]],
    "horn": [[(0, 1), (.15, .77), (.38, .82), (.64, .61), (.85, .67), (1, .86), (1, 1)],
             [(.30, .86), (.48, .59), (.69, .35), (1, .23), (.80, .46), (.63, .72), (.69, .88)]],
    "rope": [[(0, 1), (.15, .78), (.31, .83), (.51, .50), (.66, .62), (.85, .42), (1, .62), (1, 1)],
             [(.12, .95), (.34, .76), (.53, .82), (.77, .60), (.92, .72), (.68, .93)]],
    "arch": [[(0, 1), (.17, .81), (.31, .82), (.43, .56), (.63, .32), (.78, .53), (1, .70), (1, 1)],
             [(.20, .97), (.38, .79), (.62, .49), (.81, .73), (1, .84), (.77, .87), (.61, .70), (.43, .94)]],
    "wind": [[(0, 1), (.25, .81), (.57, .73), (.95, .30), (.87, .67), (1, .58), (1, .89), (.62, .93)],
             [(.10, .96), (.47, .81), (.73, .53), (1, .43), (.75, .76), (.46, .94)]],
    "sail": [[(0, 1), (.17, .79), (.55, .72), (.72, .42), (1, .25), (.89, .70), (1, .84), (1, 1)],
             [(.12, .94), (.39, .81), (.66, .77), (.87, .44), (.80, .79), (.58, .94)]],
}


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sys.path.insert(0, str(ROOT / "Collection/tools"))
import hud_parts

preview = load_module("fixed_hud_preview", REFERENCE / "tools/preview.py")


def mix(first, second, amount):
    return tuple(round(a + (b - a) * amount) for a, b in zip(first, second))


def box(image, bounds, colour):
    left, top, right, bottom = (round(value) for value in bounds)
    if right > left and bottom > top:
        ImageDraw.Draw(image).rectangle((left, top, right - 1, bottom - 1), fill=colour)


def metal_strip(length, thickness, palette):
    """An edge-to-edge brushed metal bevel with a periodic surface grain."""
    image = Image.new("RGBA", (length, thickness))
    pixels = image.load()
    for y in range(thickness):
        t = y / max(1, thickness - 1)
        if t < 0.20:
            colour = mix(palette["dark"], palette["light"], t / 0.20)
        elif t < 0.48:
            colour = mix(palette["light"], palette["metal"], (t - 0.20) / 0.28)
        else:
            colour = mix(palette["metal"], palette["dark"], (t - 0.48) / 0.52)
        for x in range(length):
            phase = 2 * math.pi * x / max(1, length - 1)
            grain = 1.7 * math.sin(phase * 8 + y * 1.7) + 0.8 * math.sin(phase * 31)
            frequencies = {"wood": (3, 4.0), "stone": (5, 2.5), "leather": (11, 2.0),
                           "hammered": (21, 3.5), "corroded": (13, 3.0)}
            if palette["grain"] in frequencies:
                frequency, strength = frequencies[palette["grain"]]
                grain += strength * math.sin(phase * frequency + y * 0.72)
            pixels[x, y] = tuple(max(0, min(255, round(c + grain))) for c in colour) + (255,)
    return image


def rivet(side, palette):
    image = Image.new("RGBA", (side * AA, side * AA))
    pixels = image.load()
    centre, radius = side * AA / 2, side * AA / 2 - AA * 0.28
    for y in range(image.height):
        for x in range(image.width):
            dx, dy = (x + 0.5 - centre) / radius, (y + 0.5 - centre) / radius
            distance = math.hypot(dx, dy)
            if distance > 1:
                continue
            bevel = max(0, 1 - distance)
            shade = max(0, min(1, 0.40 + (1 - distance * distance) * 0.32 - dx * 0.18 - dy * 0.24))
            colour = mix(palette["dark"], palette["light"], shade)
            if bevel < 0.12:
                colour = mix(palette["dark"], palette["metal"], 0.45)
            pixels[x, y] = colour + (255,)
    draw = ImageDraw.Draw(image)
    a, b = side * AA * 0.28, side * AA * 0.72
    draw.line((a, a, b, b), fill=palette["dark"] + (255,), width=max(AA // 2, side // 3))
    draw.line((a, a + AA / 2, b, b + AA / 2), fill=palette["light"] + (255,), width=max(1, AA // 3))
    result = image.resize((side, side), Image.Resampling.LANCZOS)
    alpha = Image.new("L", (side, side))
    mask = alpha.load()
    final_radius = radius / AA
    for y in range(side):
        for x in range(side):
            covered = sum((x + (sx + 0.5) / AA - side / 2) ** 2 +
                          (y + (sy + 0.5) / AA - side / 2) ** 2 <= final_radius ** 2
                          for sy in range(AA) for sx in range(AA))
            mask[x, y] = round(255 * covered / (AA * AA))
    result.putalpha(alpha)
    return result


def band_cap(width, height, border, palette):
    if palette["motif"] != "devil":
        return ornamented_cap(width, height, border, palette)
    image = Image.new("RGBA", (width * AA, height * AA))
    draw = ImageDraw.Draw(image)
    shoulder = min(height - border * 2, width * 1.16)
    points = [(0, height), (0, height - border * 1.2), (width * 0.24, height - border * 2),
              (width * 0.68, height - shoulder * 0.74), (width, height - shoulder),
              (width, height - shoulder + border), (width * 0.83, height - border * 2.1),
              (width * 0.25, height - border * 0.9), (width, height - border * 0.9), (width, height)]
    draw.polygon([(round(x * AA), round(y * AA)) for x, y in points], fill=palette["metal"] + (255,))
    curves = [
        [(0, height - border), (width * 0.24, height - border * 1.7),
         (width * 0.66, height - shoulder * 0.68), (width, height - shoulder + border * 0.32)],
        [(width * 0.17, height - border * 0.55), (width * 0.54, height - border * 1.6),
         (width * 0.89, height - shoulder * 0.62), (width, height - shoulder + border * 1.15)],
    ]
    for index, curve in enumerate(curves):
        draw.line([(round(x * AA), round(y * AA)) for x, y in curve],
                  fill=(palette["light"] if index == 0 else palette["dark"]) + (255,),
                  width=max(AA, round(border * AA * 0.14)), joint="curve")
    result = image.resize((width, height), Image.Resampling.LANCZOS)
    result.alpha_composite(metal_strip(width, border, palette), (0, height - border))
    return result


def rounded_path(points):
    """Closed Catmull-Rom outline for curved leaves, horns and wind vanes."""
    path = []
    for index, point in enumerate(points):
        before, after, end = points[index - 1], points[(index + 1) % len(points)], points[(index + 2) % len(points)]
        for step in range(10):
            t = step / 10
            path.append(tuple(0.5 * ((2 * point[axis]) + (-before[axis] + after[axis]) * t +
                                    (2 * before[axis] - 5 * point[axis] + 4 * after[axis] - end[axis]) * t * t +
                                    (-before[axis] + 3 * point[axis] - 3 * after[axis] + end[axis]) * t * t * t)
                              for axis in (0, 1)))
    return path


def ornamented_cap(width, height, border, palette):
    image = Image.new("RGBA", (width * AA, height * AA))
    draw = ImageDraw.Draw(image)
    extent = min(height - border, width * 1.22)
    motif = palette["motif"]
    for index, shape in enumerate(CAP_SHAPES[motif]):
        points = rounded_path(shape) if motif in ("horn", "leaf", "wind", "sail") else shape
        points = [(round(x * width * AA), round((height - extent + y * extent) * AA)) for x, y in points]
        colour = palette["metal"] if index == 0 else palette["accent"]
        mask = Image.new("L", image.size)
        ImageDraw.Draw(mask).polygon(points, fill=255)
        material = Image.new("RGBA", image.size)
        surface = ImageDraw.Draw(material)
        for y in range(max(0, min(p[1] for p in points)), min(image.height, max(p[1] for p in points) + 1)):
            t = (y / AA - height + extent) / extent
            shade = .33 + .29 * math.sin(math.pi * t) + .08 * math.sin(t * 17)
            base = mix(palette["dark"], colour, shade + .35)
            surface.line((0, y, image.width, y), fill=base + (255,))
        spacing = 3 if palette["grain"] == "wood" else 5
        for x in range(0, image.width, spacing * AA):
            offset = math.sin(x * .17) * AA
            surface.line((x, 0, x + offset, image.height), fill=colour + (100,), width=max(1, AA // 3))
        material.putalpha(mask)
        image.alpha_composite(material)
        draw = ImageDraw.Draw(image)
        shadow = [(x + AA, y + AA) for x, y in points]
        draw.line(shadow + [shadow[0]], fill=palette["dark"] + (255,),
                  width=max(AA, round(border * AA * .22)), joint="curve")
        draw.line(points + [points[0]], fill=palette["light"] + (255,),
                  width=max(AA // 2, round(border * AA * 0.12)), joint="curve")
    if motif == "gear":
        cx, cy, radius = width * 0.68 * AA, (height - width * 0.46) * AA, width * 0.31 * AA
        points = []
        for index in range(48):
            angle = 2 * math.pi * index / 48
            r = radius * (1 if index % 4 in (0, 3) else 0.82)
            points.append((cx + math.cos(angle) * r, cy + math.sin(angle) * r))
        draw.polygon(points, fill=palette["light"] + (255,))
        draw.ellipse((cx - radius * .6, cy - radius * .6, cx + radius * .6, cy + radius * .6),
                     fill=palette["dark"] + (255,), outline=palette["accent"] + (255,), width=AA)
    if motif in ("rope", "horn"):
        for index in range(4):
            x = (width * .16 + index * width * .12) * AA
            y = (height - border * 2.2) * AA
            draw.line((x, y + border * AA, x + border * AA * .7, y - border * AA),
                      fill=palette["light"] + (255,), width=max(AA, border * AA // 4))
    if motif in ("leaf", "arch", "rune", "royal", "tower"):
        inset = width * .16
        line = [(inset, height - border * .8), (width * .45, height - extent * .23),
                (width * .66, height - extent * .48), (width * .86, height - extent * .18)]
        draw.line([(round(x * AA), round(y * AA)) for x, y in line], fill=palette["dark"] + (255,),
                  width=max(AA, round(border * AA * .18)), joint="curve")
    result = image.resize((width, height), Image.Resampling.LANCZOS)
    result.alpha_composite(metal_strip(width, border, palette), (0, height - border))
    return result


def crest_part(size, theme):
    source_theme = "skyborne" if theme == "skyborne-horde" else theme
    path = APPEARANCE / "Themes/Crests" / (source_theme + ".tga")
    with Image.open(path) as raw:
        source = raw.convert("RGBA")
        crop = source.getchannel("A").getbbox()
        if crop is None:
            raise ValueError("empty crest source " + str(path))
        source = source.crop(crop)
    scale = min(size["width"] / source.width, size["height"] / source.height)
    width, height = round(source.width * scale), round(source.height * scale)
    source = source.resize((width, height), Image.Resampling.LANCZOS)
    source.putalpha(source.getchannel("A").point(lambda alpha: round(alpha * 55 / 255)))
    visible_width, visible_height = round(width * .70), round(height * .70)
    source = source.crop((0, 0, visible_width, visible_height))
    image = Image.new("RGBA", (size["canvasWidth"], size["canvasHeight"]))
    image.alpha_composite(source, (size["width"] - source.width, size["height"] - source.height))
    receipt = {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
               "source_alpha_bbox": list(crop), "cropped_size": [crop[2] - crop[0], crop[3] - crop[1]],
               "resized_size": [width, height], "packed_size": list(source.size),
               "visible_fraction": [.70, .70], "visible_crop": [0, 0, visible_width, visible_height],
               "uniform_scale": scale, "max_alpha": 55}
    return image, receipt


def deck_base(width, height, border, status, palette):
    image = Image.new("RGBA", (width, height), palette["tint"])
    image.alpha_composite(metal_strip(width, border, palette), (0, 0))
    image.alpha_composite(metal_strip(width, border, palette).transpose(Image.Transpose.FLIP_TOP_BOTTOM),
                          (0, height - status - border))
    box(image, (0, height - status, width, height), palette["dark"] + (162,))
    box(image, (0, height - 1, width, height), palette["metal"] + (255,))
    return image


def make_part(name, size, geometry, palette):
    width, height = size["width"], size["height"]
    border = geometry["border"]
    status = geometry["status"][3] - geometry["status"][1]
    image = Image.new("RGBA", (width, height))
    if name == "rivet":
        image = rivet(width, palette)
    elif name.startswith("band_cap"):
        image = band_cap(width, height, border, palette)
        if name.endswith("right"):
            image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    elif name == "band_fill":
        ribbon = geometry["ribbon"][3] - geometry["ribbon"][1]
        box(image, (0, height - ribbon, width, height), palette["dark"] + (88,))
        image.alpha_composite(metal_strip(width, border, palette), (0, height - border))
    elif name.startswith("deck_cap") or name == "deck_fill":
        image = deck_base(width, height, border, status, palette)
        if name.startswith("deck_cap"):
            edge = metal_strip(height - status, border, palette).transpose(Image.Transpose.TRANSPOSE)
            if name.endswith("right"):
                edge = edge.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            image.alpha_composite(edge, (0 if name.endswith("left") else width - border, 0))
    elif name == "deck_joint":
        shared = 2 * border + 2
        inset = (width - shared) // 2
        edge = metal_strip(height, border, palette).transpose(Image.Transpose.TRANSPOSE)
        image.alpha_composite(edge, (inset, 0))
        box(image, (inset + border, 0, inset + border + 2, height), palette["dark"] + (255,))
        image.alpha_composite(edge.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (inset + border + 2, 0))
    elif name.startswith("surround_edge"):
        length = width if size["tile"] == "x" else height
        image = metal_strip(length, border, palette)
        if name.endswith("bottom"):
            image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        elif name.endswith("left"):
            image = image.transpose(Image.Transpose.TRANSPOSE)
        elif name.endswith("right"):
            image = image.transpose(Image.Transpose.TRANSPOSE).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    elif name.startswith("surround_corner"):
        image = Image.new("RGBA", (width, height), palette["dark"] + (255,))
        pixels = image.load()
        for y in range(height):
            for x in range(width):
                t = min(x, y) / max(1, border - 1)
                light = 0.30 + 0.60 * math.sin(t * math.pi)
                pixels[x, y] = mix(palette["dark"], palette["light"], light) + (255,)
        if name.endswith(("tr", "br")):
            image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        if name.endswith(("bl", "br")):
            image = image.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    else:
        raise ValueError("unknown paint part " + name)
    canvas = Image.new("RGBA", (size["canvasWidth"], size["canvasHeight"]))
    canvas.paste(image, (0, 0))
    return canvas


def write_parts(theme, baseline, output):
    parts = hud_parts.load_parts()
    specification = hud_parts.spec(parts)
    palette = PALETTES[theme]
    receipts = []
    for preset in hud_parts.PRESETS:
        folder = output / "Themes" / theme / "Parts" / preset
        folder.mkdir(parents=True, exist_ok=True)
        names = parts["required"] + (["deck_crest"] if theme != "devil" else [])
        for name in names:
            size = specification[preset][name]
            origin = None
            if name == "deck_crest":
                image, origin = crest_part(size, theme)
            else:
                image = make_part(name, size, baseline["presets"][preset], palette)
            path = folder / (name + ".tga")
            data = hud_parts.tga_bytes(image)
            path.write_bytes(data)
            receipt = {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(data).hexdigest(),
                       "preset": preset, "part": name, "size": size}
            if origin:
                receipt["source"] = origin
            receipts.append(receipt)
    return receipts


def lua_placements(theme, preset):
    harness = preview.composition_harness()
    lua = harness.session()
    harness.ship(lua, theme, preset, harness.part_names(lua, optional=False))
    harness.apply(lua, theme, preset)
    return harness.visible_parts(lua)


def compose_overlay(theme, preset, include_crest=True):
    parts = lua_placements(theme, preset)
    baseline = json.loads((REFERENCE / "geometry.json").read_text(encoding="utf-8"))
    image = Image.new("RGBA", tuple(baseline["presets"][preset]["screen"]))
    ranks = {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2}
    for placement in sorted(parts, key=lambda item: (item["frame"] == "DevilForever_CompositionSurround",
                                                    ranks[item["layer"]], item["sublevel"])):
        path = APPEARANCE / "Themes" / theme / "Parts" / preset / (placement["part"] + ".tga")
        with Image.open(path) as art:
            piece = art.convert("RGBA").crop((0, 0, round(placement["width"]), round(placement["height"])))
        image.alpha_composite(piece, (round(placement["x"]), round(placement["y"])))
    if include_crest and theme != "devil":
        size = hud_parts.load_parts()["size"](preset, "deck_crest")
        panel = baseline["presets"][preset]["panels"]["chat3"]["inner"]
        path = APPEARANCE / "Themes" / theme / "Parts" / preset / "deck_crest.tga"
        with Image.open(path) as art:
            piece = art.convert("RGBA").crop((0, 0, size["width"], size["height"]))
        image.alpha_composite(piece, (round(panel[2] - size["width"]), round(panel[3] - size["height"])))
    return image, parts


def backdrop(size, bright):
    width, height = size
    top, bottom = ((132, 163, 177), (92, 121, 95)) if bright else ((19, 32, 43), (32, 48, 41))
    image = Image.new("RGBA", size)
    draw = ImageDraw.Draw(image)
    for y in range(height):
        draw.line((0, y, width, y), fill=mix(top, bottom, y / max(1, height - 1)) + (255,))
    for index in range(3):
        mid = round(height * (0.56 + index * 0.13))
        colour = ((111, 132, 124), (79, 111, 101), (62, 91, 78))[index] if bright else ((25, 43, 51), (27, 48, 47), (25, 46, 37))[index]
        ridge = [(0, height)]
        for x in range(0, width + 1, max(1, width // 60)):
            y = mid + math.sin(x / width * 9 + index) * height * 0.06
            ridge.append((x, round(y)))
        ridge += [(width, height)]
        draw.polygon(ridge, fill=colour + (255,))
    colour = (168, 167, 127, 255) if bright else (54, 72, 57, 255)
    draw.polygon([(width * 0.48, height), (width * 0.56, height * 0.75),
                  (width * 0.63, height * 0.70), (width * 0.62, height), (width * 0.48, height)], fill=colour)
    for index in range(12):
        x = round(width * (index + 0.3) / 12)
        y = round(height * (0.93 + 0.05 * math.sin(index * 1.9)))
        draw.ellipse((x, y, x + width * 0.036, y + height * 0.018), fill=colour)
    return image


def demo_text(image, values, theme, preset, bright):
    size = {"fhd": 15, "qhd": 20, "uhd": 30}[preset]
    font = preview.font(size)
    draw = ImageDraw.Draw(image)
    samples = (("[공개] 오늘도 좋은 모험 되세요.", "길 위의 돌과 풀빛이 창 뒤로 보입니다."),
               ("[파티] 준비되면 출발하겠습니다.", "[길드] 필요한 재료를 우편으로 보냈어요."),
               ("[파티 찾기] 함께할 모험가를 찾습니다.", "세 채팅창의 필터 농도는 동일합니다."))
    for key, rows in zip(("chat1", "chat2", "chat3"), samples):
        x1, y1, _x2, _y2 = values["panels"][key]["inner"]
        for index, text in enumerate(rows):
            draw.text((x1 + size * 0.6, y1 + size * (1 + index * 1.65)), text,
                      font=font, fill=(239, 241, 235, 255), stroke_width=max(1, round(size / 15)),
                      stroke_fill=(6, 9, 12, 255))
    preview.label(image, (size * 1.2, size), "%s · %s · %s 바탕 · 부품 합성" %
                  (theme, preset.upper(), "밝은" if bright else "어두운"), size + 5)
    preview.label(image, (size * 1.2, size * 3), "필터 alpha 92/255 · 현재 Onyx 간격 3 px · 문장은 우측 하단 목표 배치 모형", size)


def render(theme, baseline, output):
    output.mkdir(parents=True, exist_ok=True)
    reports = {}
    for preset in hud_parts.PRESETS:
        values = baseline["presets"][preset]
        overlay, placements = compose_overlay(theme, preset)
        overlay.save(output / (theme + "_" + preset + "_overlay.png"))
        for bright in (False, True):
            background = backdrop(overlay.size, bright)
            background.alpha_composite(overlay)
            preview.draw_onyx(background, values, baseline)
            demo_text(background, values, theme, preset, bright)
            suffix = "light" if bright else "dark"
            background.convert("RGB").save(output / (theme + "_" + preset + "_" + suffix + ".png"))
            top = round(values["surface_bounds"]["top"])
            background.crop((0, top, overlay.width, overlay.height)).convert("RGB").save(
                output / (theme + "_" + preset + "_" + suffix + "_bottom.png"))
        reports[preset] = {"screen": list(overlay.size), "placements": len(placements)}
    return reports


def validate(theme, baseline):
    parts = hud_parts.load_parts()
    files, problems = hud_parts.check(str(APPEARANCE), parts, compare_shipped=False)
    if problems:
        raise ValueError("; ".join(problems))
    checks = {}
    for preset in hud_parts.PRESETS:
        values = baseline["presets"][preset]
        overlay, placements = compose_overlay(theme, preset, include_crest=False)
        pixels = overlay.load()
        border = values["border"]
        for key in ("chat1", "chat2", "chat3"):
            left, top, right, bottom = values["panels"][key]["inner"]
            samples = {pixels[x, y] for y in range(round(top), round(bottom))
                       for x in range(round(left), round(right))}
            if samples != {PALETTES[theme]["tint"]}:
                raise AssertionError((preset, key, "interior tint mismatch", samples))
        y = round(sum(values["panels"]["chat1"]["inner"][1::2]) / 2)
        for centre in values["joints"]:
            left, right = centre - border - 1, centre + border + 1
            visible = [x for x in range(round(centre - border * 2), round(centre + border * 2))
                       if pixels[x, y][3] == 255]
            assert visible == list(range(round(left), round(right))), (preset, centre, visible)
        x = round(values["panels"]["chat1"]["inner"][2] / 2)
        y0 = round(values["panels"]["chat1"]["outer"][1])
        assert [pixels[x, y0 + dy][3] for dy in range(border)] == [255] * border
        assert pixels[x, y0 + border][3] == PALETTES[theme]["tint"][3]
        for p in placements:
            size = parts["size"](preset, p["part"])
            assert p["coords"][1] * size["canvasWidth"] == p["width"]
            assert p["coords"][3] * size["canvasHeight"] == p["height"]
        rivet_path = APPEARANCE / "Themes" / theme / "Parts" / preset / "rivet.tga"
        with Image.open(rivet_path) as art:
            alpha = art.getchannel("A")
            assert ImageChops.difference(alpha, alpha.transpose(Image.Transpose.TRANSPOSE)).getbbox() is None
        joint_path = APPEARANCE / "Themes" / theme / "Parts" / preset / "deck_joint.tga"
        with Image.open(joint_path) as art:
            alpha = art.getchannel("A")
            size = parts["size"](preset, "deck_joint")
            inset = (size["width"] - 2 * border - 2) // 2
            assert alpha.getbbox() == (inset, 0, inset + 2 * border + 2, size["height"])
            assert alpha.crop(alpha.getbbox()).getextrema() == (255, 255)
        crest_report = None
        if theme != "devil":
            path = APPEARANCE / "Themes" / theme / "Parts" / preset / "deck_crest.tga"
            with Image.open(path) as art:
                alpha = art.getchannel("A")
                bounds = alpha.getbbox()
                expected = parts["size"](preset, "deck_crest")
                wanted, origin = crest_part(expected, theme)
                assert art.convert("RGBA").tobytes() == wanted.tobytes(), (preset, "crest source crop")
                assert alpha.getextrema()[1] <= 55
            full, _placements = compose_overlay(theme, preset)
            area = values["panels"]["chat3"]["inner"]
            extrema = full.crop(tuple(round(value) for value in area)).getchannel("A").getextrema()
            assert extrema[0] == 92 and extrema[1] <= 128, (preset, "crest transparency", extrema)
            crest_report = {"part_alpha_bbox": list(bounds), "max_alpha": 55,
                            "visible_crop": origin["visible_crop"], "visible_fraction": [.70, .70],
                            "chat3_combined_alpha": list(extrema), "anchor": "chat3 inner bottom-right"}
        checks[preset] = {"interior_tint": list(PALETTES[theme]["tint"]), "panels": 3,
                          "shared_width": border * 2 + 2, "border": border,
                          "shared_centres": values["joints"], "joint_outside_transparent": True,
                          "native_size": list(overlay.size), "all_placements_one_texel_per_pixel": True,
                          "rivet_alpha_axes_equal": True, "crest": crest_report}
    print("PASS parts=%d format_errors=0 chat_interiors=9 shared_borders=12 no_stretch=3 round_rivets=3" % files)
    return checks


def horde_comparison(baseline, output):
    _previous, findings = preview.horde_seam_evidence(baseline)
    image = Image.new("RGBA", (1440, 1050), (19, 22, 27, 255))
    preview.label(image, (20, 10), "Horde · R250 / R251 · 기존 파일과 새 실제 부품 · 점선은 확정 중심", 24)
    for index, finding in enumerate(findings):
        preset, centre = finding["preset"], finding["target_centre"]
        y = finding["y"]
        border = finding["single_border"]
        old = preview.old_surface_image(preset, baseline, "horde")
        new, _placements = compose_overlay("horde", preset)
        bounds = (centre - border * 8, y - border * 6, centre + border * 8, y + border * 6)
        row_y = 70 + index * 310
        preview.label(image, (20, row_y), preset.upper(), 24)
        preview.label(image, (20, row_y + 40), "중심 %.0f → %d px" % (finding["old_centre"], centre), 20)
        preview.label(image, (20, row_y + 75), "기존 중앙행 %d px" % (finding["old_stroke"][1] - finding["old_stroke"][0]), 18)
        preview.label(image, (20, row_y + 110), "새 변 %d / 공유 %d px" % (border, border * 2 + 2), 18)
        for column, (surface, caption) in enumerate(((old, "기존 통그림"), (new, "새 부품 · 원배율 실물"))):
            crop = surface.crop(bounds)
            tile = Image.new("RGBA", crop.size, (40, 46, 49, 255))
            tile.alpha_composite(crop)
            draw = ImageDraw.Draw(tile)
            for start in range(0, tile.height, 6):
                draw.line((tile.width // 2, start, tile.width // 2, start + 2), fill=(132, 219, 183, 255))
            image.alpha_composite(tile.resize((tile.width * 2, tile.height * 2), Image.Resampling.NEAREST),
                                  (310 + column * 560, row_y + 30))
            preview.label(image, (310 + column * 560, row_y - 5), caption + " · 2배 확대", 19)
        print("horde %(preset)s old_centre=%(old_centre)s new_centre=%(target_centre)s border=%(single_border)s shared=%(target_shared_width)s" % finding)
    image.convert("RGB").save(output / "horde_before_after.png")
    (output / "horde_seam_report.json").write_text(json.dumps(findings, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def catalogue(baseline, output):
    sheet = Image.new("RGB", (1920, 7 * 220 + 58), (19, 22, 27))
    detail = Image.new("RGBA", (1680, 5 * 300 + 58), (19, 22, 27, 255))
    preview.label(sheet, (20, 10), "13개 테마 · FHD 하단 50% 축소 · 문장은 우측 하단 목표 모형", 24)
    preview.label(detail, (20, 10), "고정 부품 원배율 · UHD cap / 이음 / 문장 · 한 텍셀 = 한 픽셀", 24)
    hashes, cap_masks, entries = {}, set(), []
    for index, theme in enumerate(PALETTES):
        report = json.loads((output / (theme + "_report.json")).read_text(encoding="utf-8"))
        for receipt in report["parts"]:
            path = ROOT / receipt["path"]
            actual = hashlib.sha256(path.read_bytes()).hexdigest()
            assert actual == receipt["sha256"], path
            hashes[receipt["path"]] = actual
        for preset in hud_parts.PRESETS:
            for part in ("deck_fill", "deck_joint", "rivet", "surround_edge_top", "surround_edge_left"):
                path = APPEARANCE / "Themes" / theme / "Parts" / preset / (part + ".tga")
                with Image.open(path) as art:
                    digest = hashlib.sha256(art.getchannel("A").tobytes()).hexdigest()
                expected = hashes.setdefault("alpha:" + preset + ":" + part, digest)
                assert digest == expected, (theme, preset, part, "common alpha mismatch")
        path = APPEARANCE / "Themes" / theme / "Parts/uhd/band_cap_left.tga"
        with Image.open(path) as art:
            cap_masks.add(hashlib.sha256(art.getchannel("A").tobytes()).hexdigest())
        x, y = (index % 2) * 960, (index // 2) * 220 + 58
        preview.label(sheet, (x + 12, y), theme + " · " + PALETTES[theme]["motif"], 18)
        with Image.open(output / (theme + "_fhd_light_bottom.png")) as art:
            tile = art.resize((art.width // 2, art.height // 2), Image.Resampling.LANCZOS)
            sheet.paste(tile, (x, y + 32))
        x, y = (index % 3) * 560, (index // 3) * 300 + 58
        preview.label(detail, (x + 12, y), theme, 20)
        for part, position, bounds in (
                ("band_cap_left", (x + 20, y + 54), (0, 84, 96, 204)),
                ("deck_joint", (x + 140, y + 54), (0, 0, 32, 160)),
                ("deck_crest", (x + 220, y + 42), (0, 0, 224, 224))):
            path = APPEARANCE / "Themes" / theme / "Parts/uhd" / (part + ".tga")
            if path.is_file():
                with Image.open(path) as art:
                    detail.alpha_composite(art.convert("RGBA").crop(bounds), position)
        entries.append({"theme": theme, "motif": PALETTES[theme]["motif"],
                        "grain": PALETTES[theme]["grain"], "parts": len(report["parts"]),
                        "crest_source": None if theme == "devil" else report["parts"][16]["source"]["path"]})
    assert len(cap_masks) == len(PALETTES), "fixed cap silhouettes must be distinct"
    receipts = {key: value for key, value in hashes.items() if not key.startswith("alpha:")}
    assert len(receipts) == 660
    sheet.save(output / "theme_contact_sheet.png")
    detail.convert("RGB").save(output / "theme_details_1x.png")
    report = {"themes": entries, "presets": list(hud_parts.PRESETS), "combinations": 39,
              "required_parts": 624, "optional_crests": 36, "sha256": receipts,
              "common_alpha_masks": {key: value for key, value in hashes.items() if key.startswith("alpha:")},
              "unique_fixed_cap_masks": len(cap_masks), "runtime_registered": False, "game_observed": False}
    (output / "catalogue_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("PASS catalogue themes=13 combinations=39 required=624 optional=36 hashes=660 common_masks=15 cap_silhouettes=13")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theme", choices=sorted(PALETTES), default="devil")
    parser.add_argument("--all", action="store_true", help="paint and validate all thirteen themes")
    parser.add_argument("--output", type=Path, default=ARTWORK)
    args = parser.parse_args()
    baseline = json.loads((REFERENCE / "geometry.json").read_text(encoding="utf-8"))
    for theme in PALETTES if args.all else (args.theme,):
        receipts = write_parts(theme, baseline, APPEARANCE)
        rendered = render(theme, baseline, args.output)
        checks = validate(theme, baseline)
        args.output.mkdir(parents=True, exist_ok=True)
        report = {"schema": "devil-forever-part-art/1", "theme": theme, "source_geometry_sha256":
                  hashlib.sha256((REFERENCE / "geometry.json").read_bytes()).hexdigest(),
                  "palette": PALETTES[theme], "tint": list(PALETTES[theme]["tint"]), "parts": receipts,
                  "rendered": rendered, "checks": checks, "runtime_registered": False, "game_observed": False}
        (args.output / (theme + "_report.json")).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                                          encoding="utf-8")
        print("render theme=%s presets=3 TGA=%d native_PNG=6 overlay_PNG=3 bottom_PNG=6" % (theme, len(receipts)))
        if theme == "horde":
            horde_comparison(baseline, args.output)
    if args.all:
        catalogue(baseline, args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
