"""Status strip check: the composited strip is opaque across the full width; strip rows readable under white text."""
import argparse, json, sys
from pathlib import Path
import numpy as np

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "Collection/tools"))
import hud_parts

GEOM = json.loads((ROOT / "References/codex-appearance/29-theme-decoration/geometry.json").read_text(encoding="utf-8"))["presets"]
PARTS = ROOT / "Collection/AddOns/DevilForever_Appearance/Themes"


def linear(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def strip(theme, preset, name, start):
    size = hud_parts.spec(hud_parts.load_parts())[preset][name]
    problems, image = hud_parts.read_tga(PARTS / theme / "Parts" / preset / (name + ".tga"))
    return np.asarray(image.crop((0, start, size["width"], size["height"])), dtype=float)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme")
    theme = parser.parse_args().theme
    failed = False
    for preset in ("fhd", "qhd", "uhd"):
        v = GEOM[preset]
        split = v["surface_bounds"]["split"]
        start = v["status"][1] - split
        width = v["surface_bounds"]["width"]
        cap = v["part_sizes"]["cap"]
        pieces = {name: strip(theme, preset, name, start) for name in ("deck_fill", "deck_cap_left", "deck_cap_right", "deck_joint")}
        # Per part: opaque strip rows and white-text contrast.
        for name in ("deck_fill", "deck_cap_left", "deck_cap_right"):
            rows = pieces[name]
            alpha_min = int(rows[:, :, 3].min())
            lum = 0.2126 * linear(rows[:, :, 0]) + 0.7152 * linear(rows[:, :, 1]) + 0.0722 * linear(rows[:, :, 2])
            ratio = 1.05 / (float(np.percentile(lum, 95)) + 0.05)
            ok = alpha_min == 255 and ratio >= 4.5
            failed |= not ok
            print("%s %s %s alpha_min=%d white_text_contrast_p95=%.2f %s" % (theme, preset, name, alpha_min, ratio, "PASS" if ok else "FAIL"))
        # Composited status rect: caps at both ends, deck_fill repeated between them (cut, never scaled),
        # joints over the four divider centres, alpha combined with "over".
        height = pieces["deck_fill"].shape[0]
        alpha = np.zeros((height, width))

        def over(a, x):
            part = a[:, :max(0, min(a.shape[1], width - x))] / 255.0
            region = alpha[:, x:x + part.shape[1]]
            alpha[:, x:x + part.shape[1]] = region + part * (1 - region)

        fill = pieces["deck_fill"][:, :, 3]
        x = cap
        while x < width - cap:
            over(fill[:, :min(fill.shape[1], width - cap - x)], x)
            x += fill.shape[1]
        over(pieces["deck_cap_left"][:, :, 3], 0)
        over(pieces["deck_cap_right"][:, :, 3], width - cap)
        joint = pieces["deck_joint"][:, :, 3]
        for centre in v["joints"]:
            over(joint, int(np.floor(centre - joint.shape[1] / 2 + 0.5)))
        composite_min = int(round(alpha.min() * 255))
        ok = composite_min == 255
        failed |= not ok
        print("%s %s composited_status_rect %dx%d alpha_min=%d %s" % (theme, preset, width, height, composite_min, "PASS" if ok else "FAIL"))
    print("RESULT", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
