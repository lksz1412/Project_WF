"""Extract physical-pixel HUD geometry by executing the preset and composition Lua."""

import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import sys

from lupa import lua51
from PIL import Image

ROOT = Path(__file__).resolve().parents[4]
OUTPUT = Path(__file__).resolve().parents[1]
ADDONS = ROOT / "Collection" / "AddOns"
PRESET_DIR = ADDONS / "!DevilForever_Core" / "Presets"
PRESETS = ("fhd", "qhd", "uhd")
PANEL_ORDER = ("chat1", "chat2", "action", "minimap", "chat3")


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


def geometry():
    harness = composition_harness()
    skin, alpha = onyx_skin(), alpha_bounds()
    normal = skin["Normal"]
    masque = masque_normal_size(normal)
    bbox, canvas = alpha["alpha_bbox_half_open"]["1"], alpha["canvas"]
    coverage = masque["native_normal_size"][0] / 45 * (bbox[2] - bbox[0]) / canvas[0]
    result = {"schema": "devil-forever-hud-geometry/1", "coordinate_system": "physical pixels, top-left origin, half-open rectangles",
              "source_commit": "ff6d38d5d572a93109ccde8a6408e764b25b8d63", "sources": source_receipts(),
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--geometry", type=Path, default=OUTPUT / "geometry.json")
    args = parser.parse_args()
    data = geometry()
    args.geometry.parent.mkdir(parents=True, exist_ok=True)
    args.geometry.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("geometry presets=3 direct_preset_vs_harness=PASS dominos_layout_vs_harness=PASS")
    print("Onyx normal alpha bbox=%s coverage=%.12f" % (data["onyx"]["normal_alpha"]["alpha_bbox_half_open"]["1"], data["onyx"]["coverage"]))
    for name, values in data["presets"].items():
        print("%s joints=%s desired_inner=%s current_gap=%s" % (name, values["joints"], values["desired_surround_inner"], values["current_harness_gap_from_onyx"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
