"""Preview the painted frame with sample chat and ability icons over a gameplay background."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

import devil_redraw
from preview import preset_definition


PROJECT = Path(__file__).resolve().parents[1]
GEOMETRY = json.loads((PROJECT / "geometry.json").read_text(encoding="utf-8"))["presets"]
CAPTURE_HASH = "06c06919c26519ff9ccee68ee8c6635923cb2077204f6c55624a96aba9e386d0"
# The capture contributes backdrop and addon contents inside the painted frame.
WALL = (160, 22, 1590, 226)
MINIMAP_CONTENT = (1355, 947, 1509, 1101)
ICON_SOURCES = {
    0: (240, 905, 268, 933), 1: (282, 905, 310, 933),
    2: (325, 905, 353, 933), 3: (368, 905, 396, 933),
    8: (580, 905, 608, 933), 9: (623, 905, 651, 933),
    11: (708, 905, 736, 933), 12: (750, 905, 778, 933),
    18: (1007, 905, 1035, 933), 19: (1050, 905, 1078, 933),
}
CHAT_SAMPLES = {
    "chat1": ("일반", "일반 채널에 입장했습니다."),
    "chat2": ("파티", "준비 확인이 끝났습니다."),
    "chat3": ("시스템", "전리품을 획득했습니다."),
}


def add_lower_addons(frame, source, geometry, preset):
    """Show both lower action bars and the minimap in their fixed inner rectangles."""
    top = geometry["surface_bounds"]["top"]
    ax, ay, ar, ab = map(int, geometry["panels"]["action"]["inner"])
    action = frame.crop((ax, ay - top, ar, ab - top)).convert("RGBA")
    buttons = geometry["bars"][0]["buttons"]
    first, second = buttons[0]["onyx_alpha"], buttons[1]["onyx_alpha"]
    side = round(first[2] - first[0])
    pitch = round(second[0] - first[0])
    inset = first[0] - buttons[0]["full_button"][0]
    presets = preset_definition(preset)["fragments"]
    bars = next(part["values"]["frames"] for part in presets if part["folder"] == "Dominos")
    with Image.open(devil_redraw.runtime.ONYX) as texture:
        ring = texture.convert("RGBA").crop((8, 8, 120, 120)).resize((side, side), Image.Resampling.LANCZOS)
    button = Image.new("RGBA", (side, side), (38, 40, 43, 255))
    button.alpha_composite(ring)
    for bar_id in (4, 5):
        bar = bars[bar_id]
        x = round(bar["x"] * bar["scale"] + inset) - ax
        y = round(-bar["y"] * bar["scale"] + inset) - ay
        columns = bar["columns"]
        # The fifth bar's dfTail starts in the last four cells of the shared second row.
        start = columns - 4 if bar.get("dfTail") else 0
        for cell in range(start, start + 12):
            row, column = divmod(cell, columns)
            action.alpha_composite(button, (x + column * pitch, y + row * pitch))
    frame.paste(action.convert("RGB"), (ax, ay - top))
    mx, my, mr, mb = map(int, geometry["panels"]["minimap"]["inner"])
    frame.paste(ImageOps.fit(source.crop(MINIMAP_CONTENT), (mr - mx, mb - my), Image.Resampling.LANCZOS),
                (mx, my - top))


def add_demo_content(frame, source, geometry, preset, font_path):
    """Place sample addon content inside the frozen geometry."""
    top = geometry["surface_bounds"]["top"]
    draw = ImageDraw.Draw(frame)
    buttons = [button["onyx_alpha"] for group in geometry["bars"] if group["id"] in (1, 2, 3)
               for button in group["buttons"]]
    for index, cutout in ICON_SOURCES.items():
        x, y, right, bottom = map(int, buttons[index])
        pad = round((right - x) * 0.105)
        size = (right - x - 2 * pad, bottom - y - 2 * pad)
        sample = source.crop(cutout).resize(size, Image.Resampling.LANCZOS)
        frame.paste(sample, (x + pad, y - top + pad))
    add_lower_addons(frame, source, geometry, preset)
    border = geometry["border"]
    font = ImageFont.truetype(str(font_path), round(1.55 * border) + 4)
    for key, (channel, message) in CHAT_SAMPLES.items():
        x, _, _, bottom = geometry["panels"][key]["inner"]
        line_y = int(bottom) - top - 3 * border
        draw.text((x + border, line_y), f"[{channel}]  {message}", fill=(215, 207, 191),
                  font=font, anchor="ls", stroke_width=1, stroke_fill=(37, 35, 32))
    sx, sy, _, ey = geometry["status"]
    status_font = ImageFont.truetype(str(font_path), max(10, round((ey - sy) * .57)))
    draw.text((sx + border * 2, (sy + ey) // 2 - top), "가방     내구도     시계     지연",
              fill=(225, 217, 203), font=status_font, anchor="lm")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--capture", required=True, type=Path)
    parser.add_argument("--font", type=Path, default=Path("C:/Windows/Fonts/malgun.ttf"))
    parser.add_argument("--theme", choices=("devil", "horde", "alliance"), default="devil")
    args = parser.parse_args()
    devil_redraw.configure(args.theme)
    output = devil_redraw.HERE
    digest = hashlib.sha256(args.capture.read_bytes()).hexdigest()
    if digest != CAPTURE_HASH:
        raise ValueError("The ability samples are registered to the archived R219 capture.")
    rows = []
    with Image.open(args.capture) as source:
        wall = source.crop(WALL).convert("RGBA")
        for preset in ("fhd", "qhd", "uhd"):
            geometry = GEOMETRY[preset]
            width, height = geometry["screen"]
            size = (width, height - geometry["surface_bounds"]["top"])
            background = ImageOps.fit(wall, size, Image.Resampling.LANCZOS)
            frame = devil_redraw.render_scene(preset, mode="complete", background=background).convert("RGB")
            if frame.size != size:
                raise ValueError(f"{preset} footer size {frame.size}, expected {size}")
            add_demo_content(frame, source, geometry, preset, args.font)
            name = f"{preset}-gameplay-sample.png"
            frame.save(output / name)
            item = {"preset": preset, "file": name, "size": list(frame.size),
                    "sha256": hashlib.sha256((output / name).read_bytes()).hexdigest()}
            if preset == "uhd":
                left, y, right, _ = map(int, geometry["desired_surround_outer"])
                top = geometry["surface_bounds"]["top"]
                split = geometry["surface_bounds"]["split"]
                border = geometry["border"]
                y1, y2 = y - top - 2 * border, split - top + 6 * border
                item["native_corner_crops"] = {}
                for side, x1, x2 in (("left", 0, left + 12 * border),
                                      ("right", right - 12 * border, width)):
                    box = (x1, y1, x2, y2)
                    filename = f"{preset}-gameplay-{side}-1x.png"
                    frame.crop(box).save(output / filename)
                    item["native_corner_crops"][side] = {"file": filename, "box_in_footer": box}
                if args.theme != "devil":
                    box = (width - 480, max(0, frame.height - 220), width, frame.height)
                    filename = "uhd-gameplay-footer-right-1x.png"
                    frame.crop(box).save(output / filename)
                    item["footer_right_crop"] = {"file": filename, "box_in_footer": box}
            rows.append(item)
    provenance = {"kind": "layout simulation over an excerpt of a user-provided game capture",
                  "capture": args.capture.name, "capture_sha256": digest, "wall_crop": WALL,
                  "icons": ICON_SOURCES, "minimap_content": MINIMAP_CONTENT,
                  "lower_action": "Onyx texture, preset bars 4 and 5, including dfTail, clipped to action.inner",
                  "chat": "typeset sample text in fixed native panes",
                  "scope": "preview only; no game file or game session used", "files": rows}
    (output / "gameplay-preview.json").write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("complete gameplay-background simulations:", ", ".join(row["file"] for row in rows))


if __name__ == "__main__":
    main()
