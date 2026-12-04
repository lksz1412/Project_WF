"""Make native-size mobile comparisons of the original art, the preferred fit and the current HUD."""
import argparse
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


def alliance_assembly(geometry):
    output = ART / "faction-redraw/alliance"
    painting = ART / "artwork/faction-redraw/alliance/uhd-paint.png"
    with Image.open(painting) as source:
        frame = source.convert("RGBA")
    opaque = frame.getchannel("A").point(lambda value: 255 if value >= 128 else 0)
    left, top, right, bottom = opaque.getbbox()
    box = (max(0,left-12), max(0,top-12), min(frame.width,right+12), min(frame.height,bottom+12))
    full = Image.new("RGBA", frame.size, "#33373a")
    full.alpha_composite(frame)
    full.crop(box).convert("RGB").save(output / "uhd-new-casting-1x.png")

    image_path = output / "uhd-complete-dark.png"
    file = image_path.relative_to(REPOSITORY).as_posix()
    before = subprocess.check_output(["git", "-C", str(REPOSITORY), "show", "2f8ec068:"+file])
    outer = geometry["desired_surround_outer"]
    bounds = geometry["surface_bounds"]
    x, y = round(outer[0])-205, round(outer[1])-bounds["top"]-12
    box = (x, y, x+606, bounds["split"]-bounds["top"]+geometry["border"]+22)
    with Image.open(io.BytesIO(before)) as old, Image.open(image_path) as current:
        stack_views(output / "uhd-shelf-change-1x.png",
                    [("이전 얼라이언스 · 같은 4K 위치", old.convert("RGB").crop(box)),
                     ("이번 얼라이언스 · 단축바 아래에서 이어지는 받침", current.convert("RGB").crop(box))])


def alliance_chat_status(geometry):
    """Compare the chat rims, opacity and metal finish at their native gameplay size."""
    output = ART / "faction-redraw/alliance"
    sample = output / "uhd-gameplay-sample.png"
    relative = sample.relative_to(REPOSITORY).as_posix()

    def archived_footer(revision):
        data = subprocess.check_output(["git", "-C", str(REPOSITORY), "show", f"{revision}:{relative}"])
        with Image.open(io.BytesIO(data)) as source:
            return source.convert("RGB")

    before = archived_footer("9cdd53c5")
    joined = archived_footer("cb17659d")
    opaque = archived_footer("d95df57b")
    with Image.open(sample) as source:
        current = source.convert("RGB")
    if any(frame.size != current.size for frame in (before, joined, opaque)):
        raise ValueError("Alliance comparison needs identical footer geometry.")

    top = geometry["surface_bounds"]["top"]
    border = geometry["border"]
    rim_y = geometry["surface_bounds"]["split"] - top
    status_y, bottom = geometry["status"][1] - top, geometry["status"][3] - top
    width = before.width
    mobile_width = 384

    for name, label, x in (("chat1", "1번 채팅창 왼쪽", 0),
                           ("chat3", "3번 채팅창 오른쪽", width - mobile_width)):
        box = (x, rim_y - border, x + mobile_width, status_y + 2)
        stack_views(output / f"uhd-{name}-rim-comparison-1x.png",
                    [(f"수정 전 · {label}", before.crop(box)),
                     (f"수정 후 · {label}", joined.crop(box))])

    rim_views, opaque_views = [], []
    post = geometry["joints"][0]
    for label, x in (("상태 글자 아래", 0), ("1·2번 사이 기둥 아래", post - mobile_width // 2)):
        box = (x, status_y - 3 * border, x + mobile_width, bottom + 3)
        rim_views.extend([(f"수정 전 · {label}", before.crop(box)),
                          (f"수정 후 · {label}", joined.crop(box))])
        opaque_views.extend([(f"직전 반투명 · {label}", joined.crop(box)),
                             (f"현재 불투명 · {label}", opaque.crop(box))])
    stack_views(output / "uhd-status-items-comparison-1x.png", rim_views)
    stack_views(output / "uhd-status-opaque-1x.png", opaque_views)

    shoulder_left = round(geometry["desired_surround_outer"][0]) - mobile_width + 12
    shoulder = (shoulder_left, rim_y - 52, shoulder_left + mobile_width, rim_y + border + 9)
    status = (0, status_y - 2 * border, mobile_width, bottom + 3)
    stack_views(output / "uhd-status-material-1x.png",
                [("기준 · 단축바를 받치는 은빛 프레임", current.crop(shoulder)),
                 ("직전 · 채팅창 아래 상태띠", opaque.crop(status)),
                 ("수정 · 같은 위치의 상태띠", current.crop(status))])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--theme", choices=("alliance", "horde"))
    requested = parser.parse_args().theme
    uhd = json.loads((ART / "geometry.json").read_text(encoding="utf-8"))["presets"]["uhd"]
    if requested in (None, "horde"):
        compare("horde", "devil", "데빌 원화 · 호드에 적용한 형상", "호드", uhd)
    if requested in (None, "alliance"):
        compare("alliance", "alliance", "얼라이언스 원화 · 은빛 잎새와 금선", "얼라이언스", uhd)
        alliance_assembly(uhd)
        alliance_chat_status(uhd)
