"""HUD composition from parts (DevilForever_Appearance/Composition.lua) and its development tool.

Usage:  python -I Collection/tests/composition/parts.py [--preview DIR]

Composition.lua runs in a Lua 5.1 runtime (lupa). Every method call on the frames and textures it
creates is written to a call log (object number, method, arguments), so two runs can be compared
call for call. Layout edits are the appearance.* values of Presets/<fhd|qhd|uhd>.lua; Dominos bars
1-3 are stand-ins whose rectangles follow the bar geometry of the same preset file (12 buttons,
Onyx coverage), seen through a root and a bar with different effective scales. The part files
themselves are never read by the code. Cases use an empty registration table unless they explicitly
exercise the shipped production registration.
Placeholder parts from Collection/tools/hud_parts.py are written to a temporary folder only.
--preview DIR also writes one PNG per preset assembled from placeholder parts at the planned
places (a look without the game). This does not emulate the game client.
"""

import argparse
import math
import os
import re
import sys
import tempfile
import traceback

try:
    import lupa
    from lupa import lua51
except ImportError as exc:  # pragma: no cover - environment check
    sys.stderr.write("lupa with Lua 5.1 is required (pip install lupa): %s\n" % exc)
    sys.exit(2)

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
FOLDER = os.path.join(REPO, "Collection", "AddOns", "DevilForever_Appearance")
COMPOSITION = os.path.join(FOLDER, "Composition.lua")
PRESET_DIR = os.path.join(REPO, "Collection", "AddOns", "!DevilForever_Core", "Presets")
sys.path.insert(0, os.path.join(REPO, "Collection", "tools"))
import hud_parts  # noqa: E402

THEMES = hud_parts.THEMES
PRESETS = hud_parts.PRESETS
ONYX_COVERAGE = (40 / 36) * (112 / 128)
ROOT_SCALE, BAR_SCALE = 0.5, 0.6


def preset_geometry(preset):
    """appearance.* rectangles, screen size and Dominos bar 1-3 rectangles (root pixels) of a preset file."""
    with open(os.path.join(PRESET_DIR, preset + ".lua"), encoding="utf-8") as fh:
        text = fh.read()
    width, height = (int(v) for v in re.search(r'\["screen"\] = \{(\d+), (\d+)\}', text).groups())
    items = {}
    for match in re.finditer(r'\["appearance\.(\w+)"\] = \{(.*?)\n    \},', text, re.S):
        body = match.group(2)

        def number(key):
            return float(re.search(r'\["%s"\] = (-?[\d.]+)' % key, body).group(1))
        items[match.group(1)] = {"x": number("x"), "y": number("y"), "width": number("width"), "height": number("height")}
    pixels = int(re.search(r"local pixels = (\d+)", text).group(1))
    button = pixels / ONYX_COVERAGE
    bars, visible = [], []
    for index, x, y in re.findall(r'\[(\d)\] = \{point = "TOPLEFT", relPoint = "TOPLEFT", x = (\d+) / effective \+ shiftX, '
                                  r'y = -(\d+) / effective', text):
        if index in "123":
            left, top = int(x) - (button - pixels) / 2, int(y) - (button - pixels) / 2
            bars.append({"x1": left, "y1": top, "x2": left + button + 11 * (pixels + 2), "y2": top + button})
            visible.append({"x1": int(x), "y1": int(y), "x2": int(x) + pixels + 11 * (pixels + 2), "y2": int(y) + pixels})
    return {"screen": (width, height), "items": items, "bars": bars, "pixels": pixels, "visible": visible}


GEOMETRY = {preset: preset_geometry(preset) for preset in PRESETS}

STUBS = r"""
TEST_log, TEST_fail, TEST_known, TEST_objects = {}, {}, {}, {}
TEST_combat = false
TEST_timers = {}
C_Timer = {After = function(delay, fn) TEST_timers[#TEST_timers + 1] = fn end}
function TEST_flushTimers()
  local queued = TEST_timers
  TEST_timers = {}
  for _, fn in ipairs(queued) do fn() end
end
local function fmt(value)
  local kind = type(value)
  if kind == "number" then return string.format("%.6g", value) end
  if kind == "table" then return value.id and ("#" .. value.id) or "{}" end
  return tostring(value)
end
local function record(self, name, ...)
  local parts = {tostring(self.id), name}
  for index = 1, select("#", ...) do parts[#parts + 1] = fmt((select(index, ...))) end
  TEST_log[#TEST_log + 1] = table.concat(parts, "|")
end
local Obj = {}
local methods = {}
-- Capitalised keys are widget methods (logged); other keys are plain fields (nil until set).
Obj.__index = function(_, key)
  if methods[key] then return methods[key] end
  if type(key) ~= "string" or not key:match("^%u") then return nil end
  return function(self, ...) record(self, key, ...) end
end
local function new(kind, parent, layer, sublevel)
  local o = setmetatable({id = #TEST_objects + 1, kind = kind, parent = parent, layer = layer, sublevel = sublevel}, Obj)
  TEST_objects[o.id] = o
  return o
end
function methods:CreateTexture(name, layer, template, sublevel)
  record(self, "CreateTexture", name, layer, template, sublevel)
  return new("texture", self, layer, sublevel)
end
function methods:SetPoint(point, relative, relativePoint, x, y)
  record(self, "SetPoint", point, relative, relativePoint, x, y)
  self.anchor, self.x, self.y = relative, x, y
end
function methods:SetSize(width, height) record(self, "SetSize", width, height); self.width, self.height = width, height end
function methods:SetTexCoord(...) record(self, "SetTexCoord", ...); self.coords = {...} end
function methods:SetTexture(path)
  record(self, "SetTexture", path)
  if TEST_fail[path] then return false end
  self.path = path
  return true
end
function methods:Show() record(self, "Show"); self.shown = true end
function methods:Hide() record(self, "Hide"); self.shown = false end
function methods:SetDrawLayer(layer, sublevel) record(self, "SetDrawLayer", layer, sublevel); self.layer, self.sublevel = layer, sublevel end
function methods:SetFrameStrata(strata) record(self, "SetFrameStrata", strata); self.strata = strata end
function methods:SetFrameLevel(level) record(self, "SetFrameLevel", level); self.level = level end
function methods:EnableMouse(enable) record(self, "EnableMouse", enable); self.mouse = enable end
function CreateFrame(kind, name, parent)
  local o = new("frame", parent)
  o.name = name
  TEST_log[#TEST_log + 1] = "CreateFrame|" .. tostring(kind) .. "|" .. tostring(name) .. "|" .. fmt(parent) .. "|#" .. o.id
  return o
end
function InCombatLockdown() return TEST_combat end
C_UIFileAsset = {IsKnownFile = function(path) return TEST_known[path] == true end}
function hooksecurefunc(target, name, hook)
  local original = target[name]
  target[name] = function(...)
    local results = {original(...)}
    hook(...)
    return unpack(results)
  end
end
TEST_preset, TEST_theme, TEST_items = "fhd", "devil", {}
local nop = function() end
DevilForever_Core = {
  Presets = {GetActive = function() return TEST_preset end},
  Theme = {GetSet = function() return TEST_theme end, ListTokens = function() return {} end, GetFromSet = nop, RegisterSet = nop},
  Edit = {GetEdits = function(_, key) return TEST_edits and TEST_edits[key] or {} end,
          Get = function(_, key)
            local item = TEST_items[TEST_preset][key:match("%.(.*)")]
            if not item then return {} end
            return {position = {relativeTo = "DevilForever_AppearanceRoot", point = "TOPLEFT", relativePoint = "TOPLEFT",
                                x = item.x, y = item.y}, size = {width = item.width, height = item.height}}
          end},
}
TEST_frames = setmetatable({}, {__index = function(t, k)
  local f = new("panel"); f.fill = new("fill"); rawset(t, k, f); return f end})

-- Root: one unit is one physical pixel; Dominos bars report rectangles in their own scale.
TEST_rootScale, TEST_barScale = %ROOT%, %BAR%
function TEST_makeRoot(height)
  local root = new("root")
  root.GetLeft = function() return 0 end
  root.GetTop = function() return height end
  root.GetEffectiveScale = function() return TEST_rootScale end
  TEST_root = root
  return root
end
local Bar = {}
Bar.__index = Bar
function Bar:GetLeft() return self.x1 * TEST_rootScale / TEST_barScale end
function Bar:GetRight() return self.x2 * TEST_rootScale / TEST_barScale end
function Bar:GetTop() return (TEST_root:GetTop() - self.y1) * TEST_rootScale / TEST_barScale end
function Bar:GetBottom() return (TEST_root:GetTop() - self.y2) * TEST_rootScale / TEST_barScale end
function Bar:GetEffectiveScale() return TEST_barScale end
function Bar:IsShown() return self.visible end
function Bar:GetFrameStrata() return self.strata end
function Bar:GetFrameLevel() return self.level end
function Bar:GetChildren() return unpack(self.children) end
for _, name in ipairs({"Layout", "RestorePosition", "SavePosition", "SetFrameScale", "UpdateDisplayLayer",
    "UpdateDisplayLevel", "ShowFrame", "HideFrame"}) do Bar[name] = function(self) self.calls = (self.calls or 0) + 1 end end
-- Dominos drag end: StopMovingOrSizing, then Stick -> (StickToFrame/Grid/Edge or free) -> SaveRelativePosition -> SavePosition.
function Bar:StopMovingOrSizing() end
function Bar:UpdateWatched() end
function Bar:SaveRelativePosition() self:SavePosition("TOPLEFT", "TOPLEFT", self.x1, -self.y1) end
function Bar:Stick() self:SaveRelativePosition(); return false end
function Bar:HookScript(event, fn)
  self.scripts = self.scripts or {}
  self.scripts[event] = fn
end
local function child(level, children)
  return setmetatable({level = level, children = children or {}}, Bar)
end
function TEST_makeBar(name, x1, y1, x2, y2, strata, buttonLevel, skinLevel)
  local buttons = {}
  for index = 1, 12 do buttons[index] = child(buttonLevel, {child(skinLevel), child(buttonLevel + 1)}) end
  local bar = setmetatable({x1 = x1, y1 = y1, x2 = x2, y2 = y2, visible = true, strata = strata, level = 1,
    children = buttons, buttons = buttons}, Bar)
  _G[name] = bar
  return bar
end
TEST_callbacks = {}
function TEST_makeDominos()
  Dominos = {RegisterCallback = function(owner, event, fn) TEST_callbacks[event] = fn end}
end
function TEST_attachOnyx(bar, x1, y1, x2, y2, pixels, path, regionScale, pathAPI)
  local originX, originY = bar.x1, bar.y1
  for index, button in ipairs(bar.buttons) do
    button.visible = true
    local left = x1 + (index - 1) * (pixels + 2)
    local pad = pixels / 14
    local n = {path = path, crop = false, visible = true}
    local function scale() return regionScale or TEST_barScale end
    function n:GetLeft() return (left - pad + bar.x1 - originX) * TEST_rootScale / scale() end
    function n:GetRight() return (left + pixels + pad + bar.x1 - originX) * TEST_rootScale / scale() end
    function n:GetTop() return (TEST_root:GetTop() - y1 + pad - bar.y1 + originY) * TEST_rootScale / scale() end
    function n:GetBottom() return (TEST_root:GetTop() - y2 - pad - bar.y1 + originY) * TEST_rootScale / scale() end
    function n:IsShown() return self.visible end
    function n:GetTexture() return self.path end
    if pathAPI then function n:GetTextureFilePath() return self.path end end
    if regionScale then function n:GetEffectiveScale() return regionScale end end
    function n:GetTexCoord()
      if self.crop then return 0.1,0,0.1,1,1,0,1,1 end
      return 0,0,0,1,1,0,1,1
    end
    function n:SetTexture(path) self.path=path end
    function n:SetSize() end
    function n:SetPoint() end
    function n:SetTexCoord() end
    button.normal = n
  end
end
LibStub = function(name)
  if name == "Masque" and TEST_masque then return {GetNormal=function(_,button) return button.normal end} end
end

"""


def runtime(path=COMPOSITION):
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute(STUBS.replace("%ROOT%", repr(ROOT_SCALE)).replace("%BAR%", repr(BAR_SCALE)))
    g = lua.globals()
    for preset in PRESETS:
        table = lua.table()
        for key, item in GEOMETRY[preset]["items"].items():
            table[key] = lua.table_from(item)
        if g.TEST_items[preset] is None:
            g.TEST_items[preset] = table
    for name in ("Crests.lua", os.path.basename(path)):
        source = path if name != "Crests.lua" else os.path.join(FOLDER, "Crests.lua")
        with open(source, "rb") as fh:
            fn = g.loadstring(fh.read(), ("@" + name).encode())
        (fn[0] if isinstance(fn, tuple) else fn)("DevilForever_Appearance", lua.table())
    return lua


def shipped_paths():
    """Every prepared surface and crest the release ships, as client paths."""
    import build
    kept, _excluded = build.runtime_files("DevilForever_Appearance", FOLDER)
    return {"Interface\\AddOns\\DevilForever_Appearance\\" + rel.replace("/", "\\") for rel, _full in kept}


SHIPPED = shipped_paths()


def part_names(lua, optional=True):
    parts = lua.globals().DevilForever_Composition.parts
    names = [parts.required[i] for i in range(1, len(parts.required) + 1)]
    if optional:
        names += [parts.optional[i] for i in range(1, len(parts.optional) + 1)]
    return names


def ship(lua, theme, preset, names):
    """List part files for theme/preset in PARTS_SHIPPED and make the client know them."""
    g = lua.globals()
    parts = g.DevilForever_Composition.parts
    if parts.shipped[theme] is None:
        parts.shipped[theme] = lua.table()
    parts.shipped[theme][preset] = lua.table_from(names)
    for name in names:
        g.TEST_known[parts.Path(theme, preset, name)] = True


def session(path=COMPOSITION, known=None, registered=False):
    """A runtime with a root and the composition created; apply() places the Dominos bars of the preset."""
    lua = runtime(path)
    g = lua.globals()
    if not registered:
        lua.execute("for k in pairs(DevilForever_Composition.parts.shipped) do DevilForever_Composition.parts.shipped[k]=nil end")
    for item in (SHIPPED if known is None else known):
        g.TEST_known[item] = True
    lua.execute("TEST_makeRoot(0); DevilForever_Composition:Create(TEST_root)")
    return lua


def place_bars(lua, preset, dominos=True, strata="MEDIUM", bars=None):
    g = lua.globals()
    screen = GEOMETRY[preset]["screen"]
    lua.execute("TEST_root.GetTop = function() return %d end" % screen[1])
    for index in range(1, 4):
        g["DominosFrame%d" % index] = None
    if not dominos:
        g.Dominos = None
        return []
    lua.execute("TEST_makeDominos()")
    made = []
    for index, rect in enumerate(bars or GEOMETRY[preset]["bars"], start=1):
        made.append(g.TEST_makeBar("DominosFrame%d" % index, rect["x1"], rect["y1"], rect["x2"], rect["y2"], strata, 4, 7))
    return made


def apply(lua, theme, preset, dominos=True, strata="MEDIUM", bars=None):
    g = lua.globals()
    g.TEST_theme, g.TEST_preset = theme, preset
    place_bars(lua, preset, dominos, strata, bars)
    lua.execute("TEST_log = {}; DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    log = g.TEST_log
    return [log[i] for i in range(1, len(log) + 1)]



ONYX_PATH = "Interface\\AddOns\\Masque_Onyx\\Textures\\Base\\Frame"


def onyx_session(preset, insets=0, region_scale=None, path=ONYX_PATH, path_api=False):
    """Attach scaled anonymous Normal regions while keeping the visible preset rectangles fixed."""
    lua = session(registered=True)
    g = lua.globals()
    g.TEST_theme, g.TEST_preset, g.TEST_masque = "horde", preset, True
    base = GEOMETRY[preset]
    full_side = base["pixels"] / ONYX_COVERAGE
    inset_pixels = insets * full_side / 45
    frames = [{"x1": r["x1"] + inset_pixels, "y1": r["y1"] + inset_pixels,
               "x2": r["x2"] - inset_pixels, "y2": r["y2"] - inset_pixels} for r in base["bars"]]
    place_bars(lua, preset, bars=frames)
    for index, rect in enumerate(base["visible"], 1):
        g.TEST_attachOnyx(g["DominosFrame%d" % index], rect["x1"], rect["y1"], rect["x2"], rect["y2"],
                         base["pixels"], path, region_scale, path_api)
    lua.execute("TEST_log={}; DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    return lua

def visible_parts(lua, frame_name=None):
    """Shown part textures as dicts (part from the path, rectangle, coords, layer)."""
    g = lua.globals()
    result = []
    for index in range(1, len(g.TEST_objects) + 1):
        o = g.TEST_objects[index]
        if o.kind != "texture" or not o.shown or not o.path or "\\Parts\\" not in o.path:
            continue
        owner = o.parent
        if not owner.shown:
            continue
        if frame_name is not None and owner.name != frame_name:
            continue
        result.append({"part": o.path.rsplit("\\", 1)[1][:-4], "x": o.x, "y": -o.y, "width": o.width, "height": o.height,
                       "coords": [o.coords[i] for i in range(1, 5)], "anchor": o.anchor.kind, "frame": owner.name,
                       "layer": o.layer, "sublevel": o.sublevel})
    return result


def bar_rect(rect):
    return tuple(math.floor(v + 0.5) for v in (rect["x1"], rect["y1"], rect["x2"], rect["y2"]))


CASES = []


def case(fn):
    CASES.append(fn)
    return fn


def eq(actual, expected, what):
    if actual != expected:
        raise AssertionError("%s: expected %.300r, got %.300r" % (what, expected, actual))


@case
def part_table_matches_tool_and_preset_bounds():
    lua = runtime()
    parts = hud_parts.load_parts()
    table = hud_parts.spec(parts)
    sizes = lua.globals().DevilForever_Composition.parts.sizes
    for preset in PRESETS:
        items = GEOMETRY[preset]["items"]
        top = -items["aux"]["y"] - math.floor(items["aux"]["height"] / 4)
        split, bottom = -items["chat1"]["y"], -items["status"]["y"] + items["status"]["height"]
        eq((sizes[preset].band, sizes[preset].deck), (split - top, bottom - split), "%s band/deck heights = layout" % preset)
        for name, size in table[preset].items():
            for key in ("canvasWidth", "canvasHeight"):
                value = size[key]
                eq(value & (value - 1), 0, "%s %s %s power of two" % (preset, name, key))
            eq(size["width"] <= size["canvasWidth"] and size["height"] <= size["canvasHeight"], True, "%s %s fits" % (preset, name))


@case
def placeholders_pass_check_and_bad_art_is_caught():
    parts = hud_parts.load_parts()
    with tempfile.TemporaryDirectory() as out:
        written = hud_parts.write_placeholders(out, parts, themes=("horde",))
        eq(len(written), 3 * len(parts["required"] + parts["optional"]), "placeholder count")
        files, problems = hud_parts.check(out, parts, False)
        eq((files, problems), (len(written), []), "placeholders pass the art check")
        from PIL import Image
        folder = os.path.join(out, "Themes", "horde", "Parts", "uhd")
        size = hud_parts.spec(parts)["uhd"]["band_fill"]
        ramp = Image.new("RGBA", (size["canvasWidth"], size["canvasHeight"]), (0, 0, 0, 0))
        for x in range(size["width"]):
            for y in range(size["height"]):
                ramp.putpixel((x, y), (40 + x // 2, 40 + x // 2, 40 + x // 2, 255))
        with open(os.path.join(folder, "band_fill.tga"), "wb") as fh:
            fh.write(hud_parts.tga_bytes(ramp))
        os.replace(os.path.join(folder, "rivet.tga"), os.path.join(out, "rivet.moved"))
        _files, problems = hud_parts.check(out, parts, False)
        text = "\n".join(problems)
        eq(("repeat seam" in text, "lighting changes" in text, "missing required parts rivet" in text), (True, True, True),
           "seam, ramp and incomplete set reported")
    try:
        hud_parts.write_placeholders(os.path.join(FOLDER, "x"), parts)
        raise AssertionError("placeholders written inside AddOns")
    except SystemExit:
        pass


@case
def parts_keep_one_texel_per_pixel():
    for preset in PRESETS:
        lua = session()
        ship(lua, "horde", preset, part_names(lua))
        apply(lua, "horde", preset)
        table = hud_parts.spec(hud_parts.load_parts())[preset]
        placed = visible_parts(lua)
        eq(len(placed) > 0, True, "%s parts drawn" % preset)
        for p in placed:
            size = table[p["part"]]
            u1, u2, v1, v2 = p["coords"]
            eq((u1, v1), (0, 0), "%s %s starts at the canvas corner" % (preset, p["part"]))
            eq((round(p["width"] - (u2 - u1) * size["canvasWidth"], 9), round(p["height"] - (v2 - v1) * size["canvasHeight"], 9)),
               (0, 0), "%s %s one texel per pixel" % (preset, p["part"]))
            eq(p["width"] <= size["width"] and p["height"] <= size["height"], True, "%s %s inside the drawing" % (preset, p["part"]))
            eq(p["anchor"], "root", "%s %s placed on the root, not on a bar" % (preset, p["part"]))


@case
def strips_tile_the_length_without_gaps_or_overlap():
    for preset in PRESETS:
        lua = session()
        ship(lua, "orc", preset, part_names(lua))
        apply(lua, "orc", preset)
        sizes = lua.globals().DevilForever_Composition.parts.sizes[preset]
        width = GEOMETRY[preset]["screen"][0]
        placed = visible_parts(lua)
        for part in ("band_fill", "deck_fill"):
            pieces = sorted((p for p in placed if p["part"] == part), key=lambda p: p["x"])
            length = width - 2 * sizes.cap
            eq(len(pieces), math.ceil(length / sizes.fill), "%s %s copies" % (preset, part))
            edge = sizes.cap
            for p in pieces:
                eq(p["x"], edge, "%s %s contiguous" % (preset, part))
                edge += p["width"]
            eq(edge, width - sizes.cap, "%s %s ends at the right cap" % (preset, part))
        for part, axis in (("surround_edge_top", "x"), ("surround_edge_left", "y")):
            pieces = sorted((p for p in placed if p["part"] == part), key=lambda p: (p["x"], p["y"]))
            key, extent = ("x", "width") if axis == "x" else ("y", "height")
            for a, b in zip(pieces, pieces[1:]):
                eq(b[key], a[key] + a[extent], "%s %s contiguous" % (preset, part))


@case
def joints_and_rivets_sit_on_the_panel_boundaries():
    for preset in PRESETS:
        lua = session()
        ship(lua, "human", preset, part_names(lua))
        apply(lua, "human", preset)
        sizes = lua.globals().DevilForever_Composition.parts.sizes[preset]
        items = GEOMETRY[preset]["items"]
        order = sorted((items[k] for k in ("chat1", "chat2", "action", "minimap", "chat3")), key=lambda i: i["x"])
        centres = [(a["x"] + a["width"] + b["x"]) / 2 for a, b in zip(order, order[1:])]
        seams = sorted(items["seam%d" % i]["x"] + items["seam%d" % i]["width"] / 2 for i in range(1, 5))
        eq(centres, seams, "%s panel boundaries are the seam centres" % preset)
        placed = visible_parts(lua)
        joints = sorted(p["x"] + p["width"] / 2 for p in placed if p["part"] == "deck_joint")
        eq([abs(j - c) <= 0.5 for j, c in zip(joints, centres)], [True] * 4, "%s joints centred on boundaries" % preset)
        rivets = sorted((p["x"] + p["width"] / 2, p["y"]) for p in placed if p["part"] == "rivet")
        eq(len(rivets), 8, "%s two rivets per joint" % preset)
        eq(all(any(abs(x - c) <= 0.5 for c in centres) for x, _y in rivets), True, "%s rivets on joints" % preset)
        split = -items["chat1"]["y"]
        bottom = -items["status"]["y"] + items["status"]["height"]
        eq(all(split <= y and y + sizes.rivet <= bottom for _x, y in rivets), True, "%s rivets inside the deck" % preset)


@case
def orc_studs_center_on_horizontal_rail_intersections():
    for preset in PRESETS:
        lua = session()
        ship(lua, "orc", preset, part_names(lua))
        apply(lua, "orc", preset)
        placed = visible_parts(lua)
        sizes = lua.globals().DevilForever_Composition.parts.sizes[preset]
        chat = GEOMETRY[preset]["items"]["chat1"]
        upper = -chat["y"] + sizes.border / 2
        lower = -chat["y"] + chat["height"] - sizes.border / 2
        joints = [p["x"] + p["width"] / 2 for p in placed if p["part"] == "deck_joint"]
        studs = [(p["x"] + p["width"] / 2, p["y"] + p["height"] / 2)
                 for p in placed if p["part"] == "rivet"]
        eq(len(joints), 4, "%s orc panel dividers" % preset)
        eq(sorted(studs), sorted((x,y) for x in joints for y in (upper,lower)),
           "%s orc studs on all eight rail intersections" % preset)


@case
def surround_is_bar_rectangle_plus_even_margin():
    for preset in PRESETS:
        lua = session()
        ship(lua, "nightelf", preset, part_names(lua))
        apply(lua, "nightelf", preset)
        comp = lua.globals().DevilForever_Composition
        sizes = comp.parts.sizes[preset]
        margin = sizes.gap + sizes.border
        bars = [bar_rect(r) for r in GEOMETRY[preset]["bars"]]
        union = (min(b[0] for b in bars), min(b[1] for b in bars), max(b[2] for b in bars), max(b[3] for b in bars))
        groups = comp.surroundPlan.groups
        eq(len(groups), 1, "%s bars 1-3 touch: one surround" % preset)
        outer = groups[1].outer
        eq((outer.x1, outer.y1, outer.x2, outer.y2),
           (union[0] - margin, union[1] - margin, union[2] + margin, union[3] + margin), "%s union + margin" % preset)
        placed = visible_parts(lua, "DevilForever_CompositionSurround")
        xs = [p["x"] for p in placed] + [p["x"] + p["width"] for p in placed]
        ys = [p["y"] for p in placed] + [p["y"] + p["height"] for p in placed]
        eq((min(xs), min(ys), max(xs), max(ys)), (outer.x1, outer.y1, outer.x2, outer.y2), "%s drawn ring = outer" % preset)
        inner = [p for p in placed if p["x"] < union[2] and p["x"] + p["width"] > union[0]
                 and p["y"] < union[3] and p["y"] + p["height"] > union[1]]
        eq(inner, [], "%s ring leaves the bars uncovered" % preset)
        # Bars apart: one surround per bar, each its own rectangle + margin.
        apart = [dict(r) for r in GEOMETRY[preset]["bars"]]
        for index, rect in enumerate(apart):
            rect["x1"] += index * 200
            rect["x2"] += index * 200
        lua2 = session()
        ship(lua2, "nightelf", preset, part_names(lua2))
        apply(lua2, "nightelf", preset, bars=apart)
        groups = lua2.globals().DevilForever_Composition.surroundPlan.groups
        got = [(groups[i].outer.x1, groups[i].outer.y1, groups[i].outer.x2, groups[i].outer.y2) for i in range(1, len(groups) + 1)]
        want = [(b[0] - margin, b[1] - margin, b[2] + margin, b[3] + margin) for b in map(bar_rect, apart)]
        eq(got, want, "%s separate bars: each rectangle + margin" % preset)


@case
def surround_draws_above_buttons_and_onyx_without_mouse():
    for strata in ("MEDIUM", "HIGH"):
        lua = session()
        ship(lua, "undead", "uhd", part_names(lua))
        log = apply(lua, "undead", "uhd", strata=strata)
        frame = lua.globals().DevilForever_Composition.surround
        eq((frame.strata, frame.level), (strata, 8), "%s: bar strata, above button (4-5) and Onyx (7) levels" % strata)
        eq(frame.mouse, False, "surround takes no mouse input")
        eq(frame.shown, True, "surround shown")
        eq(any(line.split("|")[1] == "EnableMouse" and line.split("|")[2] == "true" for line in log), False, "no mouse anywhere")


@case
def surround_follows_dominos_layout_changes():
    lua = session()
    ship(lua, "gnome", "qhd", part_names(lua))
    apply(lua, "gnome", "qhd")
    g = lua.globals()
    comp = g.DevilForever_Composition
    before = comp.surroundPlan.groups[1].outer.x1
    bar1 = g.DominosFrame1
    bar1.x1, bar1.x2 = bar1.x1 - 40, bar1.x2 - 40
    lua.execute("DominosFrame1:Layout()")
    eq(comp.surroundPlan.groups[1].outer.x1, before - 40, "re-measured after Layout")
    bar1.visible = False
    lua.execute("DominosFrame1:HideFrame()")
    groups = comp.surroundPlan.groups
    eq(groups[1].outer.x1 > before - 40, True, "hidden bar leaves the surround")
    # Dragged in Dominos config: the drag frame ends with StopMovingOrSizing, Stick, UpdateWatched.
    bar2 = g.DominosFrame2
    bar2.x1, bar2.x2, bar2.y1, bar2.y2 = bar2.x1, bar2.x2, bar2.y1 - 300, bar2.y2 - 300
    lua.execute("DominosFrame2:StopMovingOrSizing(); DominosFrame2:Stick(); DominosFrame2:UpdateWatched()")
    groups = comp.surroundPlan.groups
    margin = comp.parts.sizes.qhd.gap + comp.parts.sizes.qhd.border
    dragged = (math.floor(bar2.x1 + 0.5) - margin, math.floor(bar2.y1 + 0.5) - margin, math.floor(bar2.x2 + 0.5) + margin, math.floor(bar2.y2 + 0.5) + margin)
    got = [(groups[i].outer.x1, groups[i].outer.y1, groups[i].outer.x2, groups[i].outer.y2) for i in range(1, len(groups) + 1)]
    eq(dragged in got and len(got) == 2, True, "dragged bar: own ring at its new place")
    # Keyboard nudge: SaveRelativePosition, then RestorePosition.
    bar2.y1, bar2.y2 = bar2.y1 + 300, bar2.y2 + 300
    lua.execute("DominosFrame2:SaveRelativePosition()")
    eq(len(comp.surroundPlan.groups), 1, "nudged back: one ring again")
    # A secure state driver hides a bar without Dominos methods: OnHide re-measures.
    bar3 = g.DominosFrame3
    right = comp.surroundPlan.groups[1].outer.x2
    bar3.visible = False
    lua.execute("DominosFrame3.scripts.OnHide(DominosFrame3)")
    eq(comp.surroundPlan.groups[1].outer.x2 < right, True, "re-measured after OnHide")
    bar3.visible = True
    lua.execute("DominosFrame3.scripts.OnShow(DominosFrame3)")
    eq(comp.surroundPlan.groups[1].outer.x2, right, "re-measured after OnShow")
    # A profile change recreates the bars: LAYOUT_LOADED hooks the new frames and re-measures.
    fresh = g.TEST_makeBar("DominosFrame1", 100, 1118, 790, 1174, "MEDIUM", 4, 7)
    lua.execute("TEST_callbacks.LAYOUT_LOADED('LAYOUT_LOADED')")
    eq(comp.surroundPlan.groups[1].outer.x1, 100 - 10, "re-measured after LAYOUT_LOADED")
    fresh.x1 = 120
    lua.execute("DominosFrame1:RestorePosition()")
    eq(comp.surroundPlan.groups[1].outer.x1, 120 - 10, "new bar hooked")


@case
def missing_or_failing_part_draws_todays_picture_call_for_call():
    for theme in THEMES:
        for preset in PRESETS:
            plain = apply(session(), theme, preset)
            lua = session()
            names = part_names(lua)
            short = [n for n in names if n != "surround_edge_left"]
            ship(lua, theme, preset, short)
            eq(apply(lua, theme, preset), plain, "%s %s missing part = no parts" % (theme, preset))
    lua = session()
    ship(lua, "dwarf", "fhd", part_names(lua))
    lua.globals().TEST_known[lua.globals().DevilForever_Composition.parts.Path("dwarf", "fhd", "rivet")] = None
    eq(apply(lua, "dwarf", "fhd"), apply(session(), "dwarf", "fhd"), "part unknown to the client = no parts")
    lua = session()
    ship(lua, "dwarf", "fhd", part_names(lua))
    g = lua.globals()
    g.TEST_fail[g.DevilForever_Composition.parts.Path("dwarf", "fhd", "deck_joint")] = True
    apply(lua, "dwarf", "fhd")
    comp = g.DevilForever_Composition
    eq((comp.active, comp.frame.shown, comp.partsShown), (True, True, False), "failed part: prepared surfaces")
    eq(visible_parts(lua), [], "failed part: no part left visible")
    eq(comp.top.path, "Interface\\AddOns\\DevilForever_Appearance\\Themes\\dwarf\\Composition\\fhd_top.tga", "top surface")


@case
def themes_without_parts_are_unaffected():
    for preset in PRESETS:
        for theme in THEMES:
            if theme == "horde":
                continue
            lua = session()
            ship(lua, "horde", preset, part_names(lua))
            eq(apply(lua, theme, preset), apply(session(), theme, preset), "%s %s with horde parts shipped" % (theme, preset))
    lua = session()
    ship(lua, "horde", "uhd", part_names(lua))
    apply(lua, "horde", "uhd")
    eq(len(visible_parts(lua)) > 0, True, "horde parts drawn")
    apply(lua, "devil", "uhd")
    comp = lua.globals().DevilForever_Composition
    eq((visible_parts(lua), comp.surround.shown, comp.top.shown, comp.deck.shown), ([], False, True, True),
       "switch to a theme without parts: parts and surround hidden, surfaces back")


@case
def edits_combat_and_missing_dominos():
    lua = session()
    ship(lua, "orc", "fhd", part_names(lua))
    lua.execute("TEST_edits = {['appearance.chat2'] = {position = {}}}")
    apply(lua, "orc", "fhd")
    comp = lua.globals().DevilForever_Composition
    eq((comp.active, visible_parts(lua)), (False, []), "edited layout: individual shell, no parts")
    lua = session()
    ship(lua, "orc", "fhd", part_names(lua))
    lua.globals().TEST_combat = True
    eq(apply(lua, "orc", "fhd"), [], "in combat: nothing")
    lua = session()
    ship(lua, "orc", "fhd", part_names(lua))
    apply(lua, "orc", "fhd", dominos=False)
    comp = lua.globals().DevilForever_Composition
    eq((comp.active, len(visible_parts(lua)) > 0, comp.surround.shown), (True, True, False), "no Dominos: parts, no surround")


@case
def optional_crest_sits_in_the_last_panel():
    for preset in PRESETS:
        lua = session()
        names = part_names(lua, optional=False)
        ship(lua, "tauren", preset, names)
        apply(lua, "tauren", preset)
        eq(any(p["part"] == "deck_crest" for p in visible_parts(lua)), False, "%s no crest without the file" % preset)
        lua = session()
        ship(lua, "tauren", preset, part_names(lua))
        apply(lua, "tauren", preset)
        crest = [p for p in visible_parts(lua) if p["part"] == "deck_crest"]
        chat3 = GEOMETRY[preset]["items"]["chat3"]
        eq(len(crest), 1, "%s crest drawn" % preset)
        c = crest[0]
        border = lua.globals().DevilForever_Composition.parts.sizes[preset].border
        eq((c["x"] + c["width"], c["y"] + c["height"]),
           (chat3["x"] + chat3["width"] - border, -chat3["y"] + chat3["height"] - border),
           "%s crest at chat3 inner lower right" % preset)



@case
def production_registration_uses_all_shipped_parts_and_corner_crests():
    for preset in PRESETS:
        for theme in THEMES:
            lua = session(registered=True)
            apply(lua, theme, preset)
            comp = lua.globals().DevilForever_Composition
            eq((comp.active, comp.partsShown), (True, True), "%s %s production part path" % (theme, preset))
            placed = visible_parts(lua)
            eq(all(p["part"] in part_names(lua) for p in placed), True, "known part names")
            crests = [p for p in placed if p["part"] == "deck_crest"]
            eq(len(crests), int(theme not in ("devil",)), "%s crest count" % theme)
            if crests:
                c, chat = crests[0], GEOMETRY[preset]["items"]["chat3"]
                border = comp.parts.sizes[preset].border
                eq((c["x"] + c["width"], c["y"] + c["height"]),
                   (chat["x"] + chat["width"] - border, -chat["y"] + chat["height"] - border),
                   "production inner corner crest")
            for p in placed:
                eq(lua.globals().TEST_known[comp.parts.Path(theme, preset, p["part"])], True, "shipped client path")


@case
def onyx_visible_normal_touches_ring_at_all_scales_and_insets():
    for preset in PRESETS:
        for insets in (0, 4):
            for scale in (None, 0.35, 1.2):
                lua = onyx_session(preset, insets=insets, region_scale=scale)
                comp = lua.globals().DevilForever_Composition
                border, group = comp.parts.sizes[preset].border, comp.surroundPlan.groups[1]
                inner = (group.outer.x1 + border, group.outer.y1 + border,
                         group.outer.x2 - border, group.outer.y2 - border)
                first, last = GEOMETRY[preset]["visible"][0], GEOMETRY[preset]["visible"][-1]
                eq(inner, (first["x1"], first["y1"], last["x2"], last["y2"]),
                   "%s inset %s scale %s: 0px gap and overlap" % (preset, insets, scale))
    lua = onyx_session("fhd", path=ONYX_PATH.replace("\\", "/").upper() + ".TGA", path_api=True)
    eq(lua.globals().DevilForever_Composition.surroundPlan.groups[1].outer.x1, 55, "path API and path spelling")
    lua = onyx_session("fhd", path_api=True)
    lua.execute("for i = 1, 3 do for _, b in ipairs(_G['DominosFrame' .. i].buttons) do "
                "b.normal.GetTextureFilePath = function() return 4635791 end end end; "
                "DevilForever_Composition:PaintSurround()")
    eq(lua.globals().DevilForever_Composition.surroundPlan.groups[1].outer.x1, 55,
       "a file ID from GetTextureFilePath: the path comes from GetTexture")
    lua = onyx_session("fhd")
    lua.execute("TEST_rootScale=0; DevilForever_Composition:PaintSurround()")
    eq(lua.globals().DevilForever_Composition.surroundPlan, None, "zero root scale has no screen rectangle")
    lua = onyx_session("fhd")
    lua.execute("for _, button in ipairs(DominosFrame1.buttons) do button.normal.GetEffectiveScale=function() return 0 end end; "
                "DevilForever_Composition:PaintSurround()")
    eq(lua.globals().DevilForever_Composition.surroundPlan.groups[1].outer.x1,
       bar_rect(GEOMETRY["fhd"]["bars"][0])[0] - 8, "zero Normal scale keeps frame fallback")
    lua = onyx_session("fhd")
    g, comp = lua.globals(), lua.globals().DevilForever_Composition
    before = comp.surroundPlan.groups[1].outer.x1
    g.DominosFrame1.x1, g.DominosFrame1.x2 = g.DominosFrame1.x1 - 10, g.DominosFrame1.x2 - 10
    lua.execute("DominosFrame1:SavePosition()")
    eq(comp.surroundPlan.groups[1].outer.x1, before - 10, "normal follows moved bar")
    g.DominosFrame1.buttons[1].normal.path = "unknown"
    lua.execute("DominosFrame1.buttons[1].normal:SetSize(); TEST_flushTimers()")
    eq(comp.surroundPlan.groups[1].outer.x1 < before - 10, True, "normal reskin triggers fallback measurement")


@case
def unknown_cropped_or_mixed_normals_keep_compatible_frame_bounds():
    for reason in ("unknown", "cropped", "missing", "masque_disabled"):
        lua = onyx_session("fhd")
        g, comp = lua.globals(), lua.globals().DevilForever_Composition
        for index in range(1, 4):
            bar = g["DominosFrame%d" % index]
            if reason == "unknown":
                for b in bar.buttons.values():
                    b.normal.path = "Interface\\AddOns\\OtherSkin\\Frame"
            elif reason == "cropped":
                for b in bar.buttons.values():
                    b.normal.crop = True
            elif reason == "missing":
                bar.buttons[1].normal = None
        if reason == "masque_disabled":
            g.TEST_masque = False
        lua.execute("DevilForever_Composition:PaintSurround()")
        outer, margin = comp.surroundPlan.groups[1].outer, 8
        first, last = map(bar_rect, (GEOMETRY["fhd"]["bars"][0], GEOMETRY["fhd"]["bars"][-1]))
        eq((outer.x1, outer.y1, outer.x2, outer.y2),
           (first[0] - margin, first[1] - margin, last[2] + margin, last[3] + margin), reason)
    lua = onyx_session("qhd")
    g, comp = lua.globals(), lua.globals().DevilForever_Composition
    g.DominosFrame1.buttons[1].normal.path = "unknown"
    lua.execute("DevilForever_Composition:PaintSurround()")
    outer = comp.surroundPlan.groups[1].outer
    eq(outer.x1, bar_rect(GEOMETRY["qhd"]["bars"][0])[0] - 10, "mixed known/unknown left fallback")
    eq(outer.x2, GEOMETRY["qhd"]["visible"][-1]["x2"] + 8, "mixed known/unknown right Onyx")


@case
def normal_reskin_batch_schedules_one_surround_paint():
    lua = onyx_session("uhd")
    lua.execute("""
      TEST_paints = 0
      local comp = DevilForever_Composition
      local original = comp.PaintSurround
      comp.PaintSurround = function(self) TEST_paints = TEST_paints + 1; return original(self) end
      for _, bar in ipairs({DominosFrame1, DominosFrame2, DominosFrame3}) do
        for _, button in ipairs(bar.buttons) do
          local normal = button.normal
          normal:SetPoint(); normal:SetSize(); normal:SetTexture(normal.path); normal:SetTexCoord()
        end
      end
    """)
    g = lua.globals()
    eq((len(g.TEST_timers), g.TEST_paints), (1, 0), "144 Normal changes enqueue one paint")
    lua.execute("TEST_flushTimers()")
    eq((len(g.TEST_timers), g.TEST_paints), (0, 1), "next frame paints once")
    lua.execute("DominosFrame1.buttons[1].normal:SetPoint(); TEST_flushTimers()")
    eq(g.TEST_paints, 2, "later frame can paint again")


@case
def mixed_rings_merge_only_at_outer_touch_without_covering_onyx():
    for preset in PRESETS:
        for gap, expected in ((0, 1), (1, 2)):
            lua = onyx_session(preset)
            g, comp = lua.globals(), lua.globals().DevilForever_Composition
            border = comp.parts.sizes[preset].border
            # Bar1 uses fallback; bar2 keeps a known Normal. Bar3 is hidden.
            g.DominosFrame1.buttons[1].normal.path = "unknown"
            g.DominosFrame3.visible = False
            first = bar_rect(GEOMETRY[preset]["bars"][0])
            wanted_left = first[2] + 2 + 2 * border + gap
            offset = wanted_left - GEOMETRY[preset]["visible"][1]["x1"]
            g.DominosFrame2.x1 += offset
            g.DominosFrame2.x2 += offset
            lua.execute("DevilForever_Composition:PaintSurround()")
            eq(len(comp.surroundPlan.groups), expected, "%s mixed outer gap %d" % (preset, gap))
            boxes = [GEOMETRY[preset]["visible"][0], dict(GEOMETRY[preset]["visible"][1])]
            boxes[1]["x1"] += offset
            boxes[1]["x2"] += offset
            for p in visible_parts(lua, "DevilForever_CompositionSurround"):
                eq(any(p["x"] < b["x2"] and p["x"] + p["width"] > b["x1"] and
                       p["y"] < b["y2"] and p["y"] + p["height"] > b["y1"] for b in boxes), False,
                   "%s mixed ring leaves visible buttons clear" % preset)

@case
def surround_edge_extension_repeats_longer_and_clips():
    for preset in PRESETS:
        base = session(); ship(base, "nightelf", preset, part_names(base)); apply(base, "nightelf", preset)
        lua = session(); ship(lua, "nightelf", preset, part_names(lua))
        lua.execute("DevilForever_Composition.parts.extensions.nightelf = {edge = {%s = 512}}" % preset)
        apply(lua, "nightelf", preset)
        comp = lua.globals().DevilForever_Composition
        eq(comp.parts.SurroundEdge("nightelf", preset), 512, "%s declared edge" % preset)
        eq(comp.parts.SurroundEdge("horde", preset), comp.parts.sizes[preset].edge, "%s other theme: preset edge" % preset)
        size = comp.parts.Size(preset, "surround_edge_top", "nightelf")
        eq((size.width, size.canvasWidth), (512, 512), "%s top edge 512 on a 512 canvas" % preset)
        outer = comp.surroundPlan.groups[1].outer
        border = comp.parts.sizes[preset].border
        ring = visible_parts(lua, "DevilForever_CompositionSurround")
        for part, axis in (("surround_edge_top", "x"), ("surround_edge_left", "y")):
            pieces = sorted((p for p in ring if p["part"] == part), key=lambda p: (p["x"], p["y"]))
            key, extent = ("x", "width") if axis == "x" else ("y", "height")
            run = (outer.x2 - outer.x1 if axis == "x" else outer.y2 - outer.y1) - 2 * border
            eq(sum(p[extent] for p in pieces), run, "%s %s covers the run" % (preset, part))
            eq([p[extent] for p in pieces[:-1]], [512] * (len(pieces) - 1), "%s %s full repeats of 512" % (preset, part))
            for p in pieces:
                u1, u2, v1, v2 = p["coords"]
                along = (u2 - u1) * 512 if axis == "x" else (v2 - v1) * 512
                eq(round(along, 9), p[extent], "%s %s cut by texcoords, not stretched" % (preset, part))
        eq([(p["part"], p["x"], p["y"]) for p in ring if not p["part"].startswith("surround_edge")],
           [(p["part"], p["x"], p["y"]) for p in visible_parts(base, "DevilForever_CompositionSurround")
            if not p["part"].startswith("surround_edge")], "%s corners unchanged" % preset)
    lua = session(registered=True)
    for theme in THEMES:
        expected = 512 if theme == "alliance" else lua.globals().DevilForever_Composition.parts.sizes.fhd.edge
        eq(lua.globals().DevilForever_Composition.parts.SurroundEdge(theme, "fhd"), expected, "%s shipped edge" % theme)


@case
def backing_inset_extension_moves_only_the_declared_panel():
    for preset in PRESETS:
        names = part_names(session(), optional=False) + ["pane_backing", "pane_backing_minimap", "pane_backing_aux"]
        base = session(); ship(base, "nightelf", preset, names); apply(base, "nightelf", preset)
        lua = session(); ship(lua, "nightelf", preset, names)
        lua.execute("DevilForever_Composition.parts.extensions.nightelf = {backingInset = {aux = 0}}")
        apply(lua, "nightelf", preset)
        comp = lua.globals().DevilForever_Composition
        border = comp.parts.sizes[preset].border
        eq((comp.parts.BackingInset("nightelf", "aux", border), comp.parts.BackingInset("nightelf", "chat1", border),
            comp.parts.BackingInset("horde", "aux", border)), (0, border, border), "%s declared inset only" % preset)
        it = GEOMETRY[preset]["items"]["aux"]
        aux = [p for p in visible_parts(lua) if p["part"] == "pane_backing_aux"]
        eq(sum(p["width"] * p["height"] for p in aux), it["width"] * it["height"], "%s aux backing covers the whole aux rect" % preset)
        eq((min(p["x"] for p in aux), min(p["y"] for p in aux), max(p["x"] + p["width"] for p in aux),
            max(p["y"] + p["height"] for p in aux)),
           (it["x"], -it["y"], it["x"] + it["width"], -it["y"] + it["height"]), "%s aux backing rect = aux rect" % preset)
        eq(all((p["layer"], p["sublevel"], p["frame"]) == ("BACKGROUND", 0, "DevilForever_CompositionFrame") for p in aux),
           True, "%s aux backing on the composition frame, BACKGROUND 0" % preset)
        others = lambda s: [p for p in visible_parts(s) if p["part"] != "pane_backing_aux"]
        eq(others(lua), others(base), "%s every other placement unchanged" % preset)
    lua = session(registered=True)
    comp = lua.globals().DevilForever_Composition
    for theme in THEMES:
        eq(comp.parts.BackingInset(theme, "aux", 12), 12, "%s shipped aux inset" % theme)


def load_data(lua, whole=True):
    """Run OrnamentsData.lua and, with ``whole``, WholeFrames.lua (the whole image piece list) in a session."""
    for name in ("OrnamentsData.lua",) + (("WholeFrames.lua",) if whole else ()):
        with open(os.path.join(FOLDER, name), "rb") as fh:
            fn = lua.globals().loadstring(fh.read(), ("@" + name).encode())
        (fn[0] if isinstance(fn, tuple) else fn)()


def whole_textures(lua):
    g = lua.globals()
    found = []
    for index in range(1, len(g.TEST_objects) + 1):
        o = g.TEST_objects[index]
        if o.kind == "texture" and o.shown and o.path and "\\Whole\\" in o.path and o.parent.shown:
            found.append({"x": o.x, "y": -o.y, "width": o.width, "height": o.height, "coords": [o.coords[i] for i in range(1, 5)],
                          "layer": o.layer, "sublevel": o.sublevel, "frame": o.parent.name, "path": o.path})
    return found


def whole_only(lua, what):
    """Assert that the session draws the whole pieces and nothing else of the composition."""
    comp = lua.globals().DevilForever_Composition
    eq((comp.partsPlan.whole, len(whole_textures(lua)) > 0), (True, True), "%s: whole pieces drawn" % what)
    eq(visible_parts(lua), [], "%s: no part, rivet, crest or surround part drawn" % what)
    eq(drawn_ornaments(lua), {}, "%s: no ornament drawn" % what)
    eq(bool(comp.surround and comp.surround.shown), False, "%s: no live surround" % what)


@case
def whole_image_replaces_every_part_ornament_and_the_surround():
    for theme in THEMES:
        for preset in PRESETS:
            lua = session(registered=True)
            load_data(lua)
            apply(lua, theme, preset)
            comp = lua.globals().DevilForever_Composition
            bounds = comp.partsPlan.bounds
            pieces = whole_textures(lua)
            what = "%s %s" % (theme, preset)
            whole_only(lua, what)
            for p in pieces:
                eq((p["layer"], p["sublevel"], p["frame"]), ("BACKGROUND", 0, "DevilForever_CompositionFrame"),
                   "%s whole on the frame's BACKGROUND layer" % what)
                eq(all(0 < v <= 2048 and int(v) & (int(v) - 1) == 0 for v in (p["width"], p["height"])), True,
                   "%s piece sides powers of two, at most 2048" % what)
                eq(p["coords"], [0, 1, 0, 1], "%s piece fills its canvas" % what)
            top, bottom = min(p["y"] for p in pieces), max(p["y"] + p["height"] for p in pieces)
            eq(top <= bounds.top and bottom >= bounds.bottom and min(p["x"] for p in pieces) == 0
               and max(p["x"] + p["width"] for p in pieces) == bounds.width, True, "%s canvas holds the frame rectangle" % what)
            eq(sum(p["width"] * p["height"] for p in pieces), bounds.width * (bottom - top), "%s pieces cover the canvas" % what)
            eq(any(a["x"] < b["x"] + b["width"] and b["x"] < a["x"] + a["width"] and a["y"] < b["y"] + b["height"]
                   and b["y"] < a["y"] + a["height"] for i, a in enumerate(pieces) for b in pieces[i + 1:]), False,
               "%s pieces edge to edge without overlap" % what)
            g = lua.globals()
            g.DominosFrame1.x1, g.DominosFrame1.x2 = g.DominosFrame1.x1 - 300, g.DominosFrame1.x2 - 300
            lua.execute("DominosFrame1:Layout()")
            whole_only(lua, what + " bar 1 moved")
            lua.execute("for i = 1, 3 do _G['DominosFrame' .. i].visible = false end; DevilForever_Composition:PaintSurround()")
            whole_only(lua, what + " bars hidden")
            eq(whole_textures(lua), pieces, "%s pieces unchanged by bar moves" % what)


@case
def missing_or_mismatched_whole_draws_todays_parts_call_for_call():
    for theme, preset in (("alliance", "uhd"), ("devil", "fhd"), ("tauren", "qhd"), ("horde", "uhd")):
        entry = "DevilForever_WholeFrames['%s'].%s" % (theme, preset)
        ornament = "DevilForever_OrnamentsData.themes['%s'].%s[1].offset" % (theme, preset)
        changes = (("DevilForever_WholeFrames = nil", None), ("DevilForever_WholeFrames['%s'] = nil" % theme, None),
                   (entry + ".count = 1", None), (entry + ".signature = 1", None), (entry + ".top = 0", None),
                   (entry + ".pieces = {}", None), (entry + ".pieces[1].canvas = nil", None),
                   ("TEST_known['Interface\\\\AddOns\\\\DevilForever_Appearance\\\\' .. " + entry + ".pieces[1].file] = nil", None),
                   (None, ornament + "[1] = " + ornament + "[1] + 1"))
        for change, data_change in changes:
            base = session(registered=True)
            load_data(base, whole=False)
            if data_change:
                base.execute(data_change)
            today = apply(base, theme, preset)
            lua = session(registered=True)
            load_data(lua)
            lua.execute(change or data_change)
            eq(apply(lua, theme, preset), today, "%s %s after %s: today's parts" % (theme, preset, change or data_change))
            eq(lua.globals().DevilForever_Composition.partsPlan.whole, False, "%s %s whole not used" % (theme, preset))


def ornament_session(theme, preset, onyx, path=COMPOSITION, above=False):
    """Production registration with the shipped OrnamentsData.lua. onyx=True: Onyx Normals on the preset's
    visible button rectangles (the surround hugs them). onyx=False: no Masque, so the surround falls back to
    the bar frames + gap; the frames are the visible rectangles grown by 1 pixel, so that surround is 3 pixels
    larger on every side (as measured in the game)."""
    lua = session(path=path, registered=True)
    g = lua.globals()
    with open(os.path.join(FOLDER, "OrnamentsData.lua"), "rb") as fh:
        fn = g.loadstring(fh.read(), b"@OrnamentsData.lua")
    (fn[0] if isinstance(fn, tuple) else fn)()
    if above:
        for item in g.DevilForever_OrnamentsData.themes[theme][preset].values():
            if item.layer == "join":
                item.layer = "above_surround"
    g.TEST_theme, g.TEST_preset, g.TEST_masque = theme, preset, onyx
    visible = GEOMETRY[preset]["visible"]
    if onyx:
        place_bars(lua, preset, bars=GEOMETRY[preset]["bars"])
        for index, rect in enumerate(visible, 1):
            g.TEST_attachOnyx(g["DominosFrame%d" % index], rect["x1"], rect["y1"], rect["x2"], rect["y2"],
                              GEOMETRY[preset]["pixels"], ONYX_PATH, None, False)
    else:
        place_bars(lua, preset, bars=[{"x1": r["x1"] - 1, "y1": r["y1"] - 1, "x2": r["x2"] + 1, "y2": r["y2"] + 1}
                                      for r in visible])
    lua.execute("TEST_log={}; DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    return lua


def drawn_ornaments(lua):
    """{file name: (frame name, strata, level)} of the ornament textures drawn now (texture and every frame
    above it shown; a frame never shown or hidden counts as shown)."""
    g = lua.globals()
    drawn = {}
    for index in range(1, len(g.TEST_objects) + 1):
        o = g.TEST_objects[index]
        if o.kind != "texture" or not o.shown or not o.path or "\\Ornaments\\" not in o.path:
            continue
        node, ok = o.parent, True
        while node is not None and node.kind == "frame":
            ok = ok and node.shown is not False
            node = node.parent
        if ok:
            drawn[o.path.rsplit("\\", 1)[1]] = (o.parent.name, o.parent.strata, o.parent.level)
    return drawn


SIDE_PIECE_CASES = (("devil", "uhd", "DevilForever_CompositionOrnaments", True),
                    ("alliance", "uhd", "DevilForever_CompositionOrnaments", False),
                    ("horde", "uhd", "DevilForever_CompositionFrame", False),
                    ("alliance", "qhd", "DevilForever_CompositionOrnaments", False))


def side_pieces_problems(path=COMPOSITION):
    """[problem] of the side-piece cases with the Composition.lua at path (empty = all drawn)."""
    problems = []
    for theme, preset, frame, above in SIDE_PIECE_CASES:
        ideal = ornament_session(theme, preset, True, path, above=above)
        outer = ideal.globals().DevilForever_Composition.surroundPlan.groups[1].outer
        want = drawn_ornaments(ideal)
        for name in ("join_left.tga", "join_right.tga", "end_left.tga", "end_right.tga"):
            if name not in want:
                problems.append("%s %s Onyx: %s not drawn" % (theme, preset, name))
        lua = ornament_session(theme, preset, False, path, above=above)
        comp = lua.globals().DevilForever_Composition
        got = comp.surroundPlan.groups[1].outer
        if (got.x1, got.y1, got.x2, got.y2) != (outer.x1 - 3, outer.y1 - 3, outer.x2 + 3, outer.y2 + 3):
            problems.append("%s %s fallback surround %r is not the Onyx one + 3" % (theme, preset, (got.x1, got.y1, got.x2, got.y2)))
        for state, after in (("Onyx detection fails", None),
                             ("bar 1 moved", "DominosFrame1.x1 = DominosFrame1.x1 - 300; DominosFrame1.x2 = DominosFrame1.x2 - 300; "
                                             "DominosFrame1:Layout()"),
                             ("bars hidden", "for i = 1, 3 do _G['DominosFrame' .. i].visible = false end; "
                                             "DevilForever_Composition:PaintSurround()")):
            if after:
                lua.execute(after)
            drawn = drawn_ornaments(lua)
            for name in ("join_left.tga", "join_right.tga"):
                if name not in drawn:
                    problems.append("%s %s %s: %s not drawn" % (theme, preset, state, name))
                elif drawn[name][0] != frame:
                    problems.append("%s %s %s: %s on %s" % (theme, preset, state, name, drawn[name][0]))
            if sorted(drawn) != sorted(want):
                problems.append("%s %s %s: drawn %s, Onyx case %s" % (theme, preset, state, sorted(drawn), sorted(want)))
            if state != "bars hidden" and frame == "DevilForever_CompositionOrnaments" and "join_left.tga" in drawn:
                surround = comp.surround
                if drawn["join_left.tga"][1:] != (surround.strata, surround.level + 1):
                    problems.append("%s %s %s: above frame %r, surround %r" % (theme, preset, state, drawn["join_left.tga"][1:],
                                                                              (surround.strata, surround.level)))
    return problems


@case
def side_pieces_drawn_without_onyx_moved_or_hidden_bars():
    eq(side_pieces_problems(), [], "side pieces (joins) drawn with the ornaments in every surround state")
    for theme in THEMES:
        for preset in PRESETS:
            lua = ornament_session(theme, preset, False)
            data = lua.globals().DevilForever_OrnamentsData.themes[theme]
            entries = data and data[preset]
            listed = sorted(entries[i].file.rsplit("\\", 1)[1] for i in range(1, len(entries) + 1)) if entries else []
            eq(sorted(drawn_ornaments(lua)), listed, "%s %s fallback surround: every listed ornament drawn" % (theme, preset))

@case
def troll_whole_only_uses_all_three_real_piece_sets():
    from pathlib import Path
    from PIL import Image
    import hashlib
    for preset in PRESETS:
        lua = session(registered=True)
        load_data(lua)
        apply(lua, "troll", preset)
        whole_only(lua, "troll " + preset)
        g = lua.globals()
        eq(g.DevilForever_Composition.parts.shipped.troll, None, "troll has no old part registration")
        eq(len(whole_textures(lua)), {"fhd": 16, "qhd": 6, "uhd": 12}[preset], "all troll pieces drawn")
        entry = g.DevilForever_WholeFrames.troll[preset]
        image = Image.new("RGBA", (int(entry.width), int(entry.bottom - entry.top)))
        for piece in entry.pieces.values():
            path = Path(FOLDER) / piece.file.replace("\\", "/")
            image.paste(Image.open(path).convert("RGBA"), (int(piece.x), int(piece.y - entry.top)))
        original = Path(REPO) / "Codex/results/theme-fidelity-35/troll" / preset / "hud.png"
        eq(hashlib.sha256(image.tobytes()).digest(), hashlib.sha256(Image.open(original).convert("RGBA").tobytes()).digest(),
           "drawn troll pieces reassemble to the accepted original")
        first = entry.pieces[1]
        g.TEST_known["Interface\\AddOns\\DevilForever_Appearance\\" + first.file] = None
        apply(lua, "troll", preset)
        eq(whole_textures(lua), [], "missing Whole piece leaves no partial old or new troll")
        eq(visible_parts(lua), [], "missing Whole never falls back to old troll parts")


@case
def actual_core_cycle_clear_and_pet_edges_restore_without_residue():
    import runpy
    core = runpy.run_path(os.path.join(REPO, "Collection/tests/core/run.py"), run_name="theme_core_harness")
    order = ["devil", "alliance", "horde", "human", "dwarf", "gnome", "nightelf", "orc", "tauren", "undead",
             "skyborne", "skyborne-horde", "troll", "clear"]
    for preset in PRESETS:
        s = core["Session"](registry="generated", extra_files=(), globals_={"STANDARD_TEXT_FONT": "font", "UNIT_NAME_FONT": "font"}).boot(login=False)
        lua, g = s.lua, s.g
        g.REAL_CORE = s.core
        lua.execute(STUBS.replace("%ROOT%", repr(ROOT_SCALE)).replace("%BAR%", repr(BAR_SCALE)))
        lua.execute("REAL_CORE.Presets.GetActive=DevilForever_Core.Presets.GetActive; "
                    "REAL_CORE.Edit.Get=DevilForever_Core.Edit.Get; REAL_CORE.Edit.GetEdits=DevilForever_Core.Edit.GetEdits; DevilForever_Core=REAL_CORE")
        for name in PRESETS:
            g.TEST_items[name] = lua.table_from({key: lua.table_from(item) for key, item in GEOMETRY[name]["items"].items()})
        for path in SHIPPED:
            g.TEST_known[path] = True
        for name in ("Themes/devil.lua", "Themes/horde.lua", "Themes/alliance.lua", "Crests.lua", "OrnamentsData.lua", "WholeFrames.lua", "Composition.lua"):
            lua.execute(open(os.path.join(FOLDER, name), "rb").read())
        g.TEST_preset = preset
        lua.execute("TEST_makeRoot(0); UIParent=TEST_root; DevilForever_Composition:Create(TEST_root); "
                    "DevilForever_Appearance={GetPixelUnit=function() return 1 end}; "
                    "DevilForever_Core.Theme:RegisterCallback('paint',function() DevilForever_Composition:Apply(TEST_root,TEST_frames) end); "
                    "local create=CreateFrame; TEST_widgetEvents={}; function CreateFrame(...) local f=create(...); "
                    "f.RegisterEvent=function(self,e) self.events=self.events or {}; self.events[e]=true end; "
                    "f.SetScript=function(self,k,fn) self.scripts=self.scripts or {}; self.scripts[k]=fn end; "
                    "TEST_widgetEvents[#TEST_widgetEvents+1]=f; return f end; "
                    "TEST_petButton=CreateFrame('Button'); DominosFramepet={buttons={TEST_petButton}}")
        skin = os.path.join(REPO, "Collection/AddOns/DevilForever_Skin_Dominos/Skin.lua")
        lua.execute(open(skin, "rb").read())
        s.fire("PLAYER_LOGIN")
        lua.execute("for _,f in ipairs(TEST_widgetEvents) do if f.events and f.events.PLAYER_LOGIN then f.scripts.OnEvent(f,'PLAYER_LOGIN') end end")
        same = lua.eval("function(a,b) return rawequal(a,b) end")
        def assert_clear():
            eq(whole_textures(lua), [], "clear has no Whole residue")
            eq(visible_parts(lua), [], "clear has no parts or ring residue")
            eq(drawn_ornaments(lua), {}, "clear has no ornament residue")
            pet_checked = 0
            for obj in g.TEST_objects.values():
                if obj.kind == "texture" and same(obj.parent, g.TEST_petButton):
                    pet_checked += 1
                    eq(obj.shown, False, "clear hides the pet decoration")
            eq(pet_checked > 0, True, "at least one actual pet-edge texture checked")
            for key in g.DevilForever_Composition.covered.values():
                frame = g.TEST_frames["appearance." + key]
                eq(frame.fill.shown, False, "clear hides base panel fill " + key)
                eq(frame.shown is not False, True, "functional anchor frame remains " + key)
        for direction in (1, -1):
            for i in range(1, len(order) + 1):
                ok, _ = s.core.Theme.Cycle(s.core.Theme, direction)
                eq(ok, True, "actual Core cycle succeeds")
                active = order[(i * direction) % len(order)]
                eq(s.core.Theme.GetSet(s.core.Theme)[0], active, "actual registered order")
                eq(s.sv("DevilForever_CoreDB")["theme"]["active"], active, "selection persisted")
                if active == "clear":
                    assert_clear()
                else:
                    whole_only(lua, active + " after clear cycle")
        s.core.Theme.SetActiveSet(s.core.Theme, "clear")
        assert_clear()
        s.combat(True)
        s.core.Theme.SetActiveSet(s.core.Theme, "troll")
        assert_clear()
        s.combat(False)
        whole_only(lua, "troll after deferred combat switch")
        eq(s.errors(), [], "actual Core and skin callbacks have no Lua error")


def preview(out):
    """One PNG per preset: placeholder parts pasted at the planned places (horde)."""
    from PIL import Image
    parts = hud_parts.load_parts()
    with tempfile.TemporaryDirectory() as folder:
        hud_parts.write_placeholders(folder, parts, themes=("horde",))
        os.makedirs(out, exist_ok=True)
        for preset in PRESETS:
            lua = session()
            ship(lua, "horde", preset, part_names(lua))
            apply(lua, "horde", preset)
            width, height = GEOMETRY[preset]["screen"]
            image = Image.new("RGBA", (width, height), (24, 24, 28, 255))
            placed = sorted(visible_parts(lua), key=lambda p: ({"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2}[p["layer"]],
                                                               p["sublevel"]))
            for p in placed:
                _header, art = hud_parts.read_tga(os.path.join(folder, "Themes", "horde", "Parts", preset, p["part"] + ".tga"))
                piece = art.crop((0, 0, int(p["width"]), int(p["height"])))
                image.alpha_composite(piece, (int(p["x"]), int(p["y"])))
            for rect in GEOMETRY[preset]["bars"]:
                box = Image.new("RGBA", (int(rect["x2"] - rect["x1"]), int(rect["y2"] - rect["y1"])), (200, 60, 60, 120))
                image.alpha_composite(box, (int(rect["x1"]), int(rect["y1"])))
            path = os.path.join(out, "hud_parts_%s.png" % preset)
            image.convert("RGB").save(path)
            print("preview %s parts=%d" % (path, len(placed)))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--preview", metavar="DIR", help="also write preview PNGs from placeholder parts")
    args = parser.parse_args()
    passed, failed = 0, []
    for fn in CASES:
        try:
            fn()
            passed += 1
            print("PASS %s" % fn.__name__)
        except Exception:  # noqa: BLE001 - report every failing case
            failed.append(fn.__name__)
            print("FAIL %s" % fn.__name__)
            traceback.print_exc(limit=4)
    if args.preview:
        preview(args.preview)
    print("lupa=%s cases=%d passed=%d failed=%d" % (lupa.__version__, len(CASES), passed, len(failed)))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
