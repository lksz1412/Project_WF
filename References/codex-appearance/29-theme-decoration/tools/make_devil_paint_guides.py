"""Build paint-ownership guides from the fixed action-bar and chat bounds."""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageOps


PROJECT = Path(__file__).resolve().parents[1]
ART = PROJECT / "artwork" / "devil-redraw"
GEOMETRY = json.loads((PROJECT / "geometry.json").read_text(encoding="utf-8"))["presets"]
PAPER = (34, 40, 48, 255)
SILHOUETTE = (152, 158, 164, 255)
DARK_FACE = (105, 112, 120, 255)


def shoulder_mask(width, height, mirror=False):
    """A square mounting face and a sloped outside shoulder at native proportion."""
    mask = Image.new("L", (width, height))
    edge = []
    for x in range(width):
        t = x / max(1, width - 1)
        rise = min(1.0, 0.10 * t + 0.32 * t**2 + 0.74 * t**4)
        edge.append((x, round((height - 1) * 0.80 * (1 - rise))))
    ImageDraw.Draw(mask).polygon([*edge, (width - 1, height - 1), (0, height - 1)], fill=255)
    return ImageOps.mirror(mask) if mirror else mask


def write_guides(preset, geometry):
    x1, y1, x2, _ = map(int, geometry["desired_surround_outer"])
    split = geometry["surface_bounds"]["split"]
    screen_width, screen_height = geometry["screen"]
    shoulder_height = split - y1
    outside_width = x1
    assert screen_width - x2 == outside_width
    sample_scale = min(672 / outside_width, 384 / shoulder_height)
    sw, sh = round(outside_width * sample_scale), round(shoulder_height * sample_scale)
    sheet = Image.new("RGBA", (1536, 1024), PAPER)
    draw = ImageDraw.Draw(sheet)
    for left, mirror in ((round(390 - sw / 2), False), (round(1146 - sw / 2), True)):
        sheet.paste(SILHOUETTE, (left, 480 - sh, left + sw, 480),
                    shoulder_mask(sw, sh, mirror))
    draw.rectangle((58, 565, 981, 645), fill=SILHOUETTE)
    draw.rectangle((58, 719, 981, 812), fill=DARK_FACE)
    draw.rectangle((1071, 551, 1163, 949), fill=SILHOUETTE)
    draw.ellipse((1275, 618, 1446, 789), fill=SILHOUETTE)
    sheet.save(ART / f"{preset}-guide.png")
    top = geometry["surface_bounds"]["top"]
    native = Image.new("RGB", (screen_width, screen_height - top), (29, 35, 42))
    draft = ImageDraw.Draw(native)
    draft.rectangle((x1, y1 - top, x2 - 1, int(geometry["desired_surround_outer"][3]) - top - 1),
                    outline=(128, 139, 149), width=geometry["border"])
    for panel in geometry["panels"].values():
        px, py, pr, pb = map(int, panel["outer"])
        draft.rectangle((px, py - top, pr - 1, pb - top - 1),
                        outline=(98, 110, 122), width=geometry["border"])
    for left, mirror in ((0, False), (x2, True)):
        native.paste((188, 157, 103), (left, y1 - top, left + outside_width, split - top),
                     shoulder_mask(outside_width, shoulder_height, mirror))
    native.save(ART / f"{preset}-layout.png")
    return {"preset": preset, "screen": [screen_width, screen_height], "footer_origin_y": top,
            "surround_outer": geometry["desired_surround_outer"], "chat_top_y": split,
            "paint_footprint": [outside_width, shoulder_height],
            "sheet_size": list(sheet.size), "shoulder_on_guide": [sw, sh]}


def main():
    ART.mkdir(parents=True, exist_ok=True)
    rows = [write_guides(preset, GEOMETRY[preset]) for preset in ("fhd", "qhd", "uhd")]
    (ART / "guide-geometry.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
