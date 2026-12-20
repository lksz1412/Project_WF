"""Check the saved Alliance strips against the supplied screen rectangles."""
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "alliance-input"
OUTPUT = ROOT / "alliance-output"
OPENINGS = ("chat1", "chat2", "chat3", "minimap", "bar1", "bar2", "bar3")
# Native strip size, inner gap width, full rectangular ring area.
PRESETS = {
    "fhd": ((1920, 338), 1, 52472),
    "qhd": ((2560, 392), 1, 82840),
    "uhd": ((3840, 536), 2, 172816),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_png(path, size):
    require(path.is_file(), f"Missing {path}")
    with path.open("rb") as stream:
        # PNG IHDR specifies bit depth and color type before any decoder conversion.
        require(stream.read(26)[24:26] == bytes((8, 6)), f"{path}: expected 8-bit RGBA")
        stream.seek(0)
        with Image.open(stream, formats=["PNG"]) as image:
            require(image.size == size and image.mode == "RGBA" and image.n_frames == 1,
                    f"{path}: expected one {size} RGBA strip")
            return image.copy()


def canvas_box(box, origin, size):
    require(len(box) == 4 and len(origin) == 2 and all(type(n) is int for n in box + origin),
            f"Invalid screen coordinates {box}, origin {origin}")
    x, y = origin
    left, top, right, bottom = box[0] - x, box[1] - y, box[2] - x, box[3] - y
    require(0 <= left < right <= size[0] and 0 <= top < bottom <= size[1],
            f"Empty or out-of-bounds rectangle {box} at origin {origin}")
    return left, top, right, bottom


def check_band(alpha, outer, inner, label):
    x0, y0, x1, y1 = outer
    left, top, right, bottom = inner
    require(x0 < left < right < x1 and y0 < top < bottom < y1,
            f"{label}: invalid nested rectangles")
    # Top and bottom span the entire width, including all corner pixels.
    parts = ((x0, y0, x1, top), (x0, bottom, x1, y1),
             (x0, top, left, bottom), (right, top, x1, bottom))
    minimum = min(alpha.crop(part).getextrema()[0] for part in parts)
    require(minimum == 255, f"{label}: minimum alpha {minimum}, expected 255")
    return sum((r - l) * (b - t) for l, t, r, b in parts), minimum


def verify(name, spec):
    size, gap, expected_area = PRESETS[name]
    filename = f"whole-{name}.png"
    canvas = spec["canvas"]
    origin = canvas["origin_on_screen"]
    require(spec["return_file"] == filename, f"{name}: unexpected return file")
    require((canvas["width"], canvas["height"]) == size, f"{name}: wrong canvas")
    source = read_png(SOURCE / filename, size)
    output = read_png(OUTPUT / filename, size)

    openings = spec["openings"]
    require(set(openings) == set(OPENINGS), f"{name}: unexpected opening names")
    for key in OPENINGS:
        box = canvas_box(openings[key], origin, size)
        require(source.crop(box).tobytes() == output.crop(box).tobytes(),
                f"{name}: {key} RGBA changed")

    outer = canvas_box(spec["ring"]["outer"], origin, size)
    inner = canvas_box(spec["ring"]["inner"], origin, size)
    require(source.crop(inner).tobytes() == output.crop(inner).tobytes(),
            f"{name}: ring interior or separators changed")
    left, top, right, bottom = inner
    collar = (left - gap, top - gap, right + gap, bottom + gap)
    alpha = output.getchannel("A")
    area, minimum = check_band(alpha, outer, inner, f"{name} ring")
    require(area == expected_area, f"{name}: unexpected ring area {area}")
    count, _ = check_band(alpha, collar, inner, f"{name} collar")

    print(f"PASS {filename} {size[0]}x{size[1]} RGBA PNG | {len(openings)} unchanged: "
          f"{', '.join(OPENINGS)} | inner incl. separators unchanged")
    print(f"  {gap}px gap closed ({count} collar pixels) | "
          f"{area} ring pixels incl. corners | min alpha={minimum}")
    return len(openings), area


def main():
    presets = json.loads((SOURCE / "spec.json").read_text(encoding="utf-8"))["presets"]
    require(set(presets) == set(PRESETS), "Expected fhd, qhd and uhd")
    totals = [verify(name, presets[name]) for name in PRESETS]
    print(f"PASS {sum(n for n, _ in totals)} unchanged openings | "
          f"{sum(a for _, a in totals)} fully opaque ring pixels")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        raise SystemExit(f"FAIL: {error}") from error
