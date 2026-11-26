"""Extract physical-pixel HUD geometry by executing the preset and composition Lua."""

import argparse
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import subprocess
import sys

from lupa import lua51
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
OUTPUT = Path(__file__).resolve().parents[1]
ADDONS = ROOT / "Collection" / "AddOns"
PRESET_DIR = ADDONS / "!DevilForever_Core" / "Presets"
PRESETS = ("fhd", "qhd", "uhd")
PANEL_ORDER = ("chat1", "chat2", "action", "minimap", "chat3")
COLOURS = {"background": (19, 22, 27, 255), "panel": (30, 34, 40, 255),
           "border": (145, 151, 160, 255), "text": (236, 238, 242, 255),
           "muted": (176, 183, 194, 255), "current": (245, 183, 94, 255),
           "contact": (132, 219, 183, 255)}


def plain(value):
    if not hasattr(value, "items"):
        return value
    keys = list(value.keys())
    if keys and all(isinstance(key, int) for key in keys):
        return [plain(value[key]) for key in sorted(keys)]
    return {key: plain(item) for key, item in value.items()}


def execute(lua, path, *args):
    source = path.read_text(encoding="utf-8-sig")
    fn = lua.eval("loadstring")(source, "@" + path.name)
    if isinstance(fn, tuple):
        raise RuntimeError(fn[1])
    return fn(*args)


def preset_definition(name, insets=(0, 0, 0, 0)):
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute("""
      TEST_w, TEST_h = 45, 45
      TEST_l, TEST_r, TEST_t, TEST_b = 0, 0, 0, 0
      UIParent = {GetEffectiveScale=function() return 1 end, GetHeight=function() return 768 end}
      PixelUtil = {GetPixelToUIUnitFactor=function() return 1 end}
      ActionButton1 = {GetSize=function() return TEST_w,TEST_h end,
        GetHitRectInsets=function() return TEST_l,TEST_r,TEST_t,TEST_b end}
      ChatFontNormal = {GetFont=function() return 'font',14 end}
      DevilForever_Core = {Presets = {Register=function(_,def) TEST_def=def end}, Log=function() end}
      function DevilForever_Core.CopyTable(t)
        if type(t)~='table' then return t end
        local result={} for k,v in pairs(t) do result[k]=DevilForever_Core.CopyTable(v) end return result
      end
    """)
    g = lua.globals()
    g.TEST_l, g.TEST_r, g.TEST_t, g.TEST_b = insets
    execute(lua, PRESET_DIR / (name + ".lua"))
    return plain(g.TEST_def)


def composition_harness():
    path = ROOT / "Collection" / "tests" / "composition" / "parts.py"
    spec = importlib.util.spec_from_file_location("hud_parts_harness", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def onyx_skin():
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute("""
      TEST_skins={}
      function LibStub() return {AddSkin=function(_,name,skin) TEST_skins[name]=skin end} end
      TEST_core={Locale=setmetatable({},{__index=function(_,key) return key end})}
    """)
    execute(lua, ADDONS / "Masque_Onyx" / "Skins.lua", "Masque_Onyx", lua.globals().TEST_core)
    return plain(lua.globals().TEST_skins["Onyx"])


def alpha_bounds():
    path = ADDONS / "Masque_Onyx" / "Textures" / "Base" / "Frame.tga"
    with Image.open(path) as image:
        alpha = image.convert("RGBA").getchannel("A")
        bounds = {str(level): list(alpha.point(lambda value: 255 if value >= level else 0).getbbox())
                  for level in (1, 32, 96, 128, 196, 240)}
        size = list(image.size)
    return {"path": path.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "canvas": size, "alpha_bbox_half_open": bounds}


def masque_normal_size(normal):
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute("TEST_core={HasSecrets=function() return false end}")
    core = lua.globals().TEST_core
    execute(lua, ADDONS / "Masque/Skins/Defaults.lua", "Masque", core)
    execute(lua, ADDONS / "Masque/Core/Core.lua", "Masque", core)
    lua.execute("TEST_button={GetSize=function() return 45,45 end}")
    button = lua.globals().TEST_button
    config = core.GetMasqueConfig(button)
    config.UpdateFrameSize(config)
    config.UpdateScale(config, button, 1)
    width, height = config.GetScaleSize(config, normal["Width"], normal["Height"])
    return {"base_size": core.SKIN_BASE.Size, "point": core.SKIN_BASE.Point,
            "relative_point": core.SKIN_BASE.RelPoint, "native_normal_size": [width, height]}


def dominos_bar(frame, insets=(0, 0, 0, 0)):
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute("""
      TEST_addon={Frame={contextMenu={Extend=function() return {} end}}}
      function TEST_addon:CreateClass()
        return {Extend=function() end,proto={Layout=function() end}}
      end
      function Clamp(v,low,high) return math.min(high,math.max(low,v)) end
    """)
    execute(lua, ADDONS / "Dominos" / "core" / "buttonBar.lua", "Dominos", lua.globals().TEST_addon)
    g = lua.globals()
    g.TEST_l, g.TEST_r, g.TEST_t, g.TEST_b = insets
    lua.globals().TEST_sets = lua.table_from(frame, recursive=True)
    lua.execute("""
      local class=TEST_addon.ButtonBar
      TEST_bar=setmetatable({sets=TEST_sets,buttons={}},{__index=class})
      function TEST_bar:NumButtons() return 12 end
      function TEST_bar:GetPadding() return self.sets.padW or 0,self.sets.padH or 0 end
      function TEST_bar:TrySetSize(w,h) self.width,self.height=w,h end
      for i=1,12 do
        local b={}
        function b:GetSize() return 45,45 end
        function b:GetHitRectInsets() return TEST_l or 0,TEST_r or 0,TEST_t or 0,TEST_b or 0 end
        function b:ClearAllPoints() end
        function b:SetParent() end
        function b:SetPoint(_,x,y) self.x,self.y=x,y end
        TEST_bar.buttons[i]=b
      end
      TEST_bar:Layout()
    """)
    bar = lua.globals().TEST_bar
    return {"width": bar.width, "height": bar.height,
            "buttons": [{"x": bar.buttons[i].x, "y": bar.buttons[i].y} for i in range(1, 13)]}


def rect(x1, y1, x2, y2):
    return [round(value, 9) for value in (x1, y1, x2, y2)]


def panel_rect(item):
    p, s = item["position"], item["size"]
    return rect(p["x"], -p["y"], p["x"] + s["width"], -p["y"] + s["height"])


def source_receipts():
    paths = [PRESET_DIR / (name + ".lua") for name in PRESETS]
    paths += [ADDONS / "DevilForever_Appearance" / "Composition.lua", ADDONS / "Dominos/core/buttonBar.lua",
              ADDONS / "Masque_Onyx/Skins.lua", ADDONS / "Masque/Core/Core.lua",
              ADDONS / "Masque/Core/Regions/Normal.lua", ADDONS / "Masque/Core/Utility.lua",
              ADDONS / "Masque/Skins/Defaults.lua"]
    paths += [ROOT / "Collection/tests/composition/parts.py", ROOT / "Collection/tools/hud_parts.py"]
    return {path.relative_to(ROOT).as_posix(): {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                                               "lines": len(path.read_text(encoding="utf-8-sig").splitlines())}
            for path in paths}


def current_revision():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()


def geometry():
    harness = composition_harness()
    skin, alpha = onyx_skin(), alpha_bounds()
    normal = skin["Normal"]
    masque = masque_normal_size(normal)
    bbox, canvas = alpha["alpha_bbox_half_open"]["1"], alpha["canvas"]
    coverage = masque["native_normal_size"][0] / 45 * (bbox[2] - bbox[0]) / canvas[0]
    result = {"schema": "devil-forever-hud-geometry/1", "coordinate_system": "physical pixels, top-left origin, half-open rectangles",
              "source_commit": current_revision(), "sources": source_receipts(),
              "source_dirty_paths": subprocess.check_output(["git", "status", "--porcelain=v1", "--", "Collection"],
                                                             cwd=ROOT, text=True).splitlines(),
              "execution": "preset Lua registration + Dominos ButtonBar:Layout + Composition Lua through existing parts.py harness",
              "fixture": {"native_button_size": [45, 45], "native_hit_rect_insets": [0, 0, 0, 0],
                          "ui_effective_scale": 1, "pixel_to_ui_unit_factor": 1, "game_observed": False},
              "onyx": {"normal_size_units": [normal["Width"], normal["Height"]], "masque_runtime": masque,
                       "normal_alpha": alpha, "coverage": coverage, "default_skin_id": "Onyx"}, "presets": {}}
    for name in PRESETS:
        definition = preset_definition(name)
        items = {key.removeprefix("appearance."): value for key, value in definition["edits"].items()
                 if key.startswith("appearance.")}
        lua = harness.session()
        harness.ship(lua, "devil", name, harness.part_names(lua))
        harness.apply(lua, "devil", name)
        comp = lua.globals().DevilForever_Composition
        plan, sizes = plain(comp.partsPlan), plain(comp.parts.sizes[name])
        for key, item in items.items():
            parsed = harness.GEOMETRY[name]["items"][key]
            assert panel_rect(item) == rect(parsed["x"], -parsed["y"], parsed["x"] + parsed["width"],
                                           -parsed["y"] + parsed["height"]), (name, key)
        panels = {}
        for key in PANEL_ORDER:
            x1, y1, x2, y2 = panel_rect(items[key])
            border = sizes["border"]
            panels[key] = {"outer": rect(x1, y1, x2, y2), "inner": rect(x1 + border, y1 + border, x2 - border, y2 - border)}
        frames = next(f["values"]["frames"] for f in definition["fragments"] if f["folder"] == "Dominos")
        bars = []
        for index in range(1, 4):
            frame = frames[index]
            layout = dominos_bar(frame)
            eff = frame["scale"]
            x, y = frame["x"] * eff, -frame["y"] * eff
            button_side = 45 * eff
            pad = (button_side - button_side * coverage) / 2
            buttons = []
            for point in layout["buttons"]:
                left, top = x + point["x"] * eff, y - point["y"] * eff
                buttons.append({"full_button": rect(left, top, left + button_side, top + button_side),
                                "onyx_alpha": rect(left + pad, top + pad, left + button_side - pad, top + button_side - pad)})
            bars.append({"id": index, "hit_rect_frame": rect(x, y, x + layout["width"] * eff, y + layout["height"] * eff),
                         "buttons": buttons, "onyx_alpha_union": rect(buttons[0]["onyx_alpha"][0], buttons[0]["onyx_alpha"][1],
                                                                       buttons[-1]["onyx_alpha"][2], buttons[-1]["onyx_alpha"][3])})
        surround = plain(comp.surroundPlan)
        union = rect(bars[0]["onyx_alpha_union"][0], bars[0]["onyx_alpha_union"][1],
                     bars[-1]["onyx_alpha_union"][2], bars[-1]["onyx_alpha_union"][3])
        desired = rect(union[0] - sizes["border"], union[1] - sizes["border"],
                       union[2] + sizes["border"], union[3] + sizes["border"])
        current = surround["groups"][0]["outer"]
        current_outer = rect(current["x1"], current["y1"], current["x2"], current["y2"])
        current_inner = rect(current["x1"] + sizes["border"], current["y1"] + sizes["border"],
                             current["x2"] - sizes["border"], current["y2"] - sizes["border"])
        inset_variant = preset_definition(name, (4, 4, 4, 4))
        variant_frames = next(f["values"]["frames"] for f in inset_variant["fragments"] if f["folder"] == "Dominos")
        variant = variant_frames[1]
        layout = dominos_bar(variant, (4, 4, 4, 4))
        eff = variant["scale"]
        variant_x, variant_y = variant["x"] * eff, -variant["y"] * eff
        variant_frame = rect(variant_x, variant_y, variant_x + layout["width"] * eff,
                             variant_y + layout["height"] * eff)
        first_button = layout["buttons"][0]
        pad = (45 * eff) * (1 - coverage) / 2
        variant_alpha_left = variant_x + first_button["x"] * eff + pad
        assert abs(variant_alpha_left - union[0]) < 1e-7
        variant_bars = []
        for index in range(1, 4):
            frame = variant_frames[index]
            layout = dominos_bar(frame, (4, 4, 4, 4))
            x, y = frame["x"] * eff, -frame["y"] * eff
            variant_bars.append({"x1": x, "y1": y, "x2": x + layout["width"] * eff,
                                 "y2": y + layout["height"] * eff})
        variant_lua = harness.session()
        harness.ship(variant_lua, "devil", name, harness.part_names(variant_lua))
        harness.apply(variant_lua, "devil", name, bars=variant_bars)
        variant_outer = plain(variant_lua.globals().DevilForever_Composition.surroundPlan.groups[1].outer)
        variant_gap_left = union[0] - (variant_outer["x1"] + sizes["border"])
        for index, bar in enumerate(bars):
            assert all(abs(a - b) < 1e-7 for a, b in zip(bar["hit_rect_frame"],
                       (harness.GEOMETRY[name]["bars"][index][key] for key in ("x1", "y1", "x2", "y2"))))
        result["presets"][name] = {"screen": definition["screen"], "border": sizes["border"], "part_sizes": sizes,
                                     "panels": panels, "ribbon": panel_rect(items["ribbon"]),
                                     "status": panel_rect(items["status"]), "upper": panel_rect(items["upper"]),
                                     "aux": panel_rect(items["aux"]), "joints": plan["joints"],
                                     "surface_bounds": plan["bounds"], "composition_placements": plain(comp.partsPlan.placements),
                                     "bars": bars, "onyx_alpha_union": union,
                                     "synthetic_inset_comparison": {"native_hit_rect_insets": [4, 4, 4, 4],
                                         "game_observed": False, "bar1_hit_rect_frame": variant_frame,
                                         "bar1_onyx_alpha_left": round(variant_alpha_left, 9),
                                         "current_surround_gap_left": round(variant_gap_left, 9),
                                         "negative_gap_means_skin_overlap": True},
                                     "current_harness_surround_outer": current_outer, "current_harness_surround_inner": current_inner,
                                     "current_harness_gap_from_onyx": [round(union[0] - current_inner[0], 9),
                                                                      round(union[1] - current_inner[1], 9),
                                                                      round(current_inner[2] - union[2], 9),
                                                                      round(current_inner[3] - union[3], 9)],
                                     "desired_surround_outer": desired, "desired_surround_inner": union}
    return result


def font(size):
    path = Path("C:/Windows/Fonts/malgun.ttf")
    if path.is_file():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default(size=size)


def fill_rect(image, bounds, colour):
    x1, y1, x2, y2 = (round(value) for value in bounds)
    if x2 > x1 and y2 > y1:
        ImageDraw.Draw(image).rectangle((x1, y1, x2 - 1, y2 - 1), fill=colour)


def ring(image, outer, inner, colour):
    x1, y1, x2, y2 = outer
    left, top, right, bottom = inner
    for bounds in ((x1, y1, x2, top), (x1, bottom, x2, y2),
                   (x1, top, left, bottom), (right, top, x2, bottom)):
        fill_rect(image, bounds, colour)


def label(image, position, text, size=18, colour=None):
    ImageDraw.Draw(image).text(position, text, font=font(size), fill=colour or COLOURS["text"])


def draw_onyx(image, values, baseline):
    path = ROOT / baseline["onyx"]["normal_alpha"]["path"]
    bbox = baseline["onyx"]["normal_alpha"]["alpha_bbox_half_open"]["1"]
    with Image.open(path) as raw:
        source = raw.convert("RGBA").crop(bbox)
    for bar in values["bars"]:
        for button in bar["buttons"]:
            x1, y1, x2, y2 = button["onyx_alpha"]
            width, height = round(x2 - x1), round(y2 - y1)
            assert width == height and source.width == source.height
            fill_rect(image, (x1, y1, x2, y2), (61, 65, 73, 255))
            art = source.resize((width, height), Image.Resampling.LANCZOS)
            image.alpha_composite(art, (round(x1), round(y1)))


def layout_image(name, baseline):
    values = baseline["presets"][name]
    width, height = values["screen"]
    image = Image.new("RGBA", (width, height), COLOURS["background"])
    size = {"fhd": 18, "qhd": 24, "uhd": 36}[name]
    bounds = values["surface_bounds"]
    fill_rect(image, (0, bounds["top"], width, bounds["split"]), (25, 28, 34, 255))
    fill_rect(image, (0, bounds["split"], width, bounds["bottom"]), (46, 50, 58, 255))
    for key, panel in values["panels"].items():
        fill_rect(image, panel["outer"], COLOURS["border"])
        fill_rect(image, panel["inner"], COLOURS["panel"])
        x1, y1, x2, y2 = panel["inner"]
        display = {"chat1": "대화 1", "chat2": "대화 2", "chat3": "대화 3",
                   "action": "행동 칸", "minimap": "미니맵"}[key]
        label(image, (x1 + size, y1 + size), display, size)
        label(image, (x1 + size, y1 + size * 3), "%d × %d px" % (x2 - x1, y2 - y1),
              size, COLOURS["muted"])
    fill_rect(image, values["ribbon"], (109, 116, 128, 255))
    fill_rect(image, values["status"], (60, 67, 79, 255))
    label(image, (size, values["status"][1]), "상태띠", max(12, size - 4))
    ring(image, values["desired_surround_outer"], values["desired_surround_inner"], COLOURS["contact"])
    current = values["current_harness_surround_outer"]
    ImageDraw.Draw(image).rectangle((current[0], current[1], current[2] - 1, current[3] - 1),
                                    outline=COLOURS["current"], width=1)
    draw_onyx(image, values, baseline)
    label(image, (size * 2, size * 2), "%s · %d × %d · 배치 시뮬레이션" % (name.upper(), width, height), size * 2)
    label(image, (size * 2, size * 5), "게임 갈무리 아님 · 고정 좌표와 실제 Onyx 파일을 합성", size)
    label(image, (size * 2, size * 7), "초록 테두리  맞댐 0 px     주황 외곽선  기존 틀 3 px 간격", size)
    label(image, (size * 2, size * 9), "원본 " + baseline["source_commit"][:8] + " · 칸 테두리 %d px" % values["border"], size)
    return image


def contact_image(name, baseline):
    values = baseline["presets"][name]
    x1, y1, _x2, y2 = values["onyx_alpha_union"]
    side, margin, zoom = round(y2 - y1), values["border"] + 8, 4
    crop = (round(x1 - margin), round(y1 - margin), round(x1 + side + margin), round(y2 + margin))
    crop_side = side + 2 * margin
    cell_width, cell_height = crop_side * zoom + 24, crop_side * zoom + 98
    output = Image.new("RGBA", (cell_width * 4, cell_height), COLOURS["background"])
    union = values["onyx_alpha_union"]
    current = values["current_harness_surround_inner"]
    zero_gap = [current[0] + 2, current[1] + 2, current[2] - 2, current[3] - 2]
    inset_gap = values["synthetic_inset_comparison"]["current_surround_gap_left"]
    synthetic = [union[0] - inset_gap, union[1] - inset_gap, union[2] + inset_gap, union[3] + inset_gap]
    cases = (("기존 프레임 + gap 2", "3 px 간격", current),
             ("gap만 0으로 변경", "1 px 간격", zero_gap),
             ("Onyx 바깥선 맞댐", "0 px 간격", union),
             ("합성 inset 4 · 기존 코드", "%d px 겹침" % -inset_gap, synthetic))
    for index, (title, detail, inner) in enumerate(cases):
        canvas = Image.new("RGBA", tuple(values["screen"]), COLOURS["background"])
        outer = [inner[0] - values["border"], inner[1] - values["border"],
                 inner[2] + values["border"], inner[3] + values["border"]]
        draw_onyx(canvas, values, baseline)
        ring(canvas, outer, inner, COLOURS["contact"] if index == 2 else COLOURS["current"])
        tile = canvas.crop(crop).resize((crop_side * zoom, crop_side * zoom), Image.Resampling.NEAREST)
        output.alpha_composite(tile, (cell_width * index + 12, 74))
        label(output, (cell_width * index + 12, 10), title, 18)
        label(output, (cell_width * index + 12, 40), detail + " · 픽셀 4배 확대", 16)
    return output


def compose_tga_parts(theme, name, parts_root=None):
    """Return current Composition output from the actual installed TGA part set."""
    harness = composition_harness()
    folder = (Path(parts_root) if parts_root else ADDONS / "DevilForever_Appearance") / "Themes" / theme / "Parts" / name
    lua = harness.session()
    required = harness.part_names(lua, optional=False)
    missing = [part for part in required if not (folder / (part + ".tga")).is_file()]
    if missing:
        raise ValueError("incomplete part set %s/%s: %s" % (theme, name, ", ".join(missing)))
    names = [part for part in harness.part_names(lua) if (folder / (part + ".tga")).is_file()]
    harness.ship(lua, theme, name, names)
    harness.apply(lua, theme, name)
    image = Image.new("RGBA", harness.GEOMETRY[name]["screen"], COLOURS["background"])
    placed = harness.visible_parts(lua)
    ranks = {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2}
    for placement in sorted(placed, key=lambda item: (item["frame"] == "DevilForever_CompositionSurround",
                                                    ranks[item["layer"]], item["sublevel"])):
        art = Image.open(folder / (placement["part"] + ".tga")).convert("RGBA")
        piece = art.crop((0, 0, round(placement["width"]), round(placement["height"])))
        image.alpha_composite(piece, (round(placement["x"]), round(placement["y"])))
    if not placed:
        raise ValueError("Composition produced no part placements for %s/%s" % (theme, name))
    return image


def old_surface_image(name, baseline, theme="devil"):
    harness = composition_harness()
    lua = harness.session()
    harness.apply(lua, theme, name)
    plan = plain(lua.globals().DevilForever_Composition.GetPlan(lua.globals().DevilForever_Composition))
    image = Image.new("RGBA", tuple(baseline["presets"][name]["screen"]), COLOURS["background"])
    for key in ("top", "deck"):
        surface = plan[key]
        path = ROOT / surface["texture"].replace("Interface\\AddOns\\", "Collection/AddOns/").replace("\\", "/")
        with Image.open(path) as raw:
            art = raw.convert("RGBA")
        for piece in surface.get("pieces", [surface]):
            u1, u2, v1, v2 = piece.get("coords", (0, 1, 0, 1))
            source = (u1 * art.width, v1 * art.height, u2 * art.width, v2 * art.height)
            dest_size = (round(piece["width"]), round(piece["height"]))
            tile = art.resize(dest_size, Image.Resampling.BICUBIC, box=source)
            image.alpha_composite(tile, (round(piece["x"]), round(piece["y"])))
    draw_onyx(image, baseline["presets"][name], baseline)
    return image


def horde_seam_evidence(baseline):
    rows, findings = [], []
    for name, values in baseline["presets"].items():
        old = old_surface_image(name, baseline, "horde")
        fixed = layout_image(name, baseline)
        for entry in values["panels"].values():
            fill_rect(fixed, entry["inner"], COLOURS["panel"])
        centre = values["joints"][1]
        panel = values["panels"]["chat2"]["outer"]
        y = round((panel[1] + panel[3]) / 2)
        border = values["border"]
        samples = []
        for x in range(centre - border * 12, centre + border * 12):
            red, green, blue, _alpha = old.getpixel((x, y))
            samples.append((x, 0.299 * red + 0.587 * green + 0.114 * blue))
        values_by_x = dict(samples)
        ridges = [x for x, luminance in samples if luminance > 32]
        groups = []
        for x in ridges:
            if not groups or x - groups[-1][-1] > border * 3:
                groups.append([x])
            else:
                groups[-1].append(x)
        main = max(groups, key=lambda group: sum(values_by_x[x] for x in group))
        left, right = main[0], main[-1] + 1
        while values_by_x.get(left - 1, 0) > 22:
            left -= 1
        while values_by_x.get(right, 0) > 22:
            right += 1
        old_centre = (left + right) / 2
        crop = (centre - border * 8, y - border * 6, centre + border * 8, y + border * 6)
        old_crop = old.crop(crop)
        fixed_crop = fixed.crop(crop)
        for tile in (old_crop, fixed_crop):
            draw = ImageDraw.Draw(tile)
            x = centre - crop[0]
            for start in range(0, tile.height, 6):
                draw.line((x, start, x, min(start + 2, tile.height - 1)), fill=COLOURS["contact"])
        draw = ImageDraw.Draw(old_crop)
        draw.line((left - crop[0], y - crop[1], right - crop[0] - 1, y - crop[1]),
                  fill=COLOURS["current"], width=1)
        finding = {"preset": name, "y": y, "old_stroke": [left, right], "old_centre": old_centre,
                   "target_centre": centre, "offset": old_centre - centre,
                   "target_shared_width": border * 2 + 2, "single_border": border}
        findings.append(finding)
        row_height = old_crop.height * 2 + 92
        row = Image.new("RGBA", (1500, row_height), COLOURS["background"])
        label(row, (20, 12), name.upper() + " · 채팅2 ↔ 행동 칸", 24)
        label(row, (20, 48), "기존 중심 %.1f / 목표 %d / 차이 %+.1f px" % (old_centre, centre, old_centre - centre), 18)
        label(row, (20, 82), "y=%d 중앙행 스트로크 [%d,%d)" % (y, left, right), 18)
        label(row, (20, 116), "한쪽 변 %d px · 공유 막대 %d px" % (border, border * 2 + 2), 18)
        label(row, (450, 12), "기존 Horde 파일 · 2배 확대", 20)
        label(row, (960, 12), "확정 구획 · 2배 확대", 20)
        row.alpha_composite(old_crop.resize((old_crop.width * 2, old_crop.height * 2), Image.Resampling.NEAREST), (450, 54))
        row.alpha_composite(fixed_crop.resize((fixed_crop.width * 2, fixed_crop.height * 2), Image.Resampling.NEAREST), (960, 54))
        rows.append(row)
    image = Image.new("RGBA", (1500, sum(row.height for row in rows) + 76), COLOURS["background"])
    label(image, (20, 8), "호드 칸막이 위치와 두께 · 초록 점선은 확정 중심 · 게임 갈무리 아님", 24)
    offset = 64
    for row in rows:
        image.alpha_composite(row, (0, offset))
        offset += row.height
    return image, findings


def render(baseline, output, theme=None, parts_root=None):
    output.mkdir(parents=True, exist_ok=True)
    for name, values in baseline["presets"].items():
        if theme:
            image = compose_tga_parts(theme, name, parts_root)
            draw_onyx(image, values, baseline)
            label(image, (24, 24), "%s · %s · 실제 부품 합성 시뮬레이션" % (theme, name.upper()), 24)
            image.convert("RGB").save(output / (theme + "_" + name + ".png"))
            continue
        image = layout_image(name, baseline)
        assert image.size == tuple(values["screen"])
        image.convert("RGB").save(output / ("layout_" + name + ".png"))
        contact_image(name, baseline).convert("RGB").save(output / ("contact_" + name + ".png"))
        current = old_surface_image(name, baseline)
        top = round(values["surface_bounds"]["top"])
        comparison = Image.new("RGBA", (image.width, 2 * (image.height - top) + 100), COLOURS["background"])
        label(comparison, (24, 10), "기존 Devil 파일 · Composition:GetPlan · 축별 배율 재현", 22)
        comparison.alpha_composite(current.crop((0, top, image.width, image.height)), (0, 44))
        offset = image.height - top + 52
        label(comparison, (24, offset), "확정 칸 경계와 Onyx 맞댐 · 원배율 시뮬레이션", 22)
        comparison.alpha_composite(image.crop((0, top, image.width, image.height)), (0, offset + 40))
        comparison.convert("RGB").save(output / ("comparison_" + name + ".png"))
        print("render %s %dx%d current_gap=3 desired_gap=0 panels=5" % (name, image.width, image.height))
    if not theme:
        image, findings = horde_seam_evidence(baseline)
        image.convert("RGB").save(output / "horde_seam_comparison.png")
        for finding in findings:
            print("horde %(preset)s y=%(y)d stroke=%(old_stroke)s centre=%(old_centre)s target=%(target_centre)s offset=%(offset)+.1f shared_width=%(target_shared_width)d" % finding)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--geometry", type=Path, help="capture current-source geometry into this new JSON path")
    parser.add_argument("--output", type=Path, default=OUTPUT, help="PNG output folder")
    parser.add_argument("--theme", help="compose the complete real TGA part set for this theme")
    parser.add_argument("--parts-root", type=Path, help="candidate root containing Themes/<theme>/Parts/<preset>")
    args = parser.parse_args()
    if args.geometry:
        if args.geometry.exists():
            parser.error("geometry capture requires a new output path")
        data = geometry()
        args.geometry.parent.mkdir(parents=True, exist_ok=True)
        args.geometry.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print("geometry presets=3 direct_preset_vs_harness=PASS dominos_layout_vs_harness=PASS source=" + data["source_commit"])
        return 0
    baseline = json.loads((OUTPUT / "geometry.json").read_text(encoding="utf-8"))
    render(baseline, args.output, args.theme, args.parts_root)
    return 0


if __name__ == "__main__":
    sys.exit(main())
