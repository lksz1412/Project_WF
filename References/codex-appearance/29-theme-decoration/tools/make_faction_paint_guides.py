"""Make geometry-only guides for painting the faction sets at their three native proportions."""
import io
import json
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps


ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = ROOT.parents[2]
PAPER = "#26292d"
COLOURS = {
    "horde": ("#514942", "#302b29", "#542e26", "#827266", "#302421"),
    "alliance": ("#6e6d6a", "#414347", "#142135", "#96815b", "#262b34"),
}


def section_heights(theme, preset):
    """Measure the original Alliance casting or the resolution-matched approved Devil outline."""
    if theme == "horde":
        directory, revision = "devil-redraw", "d4bcae92"
    else:
        name = "References/codex-appearance/22/racial-masters/alliance-whole.png"
        data = subprocess.check_output(["git", "-C", str(REPOSITORY), "show", f"477eb062:{name}"])
        with Image.open(io.BytesIO(data)) as source:
            alpha = np.asarray(source.getchannel("A"))
        columns = np.array([0, 12, 24, 36, 50, 70, 90, 110, 125, 137, 145, 150,
                            155, 160, 165, 170, 179, 190, 200])
        top = np.array([np.flatnonzero(alpha[88:343, x] >= 150)[0] + 88 for x in columns])
        return columns / 200, (343 - top) / (343 - top[-1])
    name = (ROOT / directory / f"{preset}-support-left.png").relative_to(REPOSITORY)
    data = subprocess.check_output(["git", "-C", str(REPOSITORY), "show", f"{revision}:{name.as_posix()}"])
    with Image.open(io.BytesIO(data)) as source:
        alpha = np.asarray(source.getchannel("A"))
    height, width = alpha.shape
    positions = np.linspace(0, 1, 25)
    filled = (alpha >= 150).sum(axis=0)
    profile = []
    for x in positions:
        column = min(width - 1, round(x * (width - 1)))
        radius = max(1, width // 160)
        neighbours = filled[max(0, column - radius):min(width, column + radius + 1)]
        profile.append(float(np.median(neighbours)) / height)
    return positions, np.maximum.accumulate(profile)


def shoulder(theme, size, profile):
    width, height = size
    metal, shadow, inset, trim, _ = COLOURS[theme]
    art = Image.new("RGBA", size)
    draw = ImageDraw.Draw(art)
    xs = np.linspace(0, 1, width)
    positions, heights = profile
    if theme == "alliance":
        extension = max(0, 1 - height / width)
        positions = positions + extension * positions * (1 - positions)
    top = np.rint((1 - np.interp(xs, positions, heights)) * (height - 1)).astype(int)
    curve = list(zip(range(width), top.tolist()))
    draw.polygon(curve + [(width - 1, height - 1), (0, height - 1)], fill=metal)
    mask = art.getchannel("A")
    # The inset is underneath the single metal sweep. At the low outer toe the face is solid.
    if theme == "alliance":
        # The recessed blue belongs inside the opening, above the base of the silver casting.
        u, v = np.meshgrid(np.arange(width) / max(1, width - 1),
                           np.arange(height) / max(1, height - 1))
        lip_width = max(2, min(.045 * width, .065 * height)) / width
        inner = ((np.maximum(1 - u, 0) / lip_width) ** 2
                 + (np.maximum(v - .65, 0) / .095) ** 2)
        pocket = (v <= .745) & (inner <= 1)
        pixels = np.asarray(art).copy()
        pixels[pocket, :3] = [21, 31, 48]
        rim_width = max(1, round(height * .018))
        face = Image.fromarray((pocket * 255).astype("uint8"))
        lip = np.asarray(face.filter(ImageFilter.MaxFilter(2 * rim_width + 1))) > 0
        pixels[lip & ~pocket, :3] = [148, 122, 78]
        art = Image.fromarray(pixels)
        draw = ImageDraw.Draw(art)
        nose = [(i, round(height * (.83 + .025 * np.exp(-i / max(1, width * .08))))) for i in range(width)]
        draw.polygon(nose + [(width-1, height-1), (0, height-1)], fill="#363638")
        draw.line(nose, fill="#92908b", width=max(1, round(height * .012)))
        bend = round((.75 + .12 * extension) * width)
        length = min(round(.65 * height), round(.49 * width))
        base = round(.824 * height)
        for rise, length_fraction, root_offset in ((.18, .82, .16), (.135, 1, .08), (.085, .92, 0)):
            tip = bend - round(length * length_fraction)
            root = bend + round(length * root_offset)
            draw.line([(tip, base-round(height*rise)),
                       ((tip+root)//2, base-round(height*rise*.62)), (root, base)],
                      fill="#aaa6a0", width=max(1, round(height*.012)))
        art.putalpha(mask)
        return art
    exposed = np.interp(xs, [0, .24, .5, .75, 1], [0, 0, .085, .23, .53])
    rim = np.rint((1 - exposed) * (height - 1)).astype(int)
    cut = int(.25 * width)
    join = [(i, int(rim[i])) for i in range(cut, width)]
    draw.polygon(join + [(width - 1, height - 1), (cut, height - 1)], fill=inset)
    draw.line(join, fill=shadow, width=max(1, height // 68))
    bevel = [(i, min(height - 1, int(top[i]) + max(2, round(height * .045)))) for i in range(width)]
    draw.line(bevel, fill="#827c72", width=max(1, height // 60))
    art.putalpha(mask)
    return art


def write_guide(theme, preset, geom):
    width, y1, x2, _ = map(int, geom["desired_surround_outer"])
    height = geom["surface_bounds"]["split"] - y1
    assert geom["screen"][0] - x2 == width
    scale = min(660 / width, 372 / height)
    headroom = 2 if preset == "fhd" else 3
    cap = shoulder(theme, (round(width * scale), round((height - headroom) * scale)),
                   section_heights(theme, preset))
    sheet = Image.new("RGBA", (1536, 1024), PAPER)
    for centre, part in ((390, cap), (1146, ImageOps.mirror(cap))):
        sheet.alpha_composite(part, (round(centre - part.width / 2), 480 - part.height))
    metal, shadow, inset, trim, status = COLOURS[theme]
    draw = ImageDraw.Draw(sheet)
    draw.rectangle((58, 565, 981, 645), fill=shadow)
    draw.rectangle((58, 565, 981, 614), fill=metal)
    trim_y = 636 if theme == "alliance" else 614
    if theme == "alliance":
        draw.line((58, 614, 981, 614), fill=shadow)
    draw.rectangle((58, trim_y, 981, trim_y + (2 if theme == "alliance" else 3)), fill=trim)
    draw.rectangle((58, 719, 981, 812), fill=status)
    draw.rectangle((58, 804, 981, 810), fill=shadow)
    draw.rectangle((1071, 551, 1163, 949), fill=shadow)
    draw.rectangle((1075, 551, 1134, 949), fill=metal)
    draw.rectangle((1134, 551, 1137, 949), fill=trim)
    draw.rectangle((1138, 551, 1158, 949), fill=inset)
    if theme == "horde":
        draw.ellipse((1275, 618, 1446, 789), fill=trim)
    sheet.save(ROOT / "artwork/faction-redraw" / theme / f"{preset}-guide.png")


if __name__ == "__main__":
    presets = json.loads((ROOT / "geometry.json").read_text(encoding="utf-8"))["presets"]
    for name, geometry in presets.items():
        for faction in COLOURS:
            write_guide(faction, name, geometry)
