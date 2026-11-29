"""Make native-size mobile comparisons of the original art, the preferred fit and the current HUD."""
import io
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ART = Path(__file__).resolve().parents[1]
REPOSITORY = ART.parents[2]
MASTERS = ART.parent / "22" / "racial-masters"
FONT = Path("C:/Windows/Fonts/malgun.ttf")
CONCEPT_BOX = (0, 78, 577, 362)
PREFERRED = "9a03bc2f"


def stack_views(output, views):
    width = views[0][1].width
    if any(view.width != width for _, view in views):
        raise ValueError("Native crops in a comparison must have the same width.")
    caption = 36
    height = sum(caption + view.height for _, view in views)
    canvas = Image.new("RGB", (width, height), "#202226")
    draw = ImageDraw.Draw(canvas)
    font = ImageFont.truetype(str(FONT), 17)
    y = 0
    for label, view in views:
        draw.text((10, y + 7), label, font=font, fill="#e5e5e5")
        canvas.paste(view, (0, y + caption))
        y += caption + view.height
    canvas.save(output)


def compare(theme, concept, concept_label, theme_label, geometry):
    output = ART / "faction-redraw" / theme
    with Image.open(MASTERS / f"{concept}-whole.png") as source:
        original = source.convert("RGBA").crop(CONCEPT_BOX)
    backdrop = Image.new("RGBA", original.size, "#33373a")
    backdrop.alpha_composite(original)
    left = output / "uhd-gameplay-left-1x.png"
    with Image.open(left) as source:
        current = source.convert("RGB")
    relative = left.relative_to(REPOSITORY).as_posix()
    preferred_bytes = subprocess.check_output(["git", "-C", str(REPOSITORY), "show", f"{PREFERRED}:{relative}"])
    with Image.open(io.BytesIO(preferred_bytes)) as source:
        preferred = source.convert("RGB")
    preview = json.loads((output / "gameplay-preview.json").read_text(encoding="utf-8"))
    uhd = next(item for item in preview["files"] if item["preset"] == "uhd")
    box = uhd["native_corner_crops"]["left"]["box_in_footer"]
    with Image.open(output / "uhd-complete-dark.png") as source:
        neutral_corner = source.convert("RGB").crop(box)
    stack_views(output / "uhd-concept-comparison-1x.png",
                [(concept_label, backdrop.convert("RGB")), (f"{theme_label} · 이번 UHD 코너, 같은 회색 배경", neutral_corner)])
    stack_views(output / "uhd-preferred-current-1x.png",
                [(f"{theme_label} · 더 낫다고 하신 판", preferred), (f"{theme_label} · 이번 판", current)])
    if theme == "horde":
        with Image.open(ART / "devil-redraw" / "uhd-complete-dark.png") as source:
            approved = source.convert("RGB").crop(box)
        stack_views(output / "uhd-devil-colour-1x.png",
                    [("승인 데빌 · 실제 UHD 부품", approved),
                     ("호드 · 같은 부품 형상에 오그리마 배색", neutral_corner)])

    # The first shared divider runs from the top of the chat to the status strip.
    x = geometry["joints"][0] - current.width // 2
    bounds = geometry["surface_bounds"]
    y = bounds["split"] - bounds["top"] - geometry["border"]
    bottom = geometry["status"][3] - bounds["top"]
    with Image.open(output / "uhd-gameplay-sample.png") as source:
        divider = source.convert("RGB").crop((x, y, x + current.width, bottom))
    stack_views(output / "uhd-material-detail-1x.png",
                [(f"{theme_label} · 도미노스 왼쪽 장식", current), ("채팅 1·2 사이의 기둥과 상태띠", divider)])


if __name__ == "__main__":
    uhd = json.loads((ART / "geometry.json").read_text(encoding="utf-8"))["presets"]["uhd"]
    compare("horde", "devil", "데빌 원화 · 호드에 적용한 형상", "호드", uhd)
    compare("alliance", "alliance", "얼라이언스 원화 · 은빛 잎새와 금선", "얼라이언스", uhd)
