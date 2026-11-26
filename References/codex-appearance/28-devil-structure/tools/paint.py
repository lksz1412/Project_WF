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
              "accent": (130, 111, 82), "tint": TINT},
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
        for name in parts["required"]:
            size = specification[preset][name]
            image = make_part(name, size, baseline["presets"][preset], palette)
            path = folder / (name + ".tga")
            data = hud_parts.tga_bytes(image)
            path.write_bytes(data)
            receipts.append({"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(data).hexdigest(),
                             "preset": preset, "part": name, "size": size})
    return receipts


def lua_placements(theme, preset):
    harness = preview.composition_harness()
    lua = harness.session()
    harness.ship(lua, theme, preset, harness.part_names(lua, optional=False))
    harness.apply(lua, theme, preset)
    return harness.visible_parts(lua)


def compose_overlay(theme, preset):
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
    preview.label(image, (size * 1.2, size * 3), "채팅 필터 alpha 92/255 · 현재 합성기 Onyx 간격 3 px · 게임 실측 전", size)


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
        overlay, placements = compose_overlay(theme, preset)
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
        checks[preset] = {"interior_tint": list(PALETTES[theme]["tint"]), "panels": 3,
                          "shared_width": border * 2 + 2, "border": border,
                          "native_size": list(overlay.size), "all_placements_one_texel_per_pixel": True,
                          "rivet_alpha_axes_equal": True}
    print("PASS parts=%d format_errors=0 chat_interiors=9 shared_borders=12 no_stretch=3 round_rivets=3" % files)
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theme", choices=sorted(PALETTES), default="devil")
    parser.add_argument("--output", type=Path, default=ARTWORK)
    args = parser.parse_args()
    baseline = json.loads((REFERENCE / "geometry.json").read_text(encoding="utf-8"))
    receipts = write_parts(args.theme, baseline, APPEARANCE)
    rendered = render(args.theme, baseline, args.output)
    checks = validate(args.theme, baseline)
    args.output.mkdir(parents=True, exist_ok=True)
    report = {"schema": "devil-forever-part-art/1", "theme": args.theme, "source_geometry_sha256":
              hashlib.sha256((REFERENCE / "geometry.json").read_bytes()).hexdigest(),
              "tint": list(PALETTES[args.theme]["tint"]), "parts": receipts, "rendered": rendered,
              "checks": checks, "runtime_registered": False, "game_observed": False}
    (args.output / (args.theme + "_report.json")).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n",
                                                            encoding="utf-8")
    print("render theme=%s presets=3 TGA=%d native_PNG=6 overlay_PNG=3 bottom_PNG=6" % (args.theme, len(receipts)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
