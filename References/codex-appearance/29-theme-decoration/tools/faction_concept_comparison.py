"""Show the same side of the original concept and the new, native-size game composite."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ART = Path(__file__).resolve().parents[1]
MASTERS = ART.parent / "22" / "racial-masters"
FONT = Path("C:/Windows/Fonts/malgun.ttf")
CONCEPT_BOX = (0, 78, 577, 362)


def compare(theme, concept, concept_label, theme_label):
    output = ART / "faction-redraw" / theme
    with Image.open(MASTERS / f"{concept}-whole.png") as source:
        original = source.convert("RGBA").crop(CONCEPT_BOX)
    backdrop = Image.new("RGBA", original.size, "#303237")
    backdrop.alpha_composite(original)
    with Image.open(output / "uhd-gameplay-left-1x.png") as source:
        current = source.convert("RGB")
    if current.width != original.width:
        raise ValueError("The two native crops must have the same width.")
    caption = 36
    canvas = Image.new("RGB", (current.width, 2 * caption + original.height + current.height), "#202226")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(str(FONT), 17)
    for y, label, view in ((0, concept_label, backdrop.convert("RGB")),
                           (caption + original.height, theme_label, current)):
        draw.text((10, y + 7), label, font=font, fill="#e5e5e5")
        canvas.paste(view, (0, y + caption))
    canvas.save(output / "uhd-concept-comparison-1x.png")


if __name__ == "__main__":
    compare("horde", "devil", "데빌 원화 · 호드에 적용한 형상", "호드 · 현재 UHD 왼쪽 접점")
    compare("alliance", "alliance", "얼라이언스 원화 · 은빛 잎새와 금선", "얼라이언스 · 현재 UHD 왼쪽 접점")
