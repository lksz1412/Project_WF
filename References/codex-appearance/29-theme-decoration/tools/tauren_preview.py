"""Render the Tauren layout over a gameplay background and export mobile detail views."""
import argparse
import json
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE.parent / "28-devil-structure/tools"))
import final_runtime as runtime


def render(room, output):
    output.mkdir(parents=True, exist_ok=True)
    geometry = json.loads((HERE / "geometry.json").read_text(encoding="utf8"))["presets"]
    ornaments = json.loads((HERE / "ornaments.json").read_text(encoding="utf8"))["themes"]["tauren"]

    def background(size, mode):
        source_height = round(room.width * size[1] / size[0])
        top = min(round(room.height * .58), room.height - source_height)
        strip = room.crop((0, top, room.width, top + source_height))
        return strip.resize(size, Image.Resampling.LANCZOS)

    runtime.background = background
    for preset, v in geometry.items():
        placed, surround, plan = runtime.runtime("tauren", preset)
        placed = [item for item in placed if item["part"] != "rivet"]
        frame = runtime.render("tauren", preset, placed, plan["bounds"], "scene").convert("RGBA")
        outer = surround["groups"][0]["outer"]
        top = v["surface_bounds"]["top"]
        split = v["surface_bounds"]["split"] - top
        for entry in ornaments[preset]:
            y = split + entry["offset"][1]
            if entry["anchor"].startswith("divider"):
                number = int(entry["anchor"].removeprefix("divider").removesuffix("_top"))
                x = v["joints"][number-1] + entry["offset"][0]
                with Image.open(runtime.APPEARANCE / entry["file"]) as source:
                    frame.alpha_composite(source.convert("RGBA").crop((0, 0, entry["width"], entry["height"])), (x, y))
                continue
            left = entry["anchor"] == "end_left"
            side = "left" if left else "right"
            width = entry["width"]
            x = entry["offset"][0] + (0 if left else frame.width)
            with Image.open(runtime.APPEARANCE / entry["file"]) as source:
                frame.alpha_composite(source.convert("RGBA").crop((0, 0, width, entry["height"])), (x, y))
            if width < outer["x1"]:
                with Image.open(HERE / "tauren-pilot" / f"{preset}-proposal-join-{side}.png") as join:
                    frame.alpha_composite(join.convert("RGBA"), (width if left else outer["x2"], y))
        full = frame.convert("RGB")
        full.save(output / f"{preset}-full.png")
        b = v["border"]
        j = v["joints"][0]
        views = {
            "wing": (j - 6*b, split - 3*b, j + 6*b, split + 12*b),
            "post": (j - 9*b, split - 2*b, j + 9*b, full.height),
            "corner": (0, outer["y1"] - top - b, outer["x1"] + 9*b, split + 3*b),
        }
        for name, box in views.items():
            detail = full.crop(box)
            width = 400 if name == "post" else 720
            detail.resize((width, round(detail.height*width/detail.width)), Image.Resampling.LANCZOS).save(
                output / f"{preset}-{name}.png")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("game_background", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    with Image.open(args.game_background) as background:
        render(background.convert("RGBA"), args.output)
