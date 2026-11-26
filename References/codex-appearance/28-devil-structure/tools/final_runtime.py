"""Render shipped parts from the production Lua Apply path; optionally verify a release ZIP."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import zipfile

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[4]
REFERENCE = Path(__file__).resolve().parents[1]
APPEARANCE = ROOT / "Collection/AddOns/DevilForever_Appearance"
ONYX = ROOT / "Collection/AddOns/Masque_Onyx/Textures/Base/Frame.tga"
PREFIX = "Interface/AddOns/DevilForever_Appearance/"
sys.path.insert(0, str(ROOT / "Collection/tools"))
import hud_parts

spec = importlib.util.spec_from_file_location("runtime_parts", ROOT / "Collection/tests/composition/parts.py")
parts = importlib.util.module_from_spec(spec)
spec.loader.exec_module(parts)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def plain(value):
    if hasattr(value, "items"):
        keys = list(value.keys())
        if keys and all(isinstance(k, int) for k in keys):
            return [plain(value[k]) for k in sorted(keys)]
        return {k: plain(v) for k, v in value.items()}
    return value


def runtime(theme, preset):
    lua = parts.onyx_session(preset)
    g = lua.globals()
    g.TEST_theme = theme
    lua.execute("DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    comp = g.DevilForever_Composition
    assert comp.active and comp.partsShown
    return parts.visible_parts(lua), plain(comp.surroundPlan), plain(comp.partsPlan)


def background(size, mode):
    image = Image.new("RGBA", size)
    draw = ImageDraw.Draw(image)
    base = (151, 186, 194) if mode == "light" else (32, 53, 67)
    for y in range(size[1]):
        colour = tuple(max(0, c - round(y / max(1, size[1]) * 25)) for c in base)
        draw.line((0, y, size[0], y), fill=colour + (255,))
    # The same visible bands continue behind all three translucent chat panels.
    for x in range(-100, size[0], 180):
        draw.polygon(((x, size[1]), (x + 100, 20), (x + 210, size[1])),
                     fill=((92, 129, 102, 255) if mode == "light" else (22, 40, 34, 255)))
    return image


def render(theme, preset, placed, bounds, mode):
    width, height = parts.GEOMETRY[preset]["screen"]
    top = int(bounds["top"])
    image = background((width, height - top), mode)
    by_frame = {False: [], True: []}
    for item in placed:
        by_frame[item["frame"] == "DevilForever_CompositionSurround"].append(item)
    for surround in (False, True):
        for p in sorted(by_frame[surround], key=lambda p: ({"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2}[p["layer"]], p["sublevel"])):
            path = APPEARANCE / "Themes" / theme / "Parts" / preset / (p["part"] + ".tga")
            errors, art = hud_parts.read_tga(path)
            assert not errors
            piece = art.crop((0, 0, int(p["width"]), int(p["height"])))
            image.alpha_composite(piece, (int(p["x"]), int(p["y"]) - top))
        if not surround:
            with Image.open(ONYX) as raw:
                normal = raw.convert("RGBA").crop((8, 8, 120, 120))
            pixels = parts.GEOMETRY[preset]["pixels"]
            normal = normal.resize((pixels, pixels), Image.Resampling.BILINEAR)
            draw = ImageDraw.Draw(image)
            for row in parts.GEOMETRY[preset]["visible"]:
                for index in range(12):
                    x, y = int(row["x1"] + index * (pixels + 2)), int(row["y1"]) - top
                    draw.rectangle((x, y, x + pixels - 1, y + pixels - 1), fill=(43, 53, 64, 255))
                    image.alpha_composite(normal, (x, y))
    return image.convert("RGB")


def verify_sources(catalogue):
    hashes = {}
    for relative, expected in catalogue["sha256"].items():
        actual = digest((ROOT / relative).read_bytes())
        assert actual == expected, relative
        hashes[relative] = actual
    assert len(hashes) == 660
    geometry = json.loads((REFERENCE / "geometry.json").read_text(encoding="utf-8"))
    presets = {}
    for relative, item in geometry["sources"].items():
        if "/Presets/" in relative:
            actual = digest((ROOT / relative).read_bytes())
            assert actual == item["sha256"], relative
            presets[relative] = actual
    assert len(presets) == 3
    return hashes, presets


def verify_zip(path, hashes):
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        actual_parts = {name for name in names if name.startswith(PREFIX + "Themes/") and "/Parts/" in name}
        wanted = {"Interface/AddOns/" + name.removeprefix("Collection/AddOns/") for name in hashes}
        assert actual_parts == wanted, (len(actual_parts), len(wanted))
        assert len(names) == len(set(names)), "duplicate ZIP entries"
        for relative, expected in hashes.items():
            name = "Interface/AddOns/" + relative.removeprefix("Collection/AddOns/")
            assert digest(archive.read(name)) == expected, name
        composition = PREFIX + "Composition.lua"
        assert archive.read(composition) == (APPEARANCE / "Composition.lua").read_bytes()
        presets = list((ROOT / "Collection/AddOns/!DevilForever_Core/Presets").glob("*.lua"))
        for source in presets:
            name = "Interface/AddOns/" + source.relative_to(ROOT / "Collection/AddOns").as_posix()
            assert archive.read(name) == source.read_bytes(), name
    return {"filename": path.name, "sha256": digest(path.read_bytes()), "part_paths": 660,
            "part_hash_mismatches": 0, "preset_files": len(presets), "preset_mismatches": 0,
            "composition_matches_worktree": True}


def verify_crest(theme, preset, placement, border, chat):
    size = hud_parts.load_parts()["size"](preset, "deck_crest")
    source_theme = "skyborne" if theme == "skyborne-horde" else theme
    with Image.open(APPEARANCE / "Themes/Crests" / (source_theme + ".tga")) as raw:
        original = raw.convert("RGBA")
        original = original.crop(original.getchannel("A").getbbox())
    scale = min(size["width"] / original.width, size["height"] / original.height)
    dimensions = (round(original.width * scale), round(original.height * scale))
    original = original.resize(dimensions, Image.Resampling.LANCZOS)
    original.putalpha(original.getchannel("A").point(lambda alpha: round(alpha * 55 / 255)))
    crop = (0, 0, round(dimensions[0] * .70), round(dimensions[1] * .70))
    visible = original.crop(crop)
    expected = Image.new("RGBA", (size["canvasWidth"], size["canvasHeight"]))
    expected.alpha_composite(visible, (size["width"] - visible.width, size["height"] - visible.height))
    problems, art = hud_parts.read_tga(APPEARANCE / "Themes" / theme / "Parts" / preset / "deck_crest.tga")
    assert not problems
    assert art.tobytes() == expected.tobytes(), (theme, preset, "left/top 70% source crop")
    assert art.getchannel("A").getextrema()[1] <= 55
    bbox = art.getchannel("A").getbbox()
    inner = [int(chat["x"] + border), int(-chat["y"] + border),
             int(chat["x"] + chat["width"] - border), int(-chat["y"] + chat["height"] - border)]
    assert placement["x"] + bbox[0] >= inner[0] and placement["y"] + bbox[1] >= inner[1]
    assert placement["x"] + bbox[2] <= inner[2] and placement["y"] + bbox[3] <= inner[3]
    return {"resized_full_size": dimensions, "visible_crop": crop, "visible_fraction": [.70, .70],
            "part_alpha_bbox": bbox, "source_pixels_match": True, "inside_chat3_frame": True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=REFERENCE / "final-runtime")
    parser.add_argument("--zip", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    catalogue = json.loads((REFERENCE / "artwork/catalogue_report.json").read_text(encoding="utf-8"))
    hashes, presets = verify_sources(catalogue)
    rows, thumbs = [], []
    for preset in hud_parts.PRESETS:
        for theme in hud_parts.THEMES:
            placed, surround, plan = runtime(theme, preset)
            border = hud_parts.load_parts()["sizes"][preset]["border"]
            outer = surround["groups"][0]["outer"]
            inner = [outer["x1"] + border, outer["y1"] + border, outer["x2"] - border, outer["y2"] - border]
            first, last = parts.GEOMETRY[preset]["visible"][0], parts.GEOMETRY[preset]["visible"][-1]
            assert inner == [first["x1"], first["y1"], last["x2"], last["y2"]]
            crests = [p for p in placed if p["part"] == "deck_crest"]
            assert len(crests) == int(theme != "devil")
            chat = parts.GEOMETRY[preset]["items"]["chat3"]
            anchor = [int(chat["x"] + chat["width"] - border), int(-chat["y"] + chat["height"] - border)]
            crest_check = None
            for c in crests:
                assert [c["x"] + c["width"], c["y"] + c["height"]] == anchor
                crest_check = verify_crest(theme, preset, c, border, chat)
            rows.append({"theme": theme, "preset": preset, "parts_active": True, "placements": len(placed),
                         "ring_inner": inner, "gap_px": [0] * 4, "overlap_px": [0] * 4,
                         "crest_corner": anchor if crests else None, "crest_crop": crest_check})
            if theme == "horde":
                for mode in ("light", "dark"):
                    render(theme, preset, placed, plan["bounds"], mode).save(args.output / ("horde_%s_%s.png" % (preset, mode)))
            if preset == "fhd":
                image = render(theme, preset, placed, plan["bounds"], "light")
                if theme != "horde":
                    image.save(args.output / (theme + "_fhd_light.png"))
                thumb = image.resize((960, image.height // 2), Image.Resampling.LANCZOS)
                thumbs.append((theme, thumb))
    sheet = Image.new("RGB", (960, sum(im.height + 24 for _, im in thumbs)), (22, 27, 34))
    draw, y = ImageDraw.Draw(sheet), 0
    for theme, im in thumbs:
        draw.text((10, y + 6), theme + " | production Lua / FHD 50%", fill=(238, 240, 245))
        sheet.paste(im, (0, y + 24))
        y += im.height + 24
    sheet.save(args.output / "themes_13.png")
    with Image.open(args.output / "horde_uhd_light.png") as full:
        x, top = 433, 1712 - 1616
        full.crop((x - 16, top - 16, x + 130, top + 130)).resize((584, 584), Image.Resampling.NEAREST).save(args.output / "horde_uhd_contact_4x.png")
    report = {"schema": "hud-final-runtime/1", "game_observed": False, "runtime_registration_overridden": False,
              "combinations": len(rows), "corner_crests": sum(r["crest_corner"] is not None for r in rows),
              "composition_sha256": digest((APPEARANCE / "Composition.lua").read_bytes()),
              "verified_art_files": len(hashes), "fixed_presets": presets, "runs": rows}
    if args.zip:
        report["package"] = verify_zip(args.zip, hashes)
    (args.output / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("runtime combinations=39 crest corners=36 Onyx gap=0 overlap=0 art hashes=660 preset hashes=3")
    if args.zip:
        print("ZIP paths=660 hash mismatches=0 composition=identical preset mismatches=0")
    print("final PNGs=20 game_observed=False registration_overridden=False")


if __name__ == "__main__":
    main()
