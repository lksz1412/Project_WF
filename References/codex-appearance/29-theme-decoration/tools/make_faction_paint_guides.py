"""Draw placement and material guides for independent faction paintings."""
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps


ROOT = Path(__file__).resolve().parents[1]
SHEET = (1536, 1024)
PAPER = "#222830"
HUES = {
    "horde": ("#645b55", "#322e2c", "#863e32", "#ab7761"),
    "alliance": ("#989995", "#535e69", "#182f4c", "#ac9665"),
}


def shoulder(theme, width, height):
    top, front, inset, trim = HUES[theme]
    image = Image.new("RGBA", (width, height))
    draw = ImageDraw.Draw(image)

    def points(coords):
        return [(round(x * (width - 1)), round(y * (height - 1))) for x, y in coords]

    xs = np.linspace(0, 1, width)
    if theme == "horde":
        levels = [(0, .65), (.07, .54), (.27, .52), (.52, .47), (.66, .37),
                  (.79, .15), (.89, .015), (.98, .015), (1, .015)]
    else:
        levels = [(0, .66), (.05, .56), (.20, .49), (.40, .47), (.58, .40),
                  (.73, .23), (.84, .045), (.90, .015), (1, .015)]
    heights = np.interp(xs, *zip(*levels))
    outline = list(zip(xs, heights)) + [(1, 1), (0, 1)]
    draw.polygon(points(outline), fill=top)
    mask = image.getchannel("A")

    if theme == "horde":
        draw.polygon(points([(0, .97), (.16, .73), (.54, .52), (.30, .77),
                             (.84, .72), (1, .48), (1, 1), (0, 1)]), fill=front)
        draw.polygon(points([(.32, .83), (.67, .58), (.79, .40), (.92, .17),
                             (.965, .13), (.965, .56), (.66, .84)]), fill=inset)
        draw.polygon(points([(0, .98), (.12, .70), (.36, .54), (.51, .50),
                             (.25, .70)]), fill=trim)
    else:
        lip_x = np.linspace(.32, .975, 60)
        lip_y = np.interp(lip_x, xs, heights) + .035
        depth = np.interp(lip_x, [.32, .47, .72, .975], [0, .06, .21, .34])
        curve = list(zip(lip_x, lip_y + depth))
        draw.polygon(points(list(zip(lip_x, lip_y)) + list(reversed(curve))), fill=inset)
        draw.line(points(curve), fill=trim, width=max(2, round(height * .022)))
        draw.polygon(points([(0, .98), (.05, .88), (.29, .84), (.60, .83),
                             (.84, .77), (1, .58), (1, 1), (0, 1)]), fill=front)
        # Three converging tapered shapes reserve space for raised silver leaves.
        for tip, mid, root in [((.07, .56), (.24, .55), (.46, .77)),
                               ((.075, .68), (.23, .63), (.45, .79)),
                               ((.12, .81), (.25, .72), (.44, .805))]:
            draw.polygon(points([tip, mid, root, (mid[0] + .025, mid[1] + .088)]),
                         fill="#bcc0bb")
    image.putalpha(mask)
    return image


def write_guide(theme, preset, geom):
    x1, y1, x2, _ = map(int, geom["desired_surround_outer"])
    width = x1
    height = geom["surface_bounds"]["split"] - y1
    assert geom["screen"][0] - x2 == width
    scale = min(672 / width, 384 / height)
    cap = shoulder(theme, round(width * scale), round(height * scale))
    sheet = Image.new("RGBA", SHEET, PAPER)
    for centre, art in ((390, cap), (1146, ImageOps.mirror(cap))):
        sheet.alpha_composite(art, (round(centre - art.width / 2), 480 - art.height))
    main, dark, colour, edge = HUES[theme]
    draw = ImageDraw.Draw(sheet)
    draw.rectangle((58, 565, 981, 645), fill=dark)
    draw.rectangle((58, 566, 981, 595), fill=main)
    draw.rectangle((58, 602, 981, 625), fill=colour)
    draw.rectangle((58, 600, 981, 603), fill=edge)
    draw.rectangle((58, 719, 981, 812), fill=colour)
    draw.rectangle((58, 719, 981, 724), fill=dark)
    draw.rectangle((58, 805, 981, 811), fill=edge)
    draw.rectangle((1071, 551, 1163, 949), fill=main)
    draw.rectangle((1087, 551, 1150, 949), fill=colour)
    draw.rectangle((1084, 551, 1088, 949), fill=edge)
    draw.rectangle((1148, 551, 1152, 949), fill=edge)
    draw.ellipse((1275, 618, 1446, 789), fill=edge)
    folder = ROOT / "artwork/faction-redraw" / theme
    sheet.save(folder / f"{preset}-guide.png")


if __name__ == "__main__":
    presets = json.loads((ROOT / "geometry.json").read_text(encoding="utf-8"))["presets"]
    for name, geometry in presets.items():
        for faction in HUES:
            write_guide(faction, name, geometry)
