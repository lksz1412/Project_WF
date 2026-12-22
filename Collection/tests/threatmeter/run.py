"""Tests for DevilForever_ThreatMeter, driven through the real addon files and client events.

Usage:  python -I Collection/tests/threatmeter/run.py

Each case starts a fresh Lua 5.1 runtime (lupa), installs client stubs, loads the files the
.toc lists in order with (addonName, namespace) as chunk arguments, and fires the client events
the case needs. A fake secret is a userdata whose metatable fails comparison, arithmetic,
concatenation, length, call, index, tostring and equality between two secrets. Lua 5.1 cannot
make a plain truthiness test, a == / ~= against a value of another type, type(), rawequal or
use as a table key fail; those are covered by the issecretvalue log (every secret a stub hands
out must be checked before the pass ends), a scan of every table the addon owns (no secret key,
no secret value outside the draw fields) and a static scan of the sources. The fake is not
evidence that the client's secret values behave the same.
"""

import itertools
import re
import sys
from pathlib import Path

try:
    from lupa.lua51 import LuaRuntime, lua_type as lupa_type
except ImportError as exc:  # pragma: no cover - environment check
    sys.stderr.write("lupa with Lua 5.1 is required (pip install lupa): %s\n" % exc)
    sys.exit(2)

COLLECTION = Path(__file__).resolve().parents[2]
ADDON = COLLECTION / "AddOns/DevilForever_ThreatMeter"
ADDON_NAME = "DevilForever_ThreatMeter"

STUB = r'''
now = 0
locale = "koKR"
function GetTime() return now end
function GetLocale() return locale end
combatLock = false
function InCombatLockdown() return combatLock end

-- Widgets: only what the addon calls. A secret is accepted only by StatusBar:SetValue and
-- SetAlphaFromBoolean; every other setter refuses it.
frames, created, groups, sounds = {}, 0, {}, {}
local function plain(...)
  for i = 1, select("#", ...) do
    assert(not issecretvalue((select(i, ...))), "secret passed to a setter that refuses it")
  end
end
local Object = {}
local ObjectMeta = {__index = Object}
local function object(kind, parent)
  created = created + 1
  return setmetatable({kind = kind, parent = parent, shown = true, alpha = 1, alphaMode = "plain", points = {},
    scripts = {}, events = {}, mouse = false, keyboard = false, value = 0, min = 0, max = 1}, ObjectMeta)
end
function Object:SetScript(name, fn) self.scripts[name] = fn end
function Object:GetScript(name) return self.scripts[name] end
function Object:RegisterEvent(event) self.events[event] = true end
function Object:UnregisterEvent(event) self.events[event] = nil end
function Object:Show()
  if self.shown then return end
  self.shown = true
  if self.scripts.OnShow then self.scripts.OnShow(self) end
end
function Object:Hide()
  if not self.shown then return end
  self.shown = false
  if self.scripts.OnHide then self.scripts.OnHide(self) end
end
function Object:IsShown() return self.shown end
function Object:HookScript(name, fn) self.scripts[name] = fn end
function Object:IsVisible()
  local f = self
  while f do
    if not f.shown then return false end
    f = f.parent
  end
  return true
end
function Object:SetParent(parent) self.parent = parent end
function Object:GetParent() return self.parent end
function Object:GetName() return self.name end
function Object:SetSize(w, h) plain(w, h); self.width, self.height = w, h end
function Object:GetWidth() return self.width or 0 end
function Object:GetHeight() return self.height or 0 end
function Object:SetFrameLevel(level) self.level = level end
function Object:GetFrameLevel() return self.level or 1 end
function Object:GetEffectiveScale() return 1 end
function Object:SetFont(face, size, flags) plain(face, size, flags); self.face, self.size, self.flags = face, size, flags end
function Object:SetJustifyH(j) self.justify = j end
function Object:SetWordWrap(w) self.wrap = w end
function Object:SetMaxLines(n) self.maxLines = n end
function Object:SetTexture(t) plain(t); self.texture = t end
function Object:SetTexCoord(...) plain(...); self.coords = {...} end
-- Text: a secret argument is accepted; the shown text is then marked secret.
function Object:SetFormattedText(fmt, ...)
  for i = 1, select("#", ...) do
    if issecretvalue((select(i, ...))) then
      self.text, self.secretText = "<secret " .. fmt .. ">", true
      return
    end
  end
  self.text, self.secretText = string.format(fmt, ...), false
end
function Object:GetStringWidth()
  if self.secretText then return (self.size or 10) * 4 end
  return #(self.text or "") * (self.size or 10) * .55
end
function Object:SetAllPoints(rel) plain(rel); self.points = {{"ALL", rel}} end
function Object:SetPoint(point, rel, relPoint, x, y) plain(point, rel, relPoint, x, y); self.points[#self.points + 1] = {point, rel, relPoint or point, x or 0, y or 0} end
function Object:ClearAllPoints() self.points = {} end
function Object:SetWidth(w) plain(w); self.width = w end
function Object:SetHeight(h) plain(h); self.height = h end
function Object:SetFrameStrata(strata) plain(strata); self.strata = strata end
function Object:EnableMouse(on) plain(on); self.mouse = on; if on then mouseEnabled = true end end
-- EnableKeyboard is a protected function on this client: an addon must not call it.
function Object:EnableKeyboard() error("EnableKeyboard is protected") end
function Object:SetShadowColor(r, g, b, a) plain(r, g, b, a); self.shadowColor = {r, g, b, a} end
function Object:SetShadowOffset(x, y) plain(x, y); self.shadowOffset = {x, y} end
function Object:SetAlpha(a) plain(a); assert(type(a) == "number" and a >= 0 and a <= 1); self.alpha, self.alphaMode, self.alphaFlag = a, "plain", nil end
function Object:SetAlphaFromBoolean(flag, yes, no)
  plain(yes, no)
  assert(issecretvalue(flag) or type(flag) == "boolean")
  assert(type(yes) == "number" and yes >= 0 and yes <= 1 and type(no) == "number" and no >= 0 and no <= 1)
  self.alphaMode, self.alphaFlag, self.alphaTrue, self.alphaFalse, self.clientDriven = "flag", flag, yes, no, true
end
function Object:SetStatusBarTexture(t) plain(t); self.barTexture = t end
function Object:SetStatusBarColor(r, g, b, a) plain(r, g, b, a); self.color = {r, g, b, a} end
function Object:SetColorTexture(r, g, b, a) plain(r, g, b, a); self.color = {r, g, b, a} end
function Object:SetMinMaxValues(lo, hi) plain(lo, hi); self.min, self.max = lo, hi end
function Object:SetValue(v)
  assert(issecretvalue(v) or type(v) == "number")
  if self.kind == "Slider" then
    plain(v)
    if v < self.min then v = self.min elseif v > self.max then v = self.max end
    if v == self.value then return end
    self.value = v
    if self.scripts.OnValueChanged then self.scripts.OnValueChanged(self, v, false) end
    return
  end
  self.value = v
end
function Object:GetValue() return self.value end
function Object:SetValueStep(step) self.step = step end
function Object:SetObeyStepOnDrag(on) self.obeyStep = on end
function Object:SetThumbTexture(t) self.thumb = t end
function Object:SetChecked(on) plain(on); self.checked = on and true or false end
function Object:GetChecked() return self.checked == true end
function Object:SetMovable(on) self.movable = on end
function Object:SetClampedToScreen(on) self.clamped = on end
function Object:RegisterForDrag(...) self.drag = {...} end
function Object:StartMoving() self.moving = true end
function Object:StopMovingOrSizing() self.moving = false end
function Object:Enable() self.enabled = true end
function Object:Disable() self.enabled = false end
function Object:IsEnabled() return self.enabled ~= false end
-- A user click: CheckButtons toggle first, like the client.
function Object:Click()
  if self.enabled == false then return end
  if self.kind == "CheckButton" then self.checked = not self.checked end
  if self.scripts.OnClick then self.scripts.OnClick(self, "LeftButton", true) end
end
function Object:SetOrientation(o) plain(o); self.orientation = o end
function Object:SetReverseFill(r) plain(r); self.reverse = r end
function Object:SetText(t)
  if issecretvalue(t) then self.text, self.secretText = "<secret>", true return end
  self.text, self.secretText = t, false
end
function Object:CreateTexture() local t = object("Texture", self); return t end
function Object:CreateFontString() local t = object("FontString", self); return t end
function Object:CreateAnimationGroup()
  local group = {owner = self, playing = false, plays = 0}
  function group:SetLooping(mode) self.looping = mode end
  function group:CreateAnimation(kind)
    local anim = {kind = kind}
    function anim:SetFromAlpha(a) self.from = a end
    function anim:SetToAlpha(a) self.to = a end
    function anim:SetDuration(d) self.duration = d end
    self.anim = anim
    return anim
  end
  function group:Play() self.playing = true; self.plays = self.plays + 1 end
  function group:Stop() self.playing = false end
  function group:IsPlaying() return self.playing end
  groups[#groups + 1] = group
  created = created + 1
  return group
end
SlashCmdList, UISpecialFrames = {}, {}
-- The client's Escape handling: hides every shown frame named in UISpecialFrames.
function CloseSpecialWindows()
  local closed = false
  for _, name in ipairs(UISpecialFrames) do
    local f = _G[name]
    if f and f.shown then f:Hide(); closed = true end
  end
  return closed
end
buildInfo = {"1.60.1", "71542", "Dec 1 2026", 16001}
function GetBuildInfo() return unpack(buildInfo) end
addonVersion = "0.1.0"
C_AddOns = {GetAddOnMetadata = function(name, field)
  assert(name == "DevilForever_ThreatMeter" and field == "Version")
  return addonVersion
end}
instanceInfo = {"Somewhere", "party"}
function GetInstanceInfo() return instanceInfo[1], give(instanceInfo[2], "instance") end
targetClass, targetLevel = "elite", 62
function UnitClassification(token) assert(token == "target"); return give(targetClass, "classification") end
function UnitLevel(token) assert(token == "target"); return give(targetLevel, "level") end
function CreateFrame(kind, name, parent)
  local f = object(kind, parent)
  f.name = name
  if name then _G[name] = f end
  frames[#frames + 1] = f
  return f
end
RAID_CLASS_COLORS = {WARRIOR = {r = .78, g = .61, b = .43}, MAGE = {r = .41, g = .8, b = .94},
  PRIEST = {r = 1, g = 1, b = 1}, ROGUE = {r = 1, g = .96, b = .41}, HUNTER = {r = .67, g = .83, b = .45}}
-- UI units: the UI is 768 / scale units high; one unit is physical height / 768 * scale pixels.
screen = {w = 3840, h = 2160, scale = .64}
UIParent = object("Frame")
function UIParent:GetHeight() return 768 / screen.scale end
function UIParent:GetWidth() return 768 / screen.scale * screen.w / screen.h end
function pixelsPerUnit() return screen.h / 768 * screen.scale end
function PlaySound(kit, channel) sounds[#sounds + 1] = {kit = kit, channel = channel, at = now} end
-- What a frame shows: 0 when it or a parent is hidden, else its alpha (a flag resolved).
secretReal = setmetatable({}, {__mode = "k"})
function shownAlpha(f)
  local alpha = 1
  while f and f ~= UIParent do
    if not f.shown then return 0 end
    local a = f.alpha
    if f.alphaMode == "flag" then
      local real = secretReal[f.alphaFlag]
      if real == nil then real = f.alphaFlag end
      a = real and f.alphaTrue or f.alphaFalse
    end
    alpha = alpha * a
    f = f.parent
  end
  return alpha
end
-- Fill share of a status bar as the client would draw it.
function fill(bar)
  local v = bar.value
  if issecretvalue(v) then v = secretReal[v] end
  if type(v) ~= "number" then return 0 end
  local share = (v - bar.min) / (bar.max - bar.min)
  if share < 0 then return 0 elseif share > 1 then return 1 end
  return share
end
function fire(event, ...)
  for _, f in ipairs(frames) do
    if f.events[event] and f.scripts.OnEvent then f.scripts.OnEvent(f, event, ...) end
  end
end
function tick(dt)
  now = now + dt
  for _, f in ipairs(frames) do
    if f.shown and f.scripts.OnUpdate then f.scripts.OnUpdate(f, dt) end
  end
end

-- Fake secrets: one shared metatable, so two secrets compared with == also fail.
local function boom(op) return function() error("secret value used: " .. op, 2) end end
local template = newproxy(true)
local meta = getmetatable(template)
for _, op in ipairs({"__add", "__sub", "__mul", "__div", "__mod", "__pow", "__unm", "__concat",
                     "__len", "__lt", "__le", "__eq", "__call", "__index", "__newindex", "__tostring"}) do
  meta[op] = boom(op)
end
meta.__metatable = "secret"
secretLabel = setmetatable({}, {__mode = "k"})
secretChecks = setmetatable({}, {__mode = "k"})
issued = {}
function makeSecret(label, real)
  local p = newproxy(template)
  secretLabel[p] = label
  if real ~= nil then secretReal[p] = real end
  issued[#issued + 1] = p
  return p
end
function issecretvalue(v)
  if type(v) == "userdata" and secretLabel[v] then
    secretChecks[v] = (secretChecks[v] or 0) + 1
    return true
  end
  return false
end
-- Every secret handed out since the last call was checked (raw % and event units are never looked at).
local unchecked = {rawpct = true, eventunit = true}
function allChecked()
  for i = 1, #issued do
    local p = issued[i]
    if not unchecked[secretLabel[p]] and not secretChecks[p] then return false, secretLabel[p] end
  end
  issued = {}
  return true
end

S, A, E = {"secret"}, {"absent"}, {"error"}
-- SV(x): a secret whose hidden value is x (the stub client can draw it).
function SV(x) return {secretValue = x} end
function give(v, label)
  if v == S then return makeSecret(label) end
  if type(v) == "table" and v.secretValue ~= nil then return makeSecret(label, v.secretValue) end
  if v == A then return nil end
  return v
end

group = {inGroup = false, inRaid = false, size = 1}
function IsInGroup() return group.inGroup end
function IsInRaid() return group.inRaid end
function GetNumGroupMembers() return group.size end

-- units[token] = {id, exists, name, class, role, mainTank, threat}
-- threat = {isTanking, status, scaled, rawPct, raw} with S / A markers, "NONE" (no return) or "ERR".
calls = {}
units = {}
function unit(token, fields)
  local u = {exists = true, name = token, class = "WARRIOR", role = "DAMAGER", id = token}
  for k, v in pairs(fields or {}) do u[k] = v end
  units[token] = u
  return u
end
target = {exists = true, attackable = true, dead = false, guid = "Creature-1", of = nil}
situation = 0
compareSecret = false
identityFault = nil

function UnitDetailedThreatSituation(token, mob)
  assert(mob == "target", "threat asked for " .. tostring(mob))
  calls[token] = (calls[token] or 0) + 1
  local u = units[token]
  if not u or not u.exists or not u.threat or u.threat == "NONE" then return end
  local t = u.threat
  if t == "ERR" then error("threat refused") end
  return give(t[1], "tanking"), give(t[2], "status"), give(t[3], "scaled"), give(t[4], "rawpct"), give(t[5], "raw")
end
function UnitThreatSituation(token, mob)
  assert(token == "player" and mob == nil)
  return give(situation, "situation")
end
local function identity(token, field)
  if identityFault == "error" then error("identity refused") end
  local u = units[token]
  if not u or not u.exists then return nil end
  if identityFault == "secret" then return makeSecret(field) end
  return u[field]
end
function UnitName(token) return identity(token, "name") end
function UnitClass(token)
  local class = identity(token, "class")
  if class == nil then return end
  return "Class", class, 1
end
function UnitGroupRolesAssigned(token)
  local u = units[token]
  if u and u.role == S then return makeSecret("role") end
  return identity(token, "role") or "NONE"
end
function GetPartyAssignment(kind, token)
  assert(kind == "MAINTANK")
  local u = units[token]
  return u and u.mainTank or false
end
local function idOf(token)
  if token == "targettarget" then return target.of end
  local u = units[token]
  return u and u.exists and u.id or nil
end
function UnitIsUnit(a, b)
  if compareSecret then return makeSecret("compare") end
  local x, y = idOf(a), idOf(b)
  return x ~= nil and x == y
end
function UnitExists(token)
  if token == "target" then return give(target.exists, "exists") end
  local u = units[token]
  return u ~= nil and u.exists == true
end
function UnitCanAttack(a, b) return give(target.attackable, "attackable") end
function UnitIsDeadOrGhost(token)
  if token == "target" then return give(target.dead, "dead") end
  local u = units[token]
  return give(u and u.dead or false, "dead")
end
function UnitGUID(token)
  if token == "target" then return give(target.guid, "guid") end
  return nil
end
form = 0
function GetShapeshiftFormID() return give(form, "form") end
formIndex = 0
function GetShapeshiftForm() return formIndex end
auraSecret = false
fury = false
C_Secrets = {ShouldSpellAuraBeSecret = function(id) assert(id == 25780); return give(auraSecret, "aurasecret") end}
C_UnitAuras = {GetPlayerAuraBySpellID = function(id)
  assert(id == 25780)
  if fury == S then return makeSecret("aura") end
  return fury and {spellId = id} or nil
end}

-- Every table reachable from the addon global and the saved variables: no secret key, and no
-- secret value outside the draw fields (none at all when strict).
local drawFields = {tankingSecret = true, scaledSecret = true, rawSecret = true, nameSecret = true,
                    redFlag = true, dangerSecret = true, value = true, alphaFlag = true}
function leak(strict)
  local seen = {}
  local function walk(t, path)
    if seen[t] then return nil end
    seen[t] = true
    for k, v in pairs(t) do
      if issecretvalue(k) then return path .. "[secret key]" end
      if issecretvalue(v) then
        if strict or not drawFields[k] then return path .. "." .. tostring(k) end
      elseif type(v) == "table" then
        local found = walk(v, path .. "." .. tostring(k))
        if found then return found end
      end
    end
    return nil
  end
  return walk(DevilForever_ThreatMeter, "TM") or (type(DevilForever_ThreatMeterDB) == "table" and walk(DevilForever_ThreatMeterDB, "DB")) or nil
end
'''


DETAILS = COLLECTION / "AddOns/Details"

DETAILS_STUB = r'''
bit = {band = function(a, b)
  local r, p = 0, 1
  while a > 0 and b > 0 do
    if a % 2 == 1 and b % 2 == 1 then r = r + p end
    a, b, p = math.floor(a / 2), math.floor(b / 2), p * 2
  end
  return r
end}
C_Spell = {}
-- The client's xpcall passes extra arguments to the function (Lua 5.1's does not).
local rawxpcall = xpcall
function xpcall(f, handler, ...)
  local n, args = select("#", ...), {...}
  return rawxpcall(function() return f(unpack(args, 1, n)) end, handler)
end
detailsErrors, printed = {}, {}
function geterrorhandler() return function(msg) detailsErrors[#detailsErrors + 1] = tostring(msg); return msg end end
function debugstack() return "" end
function print(...) local t = {} for i = 1, select("#", ...) do t[#t + 1] = tostring((select(i, ...))) end printed[#printed + 1] = table.concat(t, " ") end
media = {font = {["Arial Narrow"] = "Fonts\\ARIALN.TTF", ["Friz"] = "Fonts\\FRIZQT__.TTF"},
         statusbar = {["Details D'ictum"] = "Interface\\AddOns\\Details\\images\\bar4", ["Flat"] = "Interface\\Flat"}}
local libs = {
  ["AceLocale-3.0"] = {GetLocale = function() return setmetatable({}, {__index = function(_, k) return k end}) end},
  ["LibSharedMedia-3.0"] = {Fetch = function(self, kind, name) return media[kind] and media[kind][name] end},
}
LibStub = setmetatable({}, {__call = function(_, name) return libs[name] end})
Details = {}
Details.__index = Details
_detalhes = Details
Details.RaidTables = {Plugins = {}, Menu = {}, NameTable = {}, PluginsInUse = {}}
Details.SoloTables = {Plugins = {}, Menu = {}, NameTable = {}}
Details.ToolBar = {Plugins = {}, Menu = {}, NameTable = {}}
Details.StatusBar = {Plugins = {}, Menu = {}, NameTable = {}}
Details.PluginsGlobalNames, Details.PluginsLocalizedNames, Details.plugin_database = {}, {}, {}
Details.realversion, Details.tabela_instancias = 172, {}
Details._detalhes_props = {MODO_RAID = 4, MODO_ALONE = 1}
detailsMessages = {}
function Details:Msg(...) detailsMessages[#detailsMessages + 1] = table.concat({tostringall and tostringall(...) or tostring((...))}, " ") end
Details.DelayMsg = Details.Msg
function Details:ChangeIcon(icon) self.icon = icon end
function makeInstance(id, w, h, rowHeight, fontSize)
  local base = CreateFrame("Frame", nil, UIParent)
  base:SetSize(w, h)
  base:SetFrameLevel(5)
  local inst = setmetatable({meu_id = id, ativa = true, baseframe = base, bgframe = CreateFrame("Frame", nil, base),
    row_info = {height = rowHeight, font_size = fontSize, font_face = "Arial Narrow", font_face_file = "Fonts\\ARIALN.TTF",
      texture = "Details D'ictum", texture_file = "Interface\\AddOns\\Details\\images\\bar4", textL_outline = true,
      space = {left = 3, right = -5, between = 1}}}, Details)
  Details.tabela_instancias[id] = inst
  return inst
end
'''


def details_source(path, first=None, last=None, signature=None):
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    text = "\n".join(lines[(first or 1) - 1:last])
    if signature:
        assert signature in text, (path, signature)
    return text


def load_details(runtime):
    """Details stub plus the real plugin, event, error and instance functions the plugin goes through."""
    runtime.execute(DETAILS_STUB)
    run_chunk = runtime.eval("function(text, name, ...) return assert(loadstring(text, '@' .. name))(...) end")
    details222 = runtime.eval("{}")
    run_chunk(details_source(DETAILS / "classes/class_error.lua"), "class_error.lua", "Details", details222)
    run_chunk(details_source(DETAILS / "functions/events.lua"), "events.lua", "Details", details222)
    run_chunk(details_source(DETAILS / "core/plugins.lua"), "plugins.lua", "Details", details222)
    run_chunk(details_source(DETAILS / "core/plugins_raid.lua"), "plugins_raid.lua", "Details", details222)
    for first, last, signature in ((92, 103, "function Details:InstanceCall"), (1163, 1165, "function Details:GetInstance"),
                                   (1196, 1198, "function Details:GetId"), (1435, 1437, "function Details:IsAtiva"),
                                   (2687, 2689, "function Details:GetSize")):
        run_chunk(details_source(DETAILS / "classes/class_instance.lua", first, last, signature), "class_instance.lua",
                  "Details", details222)


def toc_files():
    lines = (ADDON / "DevilForever_ThreatMeter.toc").read_text(encoding="utf-8-sig").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def session(setup=None, saved=None, addon=True):
    """Fresh client with Details and the addon loaded and the world entered; setup runs before the files."""
    runtime = LuaRuntime(unpack_returned_tuples=True)
    runtime.execute(STUB)
    load_details(runtime)
    runtime.execute('unit("player", {id = "me", class = "MAGE"})')
    if saved:
        runtime.execute(saved)
    if setup:
        runtime.execute(setup)
    if not addon:
        return runtime
    namespace = runtime.eval("{}")
    for name in toc_files():
        chunk = runtime.eval("function(text, name) return assert(loadstring(text, '@' .. name)) end")(
            (ADDON / name).read_text(encoding="utf-8-sig"), name)
        chunk(ADDON_NAME, namespace)
    runtime.execute('fire("ADDON_LOADED", "%s"); fire("PLAYER_LOGIN"); fire("PLAYER_ENTERING_WORLD")' % ADDON_NAME)
    return runtime


PARTY = '''
group.inGroup, group.inRaid, group.size = true, false, 3
unit("party1", {id = "p1", class = "PRIEST", role = "HEALER"})
unit("party2", {id = "p2", class = "ROGUE", role = "DAMAGER"})
'''


def lua(runtime, code):
    return runtime.execute(code)


def fight(runtime):
    """Enter combat and run one full pass."""
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED"); tick(.5)')


def step(runtime):
    lua(runtime, "tick(.5)")


def result(runtime):
    out = runtime.globals().DevilForever_ThreatMeter.result
    return out


def clean(runtime):
    found = runtime.eval("leak(false)")
    assert found is None, "secret kept in %s" % found
    ok = runtime.eval("{allChecked()}")
    assert ok[1], "secret not checked first: %s" % ok[2]


def check_load():
    files = toc_files()
    assert files == ["Locale.lua", "Settings.lua", "Reader.lua", "Judge.lua", "Alert.lua", "Meter.lua", "Options.lua",
                     "Diag.lua", "Main.lua"], files
    for name in files:
        assert (ADDON / name).is_file(), name
    toc = (ADDON / "DevilForever_ThreatMeter.toc").read_text(encoding="utf-8-sig")
    for line in ("## Interface: 16001", "## Dependencies: Details", "## SavedVariables: DevilForever_ThreatMeterDB"):
        assert line in toc, line
    runtime = session()
    g = runtime.globals()
    db = g.DevilForever_ThreatMeterDB
    assert db.schema == 1 and db.settings.threshold == 80 and db.settings.enabled is True
    assert db.settings.sound is False and db.settings.role == "auto" and db.settings.tint is True
    assert g.DevilForever_ThreatMeter.L.ROLE_TANK == "탱커"
    names = runtime.eval("(function() local n = {} for k in pairs(_G) do n[#n + 1] = k end return n end)()")
    stub = session(addon=False)
    before = set(stub.eval("(function() local n = {} for k in pairs(_G) do n[k] = true end return n end)()").keys())
    added = {name for name in names.values() if name not in before}
    assert added == {"DevilForever_ThreatMeter", "DevilForever_ThreatMeterDB", "DevilForever_ThreatMeterPlugin",
                     "DETAILS_PLUGIN_DEVIL_THREAT", "SLASH_DFTHREAT1"}, added
    english = session(setup='locale = "enUS"')
    assert english.globals().DevilForever_ThreatMeter.L.ROLE_TANK == "Tank"
    # Saved data: wrong types replaced, out-of-range clamped, unknown keys kept.
    repaired = session(saved='DevilForever_ThreatMeterDB = {schema = 0, keep = 1, diag = 5, settings = '
                             '{threshold = "high", strength = 9, role = "healer", sound = 1, extra = "x", tint = false}}')
    db = repaired.globals().DevilForever_ThreatMeterDB
    s = db.settings
    assert db.schema == 1 and db.keep == 1 and repaired.eval("type(DevilForever_ThreatMeterDB.diag)") == "table"
    assert s.threshold == 80 and s.strength == 2 and s.role == "auto" and s.sound is False
    assert s.extra == "x" and s.tint is False
    nan = session(saved="DevilForever_ThreatMeterDB = {settings = {threshold = 0/0, strength = 1/0}}")
    s = nan.globals().DevilForever_ThreatMeterDB.settings
    assert s.threshold == 80 and s.strength == 1
    print("PASS load: toc lists the nine present files in order; own globals only (addon, saved data, plugin frame, plugin, slash); defaults; enUS/koKR; "
          "saved data repaired (wrong types, NaN, inf, out of range), unknown keys kept")


THRESHOLD_UP = [(0, None), (77.9, None), (78, None), (79.9, None), (79.99, None), (80, 80), (99.9, 99.9), (100, 100)]
THRESHOLD_DOWN = [(99.9, 99.9), (80, 80), (79.99, 80), (79.9, 80), (78, 80), (77.9, None), (0, None)]


def set_player(runtime, scaled, tanking=False, status=1, raw=1000):
    lua(runtime, "units.player.threat = {%s, %s, %s, %s, %s}" % (
        to_lua(tanking), to_lua(status), to_lua(scaled), to_lua(scaled), to_lua(raw)))


def to_lua(value):
    if value is True:
        return "true"
    if value is False:
        return "false"
    if value is None:
        return "nil"
    if isinstance(value, str):
        return value
    return repr(value)


def expect_danger(runtime, value, label):
    out = result(runtime)
    if value is None:
        assert out.stage == "safe" and out.danger == "none" and out.dangerValue == 0, (label, out.stage, out.dangerValue)
    else:
        assert out.stage == "danger" and out.danger == "plain", (label, out.stage)
        assert abs(out.dangerValue - value) < 1e-9, (label, out.dangerValue)


def check_threshold():
    runtime = session(PARTY)
    set_player(runtime, 0)
    fight(runtime)
    for value, expected in THRESHOLD_UP + THRESHOLD_DOWN:
        set_player(runtime, value)
        step(runtime)
        expect_danger(runtime, expected, ("dps", value))
    # 78-80 band: no flicker in either direction.
    for value in (79.99, 78.5, 79, 78, 79.9):
        set_player(runtime, value)
        step(runtime)
        expect_danger(runtime, None, ("below, not latched", value))
    set_player(runtime, 80)
    step(runtime)
    for value in (78, 79.99, 78.01, 79.5, 78):
        set_player(runtime, value)
        step(runtime)
        expect_danger(runtime, 80, ("latched", value))
    set_player(runtime, 77.99)
    step(runtime)
    expect_danger(runtime, None, "released")
    # Other thresholds from the settings.
    for threshold in (60, 95):
        set_player(runtime, 0)
        lua(runtime, "DevilForever_ThreatMeter.Settings:Set('threshold', %d)" % threshold)
        lua(runtime, 'target.guid = "Creature-T%d"; fire("PLAYER_TARGET_CHANGED")' % threshold)
        for value, expected in ((threshold - 0.01, None), (threshold, threshold), (threshold - 2, threshold),
                                (threshold - 2.01, None)):
            set_player(runtime, value)
            step(runtime)
            expect_danger(runtime, expected, (threshold, value))
    # Healer: same as damage.
    healer = session(PARTY + 'units.player.role = "HEALER"')
    set_player(healer, 85)
    fight(healer)
    assert healer.globals().DevilForever_ThreatMeter.role == "healer"
    expect_danger(healer, 85, "healer")
    clean(runtime)
    print("PASS threshold: 0/77.9/78/79.9/79.99/80/99.9/100 up and down, release below threshold-2, "
          "no flicker in 78-80, thresholds 60 and 95, healer as damage")


KINDS = ("R", "S", "A")
HOLDER_VALUES = ("true", "3", "100", "100", "5000")
CHASER_VALUES = ("false", "1", "85", "85", "4000")


def oracle(role, kinds, values):
    tanking, status, scaled = kinds[0], kinds[1], kinds[2]
    holding = values is HOLDER_VALUES
    on_list = any(k in ("R", "S") for k in kinds[:3])
    holder = None
    if on_list:
        if (tanking == "R" and holding) or (status == "R" and holding):
            holder = True
        elif tanking == "R" or status == "R":
            holder = False
        elif tanking == "S":
            holder = "secret"
    red, danger, value, invert = "none", "none", 0, False
    if role == "damage":
        if holder is True:
            red = "plain"
        elif holder == "secret":
            red = "secret"
        if on_list and scaled == "R":
            danger, value = "plain", float(values[2])
        elif on_list and scaled == "S":
            danger = "secret"
    else:
        # The other member (DAMAGER) reads 85 and never holds; the player never held this target.
        if holder is True:
            danger, value = "plain", 85.0
        elif holder == "secret":
            red, invert = "secret", True
    if red == "plain":
        danger, value, stage = "none", 0, "red"
    elif danger == "plain" and red == "none":
        stage = "danger"
    elif red == "secret" or danger != "none":
        stage = "client"
    else:
        stage = "safe"
    return stage, red, danger, value, invert


def check_combinations():
    cases = 0
    for role in ("damage", "tank"):
        setup = PARTY + 'units.party1.role = "DAMAGER"'
        runtime = session(setup + "\nform = %d" % (18 if role == "tank" else 0) +
                          ('\nunits.player.class = "WARRIOR"; units.player.role = "NONE"' if role == "tank" else ""))
        lua(runtime, 'units.party1.threat = {false, 1, 85, 85, 4000}')
        fight(runtime)
        assert runtime.globals().DevilForever_ThreatMeter.role == role
        for values in (HOLDER_VALUES, CHASER_VALUES):
            for kinds in itertools.product(KINDS, repeat=5):
                cells = [values[i] if k == "R" else k for i, k in enumerate(kinds)]
                cases += 1
                lua(runtime, 'target.guid = "Creature-%d"; units.player.threat = {%s}; fire("PLAYER_TARGET_CHANGED")'
                    % (cases, ", ".join(cells)))
                step(runtime)
                out = result(runtime)
                stage, red, danger, value, invert = oracle(role, kinds, values)
                got = (out.stage, out.red, out.danger, out.dangerValue, out.redInvert)
                assert got == (stage, red, danger, value, invert), (role, kinds, values[0], got)
                if red == "secret":
                    assert runtime.eval("issecretvalue(DevilForever_ThreatMeter.result.redFlag)")
                if danger == "secret":
                    assert runtime.eval("issecretvalue(DevilForever_ThreatMeter.result.dangerSecret)")
                clean(runtime)
        for whole in ('"NONE"', '"ERR"'):
            cases += 1
            lua(runtime, 'target.guid = "Creature-%d"; units.player.threat = %s; fire("PLAYER_TARGET_CHANGED")' % (cases, whole))
            step(runtime)
            assert result(runtime).stage == "safe", (role, whole)
            clean(runtime)
        # Identity and comparison answers secret or refused on every row.
        for fault in ('identityFault = "secret"', 'identityFault = "error"', "compareSecret = true"):
            cases += 1
            lua(runtime, fault + '; units.player.threat = {S, S, S, S, S}; units.party1.threat = {S, S, S, S, S}')
            lua(runtime, 'DevilForever_ThreatMeter.Reader:Invalidate(); target.guid = "Creature-%d"; fire("PLAYER_TARGET_CHANGED")' % cases)
            step(runtime)
            clean(runtime)
            lua(runtime, "identityFault = nil; compareSecret = false")
    # Target answers secret: kept reading, never branched on.
    runtime = session(PARTY)
    lua(runtime, "target.exists, target.attackable, target.dead, target.guid = S, S, S, S")
    set_player(runtime, 90)
    fight(runtime)
    expect_danger(runtime, 90, "target answers secret")
    clean(runtime)
    print("PASS mixed values: %d cases: every readable/secret/absent combination of the five returns "
          "for damage and tank, holder and chaser values, no return, error, secret or refused identity, "
          "secret unit comparison, secret target answers; every secret checked first, none kept outside "
          "the draw fields" % (cases + 1))


def check_aggro_elsewhere():
    runtime = session(PARTY)
    lua(runtime, "target.exists = false; situation = 2")
    fight(runtime)
    assert result(runtime).stage == "red"
    lua(runtime, "situation = 1")
    step(runtime)
    assert result(runtime).stage == "safe"
    lua(runtime, "target.exists = true; target.attackable = false; situation = 3")
    step(runtime)
    assert result(runtime).stage == "red"
    lua(runtime, "target.attackable = true; units.player.threat = 'NONE'")
    step(runtime)
    assert result(runtime).stage == "red", "target not on our list, aggro from another mob"
    lua(runtime, "situation = S")
    step(runtime)
    assert result(runtime).stage == "safe"
    # Target's target is a second holder source.
    lua(runtime, "situation = 0; units.player.threat = {S, S, 50, 50, 10}; target.of = 'me'")
    step(runtime)
    assert result(runtime).stage == "red" and result(runtime).red == "plain"
    clean(runtime)
    print("PASS damage RED from UnitThreatSituation without a target, off list or with a non-attackable target; "
          "secret situation ignored; target's target as holder source")


def check_roles():
    def role(setup, setting="auto"):
        runtime = session(setup)
        return runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("%s")' % setting), runtime
    cases = [
        ('units.player.role = "TANK"', "damage", "damage"),
        ('units.player.role = "DAMAGER"', "tank", "tank"),
        ('units.player.role = "TANK"', "auto", "tank"),
        ('units.player.role = "HEALER"', "auto", "healer"),
        ('units.player.role = "DAMAGER"; units.player.class = "WARRIOR"; form = 18', "auto", "damage"),
        ('units.player.role = "NONE"; units.player.class = "WARRIOR"; form = 18', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "WARRIOR"; form = 17', "auto", "damage"),
        ('units.player.role = "NONE"; units.player.class = "DRUID"; form = 5', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "DRUID"; form = 8', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "DRUID"; form = 1', "auto", "damage"),
        ('units.player.role = S; units.player.class = "WARRIOR"; form = 18', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "WARRIOR"; form = S', "auto", "damage"),
        ('units.player.role = "NONE"; units.player.class = "WARRIOR"; GetShapeshiftFormID = nil; formIndex = 2', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "DRUID"; GetShapeshiftFormID = nil; formIndex = 1', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "PALADIN"; fury = true', "auto", "tank"),
        ('units.player.role = "NONE"; units.player.class = "PALADIN"; fury = false', "auto", "damage"),
        ('units.player.role = "NONE"; units.player.class = "MAGE"; fury = true; form = 18', "auto", "damage"),
    ]
    for setup, setting, expected in cases:
        got, runtime = role(setup, setting)
        assert got == expected, (setup, setting, got)
        clean(runtime)
    # Righteous Fury remembered while its aura is secret.
    got, runtime = role('units.player.role = "NONE"; units.player.class = "PALADIN"; fury = true')
    lua(runtime, "auraSecret = true; fury = false")
    assert runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("auto")') == "tank"
    lua(runtime, "auraSecret = S")
    assert runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("auto")') == "tank"
    lua(runtime, "auraSecret = false; fury = S")
    assert runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("auto")') == "tank"
    lua(runtime, "fury = false")
    assert runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("auto")') == "damage"
    lua(runtime, "auraSecret = true; fury = true")
    assert runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("auto")') == "damage"
    clean(runtime)
    # The role setting drives the pass.
    runtime = session(PARTY + 'units.player.role = "NONE"')
    fight(runtime)
    assert runtime.globals().DevilForever_ThreatMeter.role == "damage"
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('role', 'tank')")
    assert runtime.globals().DevilForever_ThreatMeter.role == "tank"
    print("PASS roles: %d cases: setting wins, assigned TANK/HEALER/DAMAGER, Defensive Stance 18, Bear 5, "
          "Dire Bear 8, stance index fallback, Righteous Fury read while not secret and remembered while "
          "secret, secret role or form, setting drives the pass" % (len(cases) + 6))


TANK = PARTY + '''
units.player.class = "WARRIOR"; units.player.role = "TANK"
units.party1.role = "DAMAGER"; units.party2.role = "DAMAGER"
units.player.threat = {true, 3, 100, 100, 9000}
units.party1.threat = {false, 1, 10, 10, 900}
units.party2.threat = {false, 1, 10, 10, 900}
'''

HOLD = "units.player.threat = {true, 3, 100, 100, 9000}"
LOSE = "units.player.threat = {false, 1, 90, 90, 8000}"


def tank_state(runtime, code):
    lua(runtime, code)
    step(runtime)
    return result(runtime).stage


def check_tank():
    runtime = session(TANK)
    fight(runtime)
    assert runtime.globals().DevilForever_ThreatMeter.role == "tank"
    assert result(runtime).stage == "safe"
    for value, expected in ((79.99, None), (80, 80), (85, 85), (78.5, 80), (77.9, None)):
        lua(runtime, "units.party1.threat = {false, 1, %s, %s, 800}" % (value, value))
        step(runtime)
        expect_danger(runtime, expected, ("chaser", value))
    # Lost to a damage dealer: RED until regained.
    assert tank_state(runtime, LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}") == "red"
    assert result(runtime).redStarted is True
    step(runtime)
    assert result(runtime).stage == "red" and result(runtime).redStarted is False
    assert tank_state(runtime, HOLD + "; units.party1.threat = {false, 1, 50, 50, 500}") == "safe"
    # Lost to another known tank: no RED; that tank then loses it to a damage dealer: RED.
    lua(runtime, 'units.party2.role = "TANK"')
    lua(runtime, "DevilForever_ThreatMeter.Reader:Invalidate()")
    assert tank_state(runtime, LOSE + "; units.party2.threat = {true, 3, 100, 100, 9500}") == "safe"
    assert tank_state(runtime, "units.party2.threat = {false, 1, 90, 90, 9000}; "
                               "units.party1.threat = {true, 3, 100, 100, 9900}") == "red"
    # Main tank counts as a tank in a raid.
    raid = session('''
group.inGroup, group.inRaid, group.size = true, true, 3
unit("raid1", {id = "r1", role = "NONE", mainTank = true})
unit("raid2", {id = "me"})
unit("raid3", {id = "r3", role = "DAMAGER"})
units.player.class = "WARRIOR"; units.player.role = "TANK"
units.player.threat = {true, 3, 100, 100, 9000}
''')
    fight(raid)
    assert tank_state(raid, LOSE + "; units.raid1.threat = {true, 3, 100, 100, 9500}") == "safe"
    assert tank_state(raid, HOLD + "; units.raid1.threat = {false, 1, 50, 50, 500}") == "safe"
    assert tank_state(raid, LOSE + "; units.raid3.threat = {true, 3, 100, 100, 9500}; units.raid1.threat = 'NONE'") == "red"
    clean(raid)
    # Holder whose role cannot be told: RED.
    for holder_role in ('"NONE"', "S"):
        runtime = session(TANK)
        fight(runtime)
        lua(runtime, "units.party1.role = %s; DevilForever_ThreatMeter.Reader:Invalidate()" % holder_role)
        assert tank_state(runtime, LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}") == "red", holder_role
        clean(runtime)
    # Holder unknown (others secret): RED.
    runtime = session(TANK)
    fight(runtime)
    assert tank_state(runtime, LOSE + "; units.party1.threat = {S, S, S, S, S}; units.party2.threat = {S, S, S, S, S}") == "red"
    clean(runtime)
    # Never held this target: no RED unless a readable non-tank holds it.
    runtime = session(TANK + LOSE)
    fight(runtime)
    assert result(runtime).stage == "safe"
    assert tank_state(runtime, "units.party1.threat = {true, 3, 100, 100, 9500}") == "red"
    lua(runtime, 'units.party1.role = "NONE"; DevilForever_ThreatMeter.Reader:Invalidate()')
    assert tank_state(runtime, 'target.guid = "Creature-2"; fire("PLAYER_TARGET_CHANGED")') == "safe"
    lua(runtime, 'units.party1.role = "TANK"; DevilForever_ThreatMeter.Reader:Invalidate()')
    assert tank_state(runtime, 'target.guid = "Creature-3"; fire("PLAYER_TARGET_CHANGED")') == "safe"
    # Target change ends the RED; tabbing back to a held GUID brings it back.
    runtime = session(TANK)
    fight(runtime)
    assert tank_state(runtime, LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}") == "red"
    assert tank_state(runtime, 'units.party1.threat = {false, 1, 50, 50, 500}; target.guid = "Creature-9"; '
                               'fire("PLAYER_TARGET_CHANGED")') == "safe"
    assert tank_state(runtime, 'units.party1.threat = {true, 3, 100, 100, 9500}; target.guid = "Creature-1"; '
                               'fire("PLAYER_TARGET_CHANGED")') == "red"
    # GUID secret: the memory lasts only until the next target change.
    runtime = session(TANK + "target.guid = S")
    fight(runtime)
    assert tank_state(runtime, LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}") == "red"
    unknown_holder = "units.party1.threat = {S, S, S, S, S}; units.party2.threat = {S, S, S, S, S}"
    assert tank_state(runtime, unknown_holder) == "red"
    assert tank_state(runtime, unknown_holder + '; fire("PLAYER_TARGET_CHANGED")') == "safe"
    clean(runtime)
    # Same with a readable GUID: the held target is remembered across target changes.
    runtime = session(TANK)
    fight(runtime)
    lua(runtime, 'target.guid = "Creature-1"; fire("PLAYER_TARGET_CHANGED")')
    assert tank_state(runtime, LOSE + "; " + unknown_holder) == "red"
    assert tank_state(runtime, 'target.guid = "Creature-2"; fire("PLAYER_TARGET_CHANGED")') == "safe"
    assert tank_state(runtime, 'target.guid = "Creature-1"; fire("PLAYER_TARGET_CHANGED")') == "red"
    clean(runtime)
    # Secret isTanking: RED through the flag only when no other member is or may be a tank.
    for other_role, expected in (('"DAMAGER"', "secret"), ('"TANK"', "none"), ("S", "none"), ('"NONE"', "secret")):
        runtime = session(TANK + "units.party1.role = %s; units.player.threat = {S, S, S, S, S}" % other_role)
        fight(runtime)
        out = result(runtime)
        assert out.red == expected, (other_role, out.red)
        assert out.danger == "none"
        if expected == "secret":
            assert out.redInvert is True and out.stage == "client"
        clean(runtime)
    print("PASS tank: chaser DANGER with release, RED on loss until regained, other known tank or main tank "
          "holding, unknown holder role or holder, never-held target, target change and held-GUID return, "
          "secret GUID, secret isTanking flag only without another possible tank")


def scan_secrets(runtime):
    return runtime.eval("leak(true)")


def check_resets():
    def red_state(extra=""):
        runtime = session(PARTY + extra)
        lua(runtime, "units.player.threat = {S, S, S, S, S}")
        fight(runtime)
        assert result(runtime).stage == "client"
        return runtime
    # name: (code, reset reason). The role change also gives party1 the tank role, so the new tank
    # role has another possible tank and draws nothing from the secret flag.
    resets = {
        "target change": ('target.guid = "Creature-5"; units.player.threat = "NONE"; fire("PLAYER_TARGET_CHANGED")', "target"),
        "target death": ("target.dead = true; tick(.5)", "targetdeath"),
        "combat end": ('fire("PLAYER_REGEN_ENABLED")', "combat"),
        "group left": ('group.inGroup = false; group.size = 1; fire("GROUP_ROSTER_UPDATE"); tick(.5)', "group"),
        "role change": ('units.player.role = "TANK"; units.party1.role = "TANK"; fire("PLAYER_ROLES_ASSIGNED"); tick(.5)', "role"),
        "option off": ("DevilForever_ThreatMeter.Settings:Set('enabled', false)", "option"),
        "player death": ('units.player.dead = true; fire("PLAYER_DEAD"); tick(.5)', "death"),
    }
    record = """resetReasons = {}
local reset = DevilForever_ThreatMeter.Reset
DevilForever_ThreatMeter.Reset = function(self, reason) resetReasons[#resetReasons + 1] = reason; return reset(self, reason) end"""
    for name, (code, reason) in resets.items():
        # Secret layers: nothing of them survives.
        runtime = red_state()
        lua(runtime, record)
        lua(runtime, code)
        assert reason in runtime.eval("resetReasons").values(), (name, list(runtime.eval("resetReasons").values()))
        out = result(runtime)
        assert out.red == "none" and out.danger == "none" and out.dangerValue == 0, (name, out.red, out.danger)
        assert out.redFlag is None and out.dangerSecret is None, name
        if name != "role change":
            found = scan_secrets(runtime)
            assert found is None, (name, found)
        # Readable latch and holder memory: cleared.
        runtime = session(PARTY)
        set_player(runtime, 90)
        fight(runtime)
        expect_danger(runtime, 90, name)
        lua(runtime, record)
        lua(runtime, code)
        assert reason in runtime.eval("resetReasons").values(), name
        state = runtime.globals().DevilForever_ThreatMeter.Judge.state
        assert state.latched is False and state.wasHolder is False, name
        assert result(runtime).stage in ("off", "safe"), (name, result(runtime).stage)
    # After a target change the latch starts again from zero.
    runtime = session(PARTY)
    set_player(runtime, 85)
    fight(runtime)
    set_player(runtime, 79)
    lua(runtime, 'target.guid = "Creature-6"; fire("PLAYER_TARGET_CHANGED")')
    expect_danger(runtime, None, "latch after target change")
    # Combat end stops the driver; nothing is read out of combat.
    runtime = session(PARTY)
    set_player(runtime, 90)
    fight(runtime)
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED")')
    passes = runtime.eval("DevilForever_ThreatMeter.Reader.pass")
    lua(runtime, "tick(.5); tick(.5)")
    assert runtime.eval("DevilForever_ThreatMeter.Reader.pass") == passes
    assert result(runtime).stage == "off"
    print("PASS resets: target change, target death, combat end, group left, role change, option off, player "
          "death each clear secret layers, the latch and holder memory; latch restarts after a target change; "
          "driver stops out of combat")


def check_solo():
    runtime = session()
    lua(runtime, "units.player.threat = {true, 3, 100, 100, 9000}; situation = 3")
    fight(runtime)
    assert result(runtime).stage == "off"
    lua(runtime, "units.player.threat = {S, S, S, S, S}; situation = 0")
    step(runtime)
    assert result(runtime).stage == "off" and result(runtime).redFlag is None
    lua(runtime, 'group.inGroup, group.size = true, 2; unit("party1"); fire("GROUP_ROSTER_UPDATE"); tick(.5)')
    assert result(runtime).stage == "client"
    print("PASS solo: no warning alone (readable or secret), warning once grouped")


def check_driver():
    runtime = session(PARTY)
    set_player(runtime, 10)
    passes = lambda: runtime.eval("DevilForever_ThreatMeter.Reader.pass")
    lua(runtime, "tick(1)")
    assert passes() == 0, "no pass out of combat"
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED"); tick(.01)')
    assert passes() == 1, "first pass at combat start"
    lua(runtime, "tick(.3)")
    assert passes() == 1
    lua(runtime, "tick(.21)")
    assert passes() == 2, "at least every .5 s"
    lua(runtime, 'fire("UNIT_THREAT_LIST_UPDATE", "target"); tick(.1)')
    assert passes() == 2
    lua(runtime, "tick(.1)")
    assert passes() == 3, "an event redraws after .2 s"
    lua(runtime, 'fire("PLAYER_TARGET_CHANGED")')
    assert passes() == 4, "target change redraws at once"
    lua(runtime, 'fire("UNIT_THREAT_SITUATION_UPDATE", makeSecret("eventunit")); tick(.2)')
    assert passes() == 5
    clean(runtime)
    print("PASS driver: combat only, first pass at once, every .5 s at least, events after .2 s, target change "
          "at once, secret event unit untouched")


def raid_setup(size, me=7):
    lines = ["group.inGroup, group.inRaid, group.size = true, true, %d" % size]
    for i in range(1, size + 1):
        if i == me:
            lines.append('unit("raid%d", {id = "me"})' % i)
        else:
            lines.append('unit("raid%d", {id = "r%d", role = "DAMAGER", threat = {false, 1, %d, %d, %d}})'
                         % (i, i, i * 2, i * 2, i * 100))
    lines.append("units.player.threat = {false, 1, 50, 50, 5000}")
    lines.append('unit("pet", {id = "mypet", threat = {false, 1, 5, 5, 50}})')
    return "\n".join(lines)


def check_raid_reads():
    runtime = session(raid_setup(40) + '\nunits.raid3.threat = {true, 3, 100, 100, 99999}; units.player.role = "TANK"')
    lua(runtime, "DevilForever_ThreatMeter.Diag.Tick = function() end  -- its own three calls are counted elsewhere")
    lua(runtime, "units.player.class = 'WARRIOR'")
    fight(runtime)
    reader = runtime.globals().DevilForever_ThreatMeter.Reader
    assert reader.count == 41 and reader.rows[7].unit == "player" and reader.rows[8].unit == "pet"
    for _ in range(6):
        step(runtime)
    for _ in range(10):
        lua(runtime, "calls = {}; tick(.5)")
        calls = runtime.eval("calls")
        assert calls["player"] == 1 and calls["raid3"] == 1, "player and holder every pass"
        for top in ("raid40", "raid39", "raid38", "raid37", "raid36"):
            assert calls[top] == 1, top
        assert sum(calls.values()) <= 1 + 1 + 5 + 8 and len(dict(calls)) == sum(calls.values())
    lua(runtime, "calls = {}")
    for _ in range(5):
        step(runtime)
    seen = runtime.eval("calls")
    assert len(dict(seen)) == 41, "every row read within five passes (%d)" % len(dict(seen))
    # Damage dealer, meter hidden: only the player's row.
    dps = session(raid_setup(40))
    lua(dps, "DevilForever_ThreatMeter.Diag.Tick = function() end")
    fight(dps)
    lua(dps, "calls = {}; tick(.5)")
    calls = dps.eval("calls")
    assert dict(calls) == {"player": 1}, dict(calls)
    # Raid slot that cannot be compared: left out, roster unsure.
    unsure = session(raid_setup(5) + "\ncompareSecret = true")
    fight(unsure)
    r = unsure.globals().DevilForever_ThreatMeter.Reader
    assert r.rosterSure is False and r.count == 2 and r.rows[1].unit == "player"
    clean(unsure)
    print("PASS raid reads: player, holder and five highest every pass, eight more in turn, all 41 rows within "
          "five passes; damage dealer with the meter hidden reads only the player; uncomparable raid slots left out")


def check_garbage():
    runtime = session(raid_setup(40) + '\nunits.player.role = "TANK"; units.player.class = "WARRIOR"')
    fight(runtime)
    for _ in range(50):
        step(runtime)
    growth = runtime.eval('''(function()
      collectgarbage("collect"); collectgarbage("stop")
      for i = 1, 20 do DevilForever_ThreatMeter:Pass() end
      local before = collectgarbage("count")
      for i = 1, 200 do DevilForever_ThreatMeter:Pass() end
      local after = collectgarbage("count")
      collectgarbage("restart")
      return after - before end)()''')
    assert growth < 1, "%.2f KB per 200 raid passes" % growth
    print("PASS garbage: %.3f KB over 200 raid passes of 41 rows" % growth)


UNIT_APIS = ("UnitDetailedThreatSituation", "UnitThreatSituation", "UnitName", "UnitClass", "UnitGroupRolesAssigned",
             "UnitIsUnit", "UnitExists", "UnitCanAttack", "UnitIsDeadOrGhost", "UnitAffectingCombat", "UnitGUID",
             "GetPartyAssignment", "GetShapeshiftFormID", "GetShapeshiftForm", "GetPlayerAuraBySpellID",
             "ShouldSpellAuraBeSecret", "IsInGroup", "IsInRaid", "GetNumGroupMembers", "UnitClassification",
             "UnitLevel")
# A pcall of a client API (by name or through a table field such as C_UnitAuras.X / secrets.X).
SECRET_FIRST = re.compile(r"^\s*local\s+ok\w*\s*,\s*([\w\s,]+?)\s*=\s*pcall\(\s*(?:\w+\.)?(?:%s)\b"
                          % "|".join(UNIT_APIS + ("fn",)), re.M)


def strip_comments(text):
    return re.sub(r"--[^\n]*", "", text)


def check_static():
    """Client calls only through pcall; every value a pcall returns meets secret() first."""
    checked = 0
    for name in toc_files():
        text = strip_comments((ADDON / name).read_text(encoding="utf-8-sig"))
        for api in UNIT_APIS:
            for match in re.finditer(r"\b%s\b" % api, text):
                before = text[max(0, match.start() - 24):match.start()]
                allowed = re.search(r"(pcall|ask|Ask|askNumber)\(\s*(\w+\.)?$", before) or re.search(r"type\($", before)
                assert allowed, "%s: %s called outside pcall: ...%s" % (name, api, text[match.start() - 30:match.end() + 10])
                checked += 1
        for match in SECRET_FIRST.finditer(text):
            rest = text[match.end():]
            for var in (v.strip() for v in match.group(1).split(",")):
                if var == "_":
                    continue
                use = re.search(r"(?<![\w.])%s\b" % var, rest)
                assert use, (name, var)
                lead = rest[max(0, use.start() - 16):use.start()]
                assert re.search(r"(secret|Kind)\($", lead), "%s: first use of %s is not a secret check: ...%s" % (
                    name, var, rest[use.start() - 30:use.end() + 10])
                checked += 1
    print("PASS static: %d client calls and pcall results checked (calls only in pcall, secret test first)" % checked)



# ---------------------------------------------------------------------------------------------
# Alert and test mode

ALERT_LUA = r"""
function alertParts()
  local A = DevilForever_ThreatMeter.Alert
  return A, A.danger, A.red
end
-- Shown alphas of the two layers, and fills of the DANGER tint, a base band and a growing band.
function alertView()
  local A, d, r = alertParts()
  return {danger = shownAlpha(d.wrap), red = shownAlpha(r.wrap), tint = fill(d.tint), base = fill(d.bands[1]),
          grow = fill(d.grow[1]), strong = r.strong:IsPlaying(), faint = r.faint:IsPlaying()}
end
-- Nothing left: layers hidden at alpha 0, plain alpha, empty readable bars, no pulse.
function alertClear()
  local A, d, r = alertParts()
  for _, wrap in ipairs({d.wrap, r.wrap}) do
    if wrap.shown or wrap.alpha ~= 0 or wrap.alphaMode ~= "plain" then return false, "wrap" end
  end
  for _, bar in ipairs(d.all) do
    if issecretvalue(bar.value) or bar.value ~= 0 then return false, "bar value" end
  end
  if r.strong:IsPlaying() or r.faint:IsPlaying() then return false, "pulse" end
  return true
end
-- No AnimationGroup on a frame whose alpha the client ever drove; mouse never enabled.
function alertHygiene()
  for _, g in ipairs(groups) do
    if g.owner.clientDriven then return false, "pulse on a client-driven frame" end
  end
  if mouseEnabled then return false, "mouse enabled" end
  for _, f in ipairs(frames) do
    if f.mouse or f.keyboard then return false, "mouse or keyboard" end
  end
  return true
end
"""


def alert_session(setup=PARTY):
    runtime = session(setup)
    lua(runtime, ALERT_LUA)
    return runtime


def view(runtime):
    v = runtime.eval("alertView()")
    return {k: v[k] for k in ("danger", "red", "tint", "base", "grow", "strong", "faint")}


def assert_alert_clear(runtime, label):
    ok = runtime.eval("{alertClear()}")
    assert ok[1], (label, ok[2])


def assert_hygiene(runtime):
    ok = runtime.eval("{alertHygiene()}")
    assert ok[1], ok[2]


def near(a, b):
    return abs(a - b) < 1e-6


def new_target(runtime, n, threat):
    lua(runtime, 'units.player.threat = %s; target.guid = "Creature-A%d"; fire("PLAYER_TARGET_CHANGED")' % (threat, n))


ALERT_VALUES = (0, 78, 79.9, 79.95, 80, 90, 100)


def check_alert_values():
    runtime = alert_session()
    fight(runtime)
    for n, value in enumerate(ALERT_VALUES):
        # Readable: compared directly, DANGER from 80.
        new_target(runtime, n, "{false, 1, %s, %s, 1000}" % (value, value))
        v = view(runtime)
        if value < 80:
            assert v["danger"] == 0 and v["tint"] == 0 and v["base"] == 0 and v["grow"] == 0, (value, v)
        else:
            assert v["danger"] == 1 and v["tint"] == 1 and v["base"] == 1, (value, v)
            assert near(v["grow"], (value - 80) / 20), (value, v)
        assert v["red"] == 0
        # Secret: the client fills the same bars from the hidden value.
        new_target(runtime, n + 100, "{false, 1, SV(%s), SV(%s), SV(1000)}" % (value, value))
        v = view(runtime)
        assert result(runtime).danger == "secret" and v["danger"] == 1 and v["red"] == 0, (value, v)
        expected_base = 0 if value <= 79.9 else min(1, (value - 79.9) / .1)
        assert near(v["tint"], expected_base) and near(v["base"], expected_base), (value, v)
        assert near(v["grow"], max(0, (value - 80) / 20)), (value, v)
        clean(runtime)
    assert_hygiene(runtime)
    print("PASS alert values: readable and secret scaled at 0/78/79.9/79.95/80/90/100; readable from 80, secret "
          "drawn by the client over 79.9-80 (79.95 half) and 80-100")


def check_alert_flag():
    runtime = alert_session()
    fight(runtime)
    for n, (flag, red, danger) in enumerate(((True, 1, 0), (False, 0, 1))):
        new_target(runtime, n, "{SV(%s), A, SV(85), SV(85), SV(900)}" % ("true" if flag else "false"))
        v = view(runtime)
        assert (v["red"], v["danger"]) == (red, danger), (flag, v)
        assert v["faint"] and not v["strong"], "secret RED: faint pulse only"
    # Orange hidden under a readable RED.
    new_target(runtime, 5, "{true, 3, 100, 100, 9000}")
    v = view(runtime)
    assert v["red"] == 1 and v["danger"] == 0 and v["grow"] == 0 and v["strong"]
    # Tank: RED shows while the secret flag is false.
    tank = alert_session(PARTY + 'units.player.role = "TANK"; units.player.class = "WARRIOR"')
    fight(tank)
    for n, (flag, red) in enumerate(((True, 0), (False, 1))):
        new_target(tank, n, "{SV(%s), A, A, A, A}" % ("true" if flag else "false"))
        v = view(tank)
        assert v["red"] == red and v["danger"] == 0, (flag, v)
    assert_hygiene(runtime)
    assert_hygiene(tank)
    print("PASS alert flag: secret holder flag both ways for damage (orange is the inverse) and tank (inverted); "
          "readable RED hides orange")


def check_alert_leftovers():
    runtime = alert_session()
    fight(runtime)
    secret_state = "{SV(true), A, SV(90), SV(90), SV(900)}"
    steps = [
        ("secret to readable", secret_state, "{false, 1, 85, 85, 900}"),
        ("readable to absent", "{false, 1, 85, 85, 900}", "'NONE'"),
        ("secret to absent", secret_state, "'NONE'"),
        ("red to absent", "{true, 3, 100, 100, 900}", "'NONE'"),
    ]
    for label, first, second in steps:
        new_target(runtime, len(label), first)
        lua(runtime, "units.player.threat = %s; tick(.5)" % second)
        assert runtime.eval("DevilForever_ThreatMeter.Alert.red.wrap.alphaMode") == "plain", label
        for i in range(1, 10):
            assert not runtime.eval("issecretvalue(DevilForever_ThreatMeter.Alert.danger.all[%d].value)" % i), label
        if second == "'NONE'":
            assert_alert_clear(runtime, label)
        else:
            assert runtime.eval("DevilForever_ThreatMeter.Alert.danger.wrap.alphaMode") == "plain", label
            v = view(runtime)
            assert v["danger"] == 1 and v["red"] == 0 and not v["faint"] and not v["strong"], (label, v)
    # Every reset, from both a secret and a readable RED.
    resets = (
        'target.guid = "Creature-R"; units.player.threat = "NONE"; fire("PLAYER_TARGET_CHANGED")',
        "target.dead = true; tick(.5)",
        'fire("PLAYER_REGEN_ENABLED")',
        'group.inGroup = false; group.size = 1; fire("GROUP_ROSTER_UPDATE"); tick(.5)',
        "DevilForever_ThreatMeter.Settings:Set('enabled', false)",
        'units.player.dead = true; fire("PLAYER_DEAD"); tick(.5)',
        'units.player.role = "TANK"; units.party1.role = "TANK"; units.player.threat = "NONE"; '
        'fire("PLAYER_ROLES_ASSIGNED"); tick(.5)',
    )
    for code in resets:
        for state in (secret_state, "{true, 3, 100, 100, 900}"):
            runtime = alert_session()
            lua(runtime, "units.player.threat = %s" % state)
            fight(runtime)
            assert view(runtime)["red"] == 1
            lua(runtime, code)
            assert_alert_clear(runtime, code)
            assert scan_secrets(runtime) is None, code
            assert_hygiene(runtime)
    print("PASS alert leftovers: secret to readable, readable to absent, secret to absent, RED to absent and all "
          "seven resets leave no old alpha, value or pulse")


def check_alert_pulse():
    runtime = alert_session()
    fight(runtime)
    new_target(runtime, 1, "{true, 3, 100, 100, 900}")
    assert view(runtime)["strong"]
    lua(runtime, "tick(.5); tick(.5); tick(.5)")
    assert view(runtime)["strong"] and not view(runtime)["faint"]
    lua(runtime, "tick(.6)")
    v = view(runtime)
    assert v["faint"] and not v["strong"], "faint after 2 s"
    # RED again later: strong again.
    lua(runtime, "units.player.threat = {false, 1, 50, 50, 900}; tick(.5)")
    assert not view(runtime)["faint"]
    lua(runtime, "units.player.threat = {true, 3, 100, 100, 900}; tick(.5)")
    assert view(runtime)["strong"]
    owner = runtime.eval("DevilForever_ThreatMeter.Alert.red.strong.owner == DevilForever_ThreatMeter.Alert.red.inner")
    assert owner
    assert_hygiene(runtime)
    print("PASS pulse: strong for 2 s after RED starts, then faint; on the inner frame, never on a client-driven one")


def check_alert_edges():
    cases = 0
    for w, h in ((1920, 1080), (2560, 1440), (3840, 2160)):
        for scale in (.53, .64, 1.0, 1.15):
            runtime = alert_session()
            lua(runtime, "screen.w, screen.h, screen.scale = %d, %d, %s" % (w, h, scale))
            lua(runtime, "units.player.threat = {false, 1, 90, 90, 900}")
            fight(runtime)
            for later in (None, .8):
                if later:
                    lua(runtime, "screen.scale = %s; tick(.5)" % later)
                ppu = runtime.eval("pixelsPerUnit()")
                alert = runtime.eval("DevilForever_ThreatMeter.Alert")
                root = alert.root
                assert root.points[1][1] == "ALL" and runtime.eval("DevilForever_ThreatMeter.Alert.root.points[1][2] == UIParent")
                assert root.strata == "BACKGROUND"
                sides = (("TOPLEFT", "TOPRIGHT", "height"), ("BOTTOMLEFT", "BOTTOMRIGHT", "height"),
                         ("TOPLEFT", "BOTTOMLEFT", "width"), ("TOPRIGHT", "BOTTOMRIGHT", "width"))
                for parts, share in ((alert.danger.bands, .012), (alert.danger.grow, .04), (alert.red.bands, .07)):
                    for i, (p1, p2, size) in enumerate(sides, start=1):
                        part = parts[i]
                        points = part.points
                        assert points[1][1] == p1 and points[2][1] == p2, (w, i, p1)
                        assert runtime.eval("(function(p) return p.points[1][2] == DevilForever_ThreatMeter.Alert.root "
                                            "and p.points[2][2] == DevilForever_ThreatMeter.Alert.root end)")(part)
                        assert all(points[k][4] == 0 and points[k][5] == 0 for k in (1, 2))
                        assert abs(part[size] * ppu - share * h) < .01, (w, h, scale, later, share, part[size] * ppu)
                cases += 1
    print("PASS edges: four bands per part anchored to the full-screen root at 1920x1080, 2560x1440, 3840x2160 "
          "with UI scales .53/.64/1/1.15 and a later scale change; thickness 1.2%%/4%%/7%% of screen height (%d cases)"
          % cases)


def check_alert_settings():
    runtime = alert_session()
    lua(runtime, "units.player.threat = {false, 1, 90, 90, 900}")
    fight(runtime)
    for strength, tint, band in ((1, .10, .45), (2, .20, .90), (.5, .05, .225)):
        lua(runtime, "DevilForever_ThreatMeter.Settings:Set('strength', %s)" % strength)
        d = runtime.eval("DevilForever_ThreatMeter.Alert.danger")
        r = runtime.eval("DevilForever_ThreatMeter.Alert.red")
        assert near(d.tint.color[4], tint) and near(d.bands[1].color[4], band), strength
        assert near(r.tint.color[4], min(1, .13 * strength)) and near(r.bands[1].color[4], min(1, .6 * strength))
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('tint', false)")
    assert runtime.eval("DevilForever_ThreatMeter.Alert.danger.tint.shown") is False
    assert runtime.eval("DevilForever_ThreatMeter.Alert.red.tint.shown") is False
    assert view(runtime)["danger"] == 1
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('tint', true)")
    assert runtime.eval("DevilForever_ThreatMeter.Alert.danger.tint.shown") is True
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('threshold', 70)")
    d = runtime.eval("DevilForever_ThreatMeter.Alert.danger")
    assert near(d.tint.min, 69.9) and d.tint.max == 70 and d.grow[1].min == 70 and d.grow[1].max == 100
    print("PASS settings: strength scales tint and band alphas, tint off hides both tints, threshold moves the bar ranges")


def check_alert_sound():
    runtime = alert_session()
    fight(runtime)
    lua(runtime, "units.player.threat = {false, 1, 90, 90, 900}; tick(.5); units.player.threat = {true, 3, 100, 100, 900}; tick(.5)")
    assert runtime.eval("#sounds") == 0, "sound off by default"
    runtime = alert_session()
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('sound', true)")
    fight(runtime)
    lua(runtime, "units.player.threat = {false, 1, 90, 90, 900}; tick(.5); tick(.5); tick(.5)")
    assert runtime.eval("#sounds") == 1, "once per transition"
    lua(runtime, "units.player.threat = {false, 1, 50, 50, 900}; tick(.5); units.player.threat = {false, 1, 90, 90, 900}; tick(.5)")
    assert runtime.eval("#sounds") == 1, "3 s minimum"
    lua(runtime, "units.player.threat = {false, 1, 50, 50, 900}; tick(1); tick(1); units.player.threat = {true, 3, 100, 100, 900}; tick(.5)")
    assert runtime.eval("#sounds") == 2 and runtime.eval("sounds[2].kit") == 8959
    lua(runtime, "units.player.threat = {SV(true), A, SV(90), SV(90), SV(9)}; tick(1); tick(1); tick(1); tick(1)")
    assert runtime.eval("#sounds") == 2, "no sound for secret transitions"
    print("PASS sound: off by default; once per readable transition; 3 s minimum; none for secret states")


def check_alert_no_new_frames():
    runtime = alert_session()
    lua(runtime, "units.player.threat = {false, 1, 90, 90, 900}")
    fight(runtime)
    before = runtime.eval("created")
    for threat in ("{false, 1, 90, 90, 900}", "{true, 3, 100, 100, 900}", "{SV(true), A, SV(90), SV(90), SV(9)}",
                   "'NONE'", "{false, 1, 85, 85, 900}"):
        lua(runtime, "units.player.threat = %s" % threat)
        for _ in range(10):
            step(runtime)
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED"); DevilForever_ThreatMeter:SetTestMode(true)')
    for _ in range(40):
        lua(runtime, "tick(.2)")
    assert runtime.eval("created") == before, (before, runtime.eval("created"))
    print("PASS no frames, textures or animation groups created per pass (%d made once)" % before)


def check_test_mode():
    runtime = session()
    lua(runtime, ALERT_LUA)
    tm = runtime.globals().DevilForever_ThreatMeter
    assert runtime.eval("DevilForever_ThreatMeter:SetTestMode(true)") is True
    caption = runtime.eval("DevilForever_ThreatMeter.Alert.captionFrame")
    assert caption.shown is True and caption.strata == "HIGH" and caption.mouse is False
    assert runtime.eval("DevilForever_ThreatMeter.Alert.root.strata") == "BACKGROUND"
    # Two whole cycles in .25 s passes: safe 2 s, DANGER 2 s (threshold -> 99), RED 5 s (strong 2 s,
    # then faint); the sample rows follow.
    lua(runtime, "tick(.01)")
    start = runtime.eval("now")
    seen = []
    for k in range(int(18 / .25)):
        lua(runtime, "tick(.25)")
        t = (runtime.eval("now") - start) % 9
        out = result(runtime)
        v = view(runtime)
        stage = out.stage
        if t < 1.99:
            assert stage == "safe" and v["danger"] == 0 and v["red"] == 0, (t, stage)
            assert tm.Test.holderIndex == 1 and tm.Test.player.tanking is False
        elif 2.01 < t < 3.99:
            assert stage == "danger" and v["danger"] == 1 and v["red"] == 0, (t, stage)
            assert abs(out.dangerValue - (80 + 19 * (t - 2) / 2)) < .2, (t, out.dangerValue)
            assert tm.Test.player.scaled == out.dangerValue
        elif 4.01 < t < 8.99:
            assert stage == "red" and v["red"] == 1 and v["danger"] == 0, (t, stage)
            assert tm.Test.holderIndex == 2 and tm.Test.player.tanking is True
            if t < 5.99:
                assert v["strong"] and not v["faint"], (t, "strong for 2 s")
            elif t > 6.01:
                assert v["faint"] and not v["strong"], (t, "then faint")
        seen.append(stage)
    changes = [s for i, s in enumerate(seen) if i == 0 or s != seen[i - 1]]
    assert changes[:6] == ["safe", "danger", "red", "safe", "danger", "red"], changes
    assert tm.Test.count == 5 and tm.Test.rows[5].isPet is True and tm.Test.rows[1].assigned == "TANK"
    # Combat start ends it and clears everything; it cannot start in combat.
    lua(runtime, "tick(2.1)")
    assert result(runtime).stage == "danger" and view(runtime)["danger"] == 1
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
    assert tm.testMode is False and runtime.eval("DevilForever_ThreatMeter.Alert.captionFrame.shown") is False
    assert_alert_clear(runtime, "test end")
    assert runtime.eval("DevilForever_ThreatMeter:SetTestMode(true)") is False
    lua(runtime, "tick(.5)")
    assert result(runtime).stage == "off", "solo in combat after the test: nothing"
    # Switching it off out of combat stops the driver.
    runtime = session()
    lua(runtime, ALERT_LUA)
    lua(runtime, "DevilForever_ThreatMeter:SetTestMode(true); tick(4.1)")
    lua(runtime, "DevilForever_ThreatMeter:SetTestMode(false)")
    assert_alert_clear(runtime, "test off")
    assert runtime.eval("DevilForever_ThreatMeter.frame.shown") is False
    assert runtime.eval("DevilForever_ThreatMeter.Alert.captionFrame.shown") is False
    assert_hygiene(runtime)
    print("PASS test mode: solo; two whole cycles of safe 2 s, DANGER 80..99 2 s, RED 5 s (strong 2 s then faint); "
          "sample rows follow; caption in its own HIGH frame without mouse; ends at combat start, refused in "
          "combat, off clears everything")


def line_rect_ok(runtime, h):
    """The pale line rectangle in pixels: thickness .5 % of the screen height, outer edge of each
    line at the band's inner border minus the line, top/bottom over the full inner width, left/right
    between them."""
    ppu = runtime.eval("pixelsPerUnit()")
    alert = runtime.eval("DevilForever_ThreatMeter.Alert")
    lines = alert.red.lines
    band = .07 * h
    line = .005 * h
    o = band - line
    expect = (
        (("TOPLEFT", o, -o), ("TOPRIGHT", -o, -o), "height"),
        (("BOTTOMLEFT", o, o), ("BOTTOMRIGHT", -o, o), "height"),
        (("TOPLEFT", o, -band), ("BOTTOMLEFT", o, band), "width"),
        (("TOPRIGHT", -o, -band), ("BOTTOMRIGHT", -o, band), "width"),
    )
    for i, (p1, p2, size) in enumerate(expect, start=1):
        part = lines[i]
        pts = part.points
        assert runtime.eval("(function(p) return p.points[1][2] == DevilForever_ThreatMeter.Alert.root and "
                            "p.points[2][2] == DevilForever_ThreatMeter.Alert.root end)")(part)
        for k, (point, x, y) in enumerate((p1, p2), start=1):
            assert pts[k][1] == point, (i, k, pts[k][1])
            assert abs(pts[k][4] * ppu - x) < .01 and abs(pts[k][5] * ppu - y) < .01, (i, k, pts[k][4] * ppu, x)
        assert abs(part[size] * ppu - line) < .01, (i, part[size] * ppu, line)
    return True


def check_alert_line():
    cases = 0
    for w, h in ((1920, 1080), (2560, 1440), (3840, 2160)):
        runtime = alert_session()
        lua(runtime, "screen.w, screen.h, screen.scale = %d, %d, .64" % (w, h))
        lua(runtime, "units.player.threat = {true, 3, 100, 100, 900}")
        fight(runtime)
        assert line_rect_ok(runtime, h)
        lua(runtime, "screen.scale = 1.0; tick(.5)")
        assert line_rect_ok(runtime, h), "after a UI scale change"
        cases += 1
    # Shown with a plain and a secret RED (it lives on the RED inner frame), hidden with DANGER only
    # and after every reset.
    line_alpha = "shownAlpha(DevilForever_ThreatMeter.Alert.red.lines[1])"
    runtime = alert_session()
    lua(runtime, "units.player.threat = {true, 3, 100, 100, 900}")
    fight(runtime)
    assert runtime.eval(line_alpha) == 1
    assert runtime.eval("DevilForever_ThreatMeter.Alert.red.lines[1].parent == DevilForever_ThreatMeter.Alert.red.inner")
    color = runtime.eval("DevilForever_ThreatMeter.Alert.red.lines[1].color")
    assert (color[1], color[2], color[3]) == (1, .9, .85) and abs(color[4] - .85) < 1e-9
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('strength', 2); tick(.5)")
    assert runtime.eval("DevilForever_ThreatMeter.Alert.red.lines[1].color[4]") == 1, "capped at 1"
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('strength', .5); tick(.5)")
    assert abs(runtime.eval("DevilForever_ThreatMeter.Alert.red.lines[1].color[4]") - .425) < 1e-9
    new_target(runtime, 1, "{SV(true), A, A, A, A}")
    assert runtime.eval(line_alpha) == 1, "secret RED shows the line"
    new_target(runtime, 2, "{SV(false), A, A, A, A}")
    assert runtime.eval(line_alpha) == 0, "and hides it with the flag"
    new_target(runtime, 3, "{false, 1, 90, 90, 900}")
    assert runtime.eval(line_alpha) == 0 and view(runtime)["danger"] == 1, "DANGER only: no line"
    for code in ('target.guid = "Creature-R"; units.player.threat = "NONE"; fire("PLAYER_TARGET_CHANGED")',
                 "target.dead = true; tick(.5)", 'fire("PLAYER_REGEN_ENABLED")',
                 'group.inGroup = false; group.size = 1; fire("GROUP_ROSTER_UPDATE"); tick(.5)',
                 "DevilForever_ThreatMeter.Settings:Set('enabled', false)",
                 'units.player.dead = true; fire("PLAYER_DEAD"); tick(.5)'):
        runtime = alert_session()
        lua(runtime, "units.player.threat = {true, 3, 100, 100, 900}")
        fight(runtime)
        assert runtime.eval(line_alpha) == 1
        lua(runtime, code)
        assert runtime.eval(line_alpha) == 0, code
    print("PASS RED line: pale (1, .9, .85) rectangle .5 %% thick on the inner border of the RED bands at "
          "1920x1080, 2560x1440, 3840x2160 and after a UI scale change (%d), closed without overlap; follows "
          "plain and secret RED, hidden with DANGER only and after every reset; alpha scales with strength, "
          "capped at 1; warning in BACKGROUND" % cases)


# ---------------------------------------------------------------------------------------------
# Meter (Details RAID plugin)

METER_LUA = r"""
function showMeter(w, h, rowHeight, fontSize)
  meterInstance = makeInstance(2, w, h, rowHeight, fontSize)
  Details.RaidTables:switch(nil, "DETAILS_PLUGIN_DEVIL_THREAT", meterInstance)
  return meterInstance
end
function hideMeter() Details.RaidTables:switch(nil, nil, meterInstance) end
function meterView()
  local M = DevilForever_ThreatMeter.Meter
  local out = {}
  for _, r in ipairs(M.rows) do
    if r.bar.shown then
      local src = r.source
      out[#out + 1] = {name = r.name.text, pct = r.pct.text, value = r.value.text, ps = r.perSecond.text,
        diff = r.difference.text, mark = r.markState or "none", border = r.border[1].shown, line = r.isLine,
        unit = src and src.unit or (src and src.name) or "", secretBar = issecretvalue(r.bar.value),
        secretName = r.name.secretText == true, secretPct = r.pct.secretText == true,
        gap = r.lineGap, seconds = r.lineSeconds}
    end
  end
  return out
end
-- Every hidden row: no text left.
function hiddenRowsBlank()
  for _, r in ipairs(DevilForever_ThreatMeter.Meter.rows) do
    if not r.bar.shown then
      for _, key in ipairs({"name", "pct", "value", "perSecond", "difference"}) do
        if r[key].text ~= "" and r[key].text ~= nil then return false, key end
      end
      if r.isLine or r.lineGap or r.markState then return false, "line or mark" end
    end
  end
  return true
end
"""

OPTIONS_CHANGE = """local info = meterInstance.row_info
info.height, info.font_size, info.font_face, info.texture, info.textL_outline = 21, 15, "Friz", "Flat", false
Details:SendEvent("DETAILS_OPTIONS_MODIFIED", nil, meterInstance)"""


def meter_session(setup=PARTY, size=(403, 200, 30, 22)):
    runtime = session(setup)
    lua(runtime, ALERT_LUA)
    lua(runtime, METER_LUA)
    lua(runtime, "showMeter(%d, %d, %d, %d)" % size)
    return runtime


def meter_view(runtime):
    rows = runtime.eval("meterView()")
    return [dict(rows[i]) for i in range(1, len(dict(rows)) + 1)]


def units_of(view):
    return [r["unit"] for r in view]


def check_meter_install():
    runtime = session()
    tm = runtime.globals().DevilForever_ThreatMeter
    assert tm.Meter.installed is True and tm.Meter.installError is None
    assert runtime.eval("DETAILS_PLUGIN_DEVIL_THREAT == DevilForever_ThreatMeter.Meter.plugin")
    assert runtime.eval("Details.RaidTables.NameTable.DETAILS_PLUGIN_DEVIL_THREAT == DETAILS_PLUGIN_DEVIL_THREAT")
    assert runtime.eval("Details.RaidTables.Menu[1][1]") == "위협 (DevilForever)"
    assert runtime.eval("DETAILS_PLUGIN_DEVIL_THREAT.__enabled") is True
    for event in ("DETAILS_INSTANCE_SIZECHANGED", "DETAILS_INSTANCE_ENDRESIZE", "DETAILS_INSTANCE_STARTSTRETCH",
                  "DETAILS_INSTANCE_ENDSTRETCH", "DETAILS_OPTIONS_MODIFIED"):
        assert runtime.eval("Details.RegistredEvents.%s[1] == DETAILS_PLUGIN_DEVIL_THREAT" % event), event
    keys = set(runtime.eval("(function() local k = {} for key in pairs(DETAILS_PLUGIN_DEVIL_THREAT) do "
                            "k[#k + 1] = key end return k end)()").values())
    details_keys = {"__options", "__enabled", "RegisterEvent", "UnregisterEvent", "Enabled", "Frame", "OnDetailsEvent",
                    "real_name", "__name", "__author", "__version", "__icon", "db", "__description"}
    assert keys - details_keys == {"OnEvent", "OpenOptionsPanel"}, keys - details_keys
    assert not runtime.eval("#detailsErrors") and not runtime.eval("#detailsMessages")
    # OpenOptionsPanel opens TM.Options when it exists, whatever the button passes.
    lua(runtime, "DETAILS_PLUGIN_DEVIL_THREAT.OpenOptionsPanel()")
    lua(runtime, "opened = 0; DevilForever_ThreatMeter.Options = {Open = function() opened = opened + 1 end}")
    lua(runtime, "DETAILS_PLUGIN_DEVIL_THREAT.OpenOptionsPanel({}, 'LeftButton')")
    assert runtime.eval("opened") == 1
    # Refusals: an error table and a name already taken, both without a Lua error.
    old = session(setup="Details.realversion = 0")
    meter = old.globals().DevilForever_ThreatMeter.Meter
    assert meter.installed is None and "out of date" in meter.installError
    assert any("Details!" in line for line in old.eval("printed").values())
    taken = session(setup="DETAILS_PLUGIN_DEVIL_THREAT = {}")
    assert taken.globals().DevilForever_ThreatMeter.Meter.installError == "name taken"
    print("PASS plugin install through the real InstallPlugin at PLAYER_LOGIN: global, RAID tables, menu name, "
          "Details events, only OnEvent and OpenOptionsPanel added over Details' own fields, options hook; "
          "version error table and taken name refused without a Lua error")


def check_meter_window():
    runtime = session(PARTY + "units.player.threat = {false, 1, 50, 50, 5000}; "
                      "units.party1.threat = {true, 3, 100, 100, 9000}")
    lua(runtime, ALERT_LUA)
    lua(runtime, METER_LUA)
    meter = runtime.globals().DevilForever_ThreatMeter.Meter
    assert meter.IsShown(meter) is False
    lua(runtime, "showMeter(403, 200, 30, 22)")
    assert meter.IsShown(meter) is True and meter.count == 6 and len(dict(meter.rows)) == 6
    assert meter_view(runtime) == [], "empty out of combat"
    fight(runtime)
    assert units_of(meter_view(runtime))[:2] == ["party1", "player"]
    lua(runtime, "hideMeter()")
    assert meter.IsShown(meter) is False and meter_view(runtime) == []
    passes = runtime.eval("DevilForever_ThreatMeter.Reader.pass")
    lua(runtime, "Details.RaidTables:switch(nil, 'DETAILS_PLUGIN_DEVIL_THREAT', meterInstance)")
    assert runtime.eval("DevilForever_ThreatMeter.Reader.pass") == passes + 1, "SHOW in combat draws at once"
    assert len(meter_view(runtime)) >= 2
    # The instance's base frame hidden: not visible.
    lua(runtime, "meterInstance.baseframe:Hide()")
    assert meter.IsShown(meter) is False
    lua(runtime, "meterInstance.baseframe:Show()")
    # Resize and end of resize: only for our window.
    lua(runtime, "meterInstance.baseframe:SetSize(403, 126); "
                 "Details:SendEvent('DETAILS_INSTANCE_SIZECHANGED', nil, meterInstance)")
    assert meter.count == 4
    lua(runtime, "other = makeInstance(3, 300, 300, 10, 8); Details:SendEvent('DETAILS_INSTANCE_ENDRESIZE', nil, other)")
    assert meter.count == 4
    lua(runtime, "meterInstance.baseframe:SetSize(403, 200); "
                 "Details:SendEvent('DETAILS_INSTANCE_ENDRESIZE', nil, meterInstance)")
    assert meter.count == 6 and runtime.eval("DevilForever_ThreatMeter.Meter.frame.height") == 200
    # Stretch.
    lua(runtime, "Details:SendEvent('DETAILS_INSTANCE_STARTSTRETCH', nil, meterInstance)")
    assert runtime.eval("DevilForever_ThreatMeter.Meter.frame.strata") == "TOOLTIP"
    assert runtime.eval("DevilForever_ThreatMeter.Meter.frame.level") == 6
    lua(runtime, "Details:SendEvent('DETAILS_INSTANCE_ENDSTRETCH', nil, meterInstance.baseframe)")
    assert runtime.eval("DevilForever_ThreatMeter.Meter.frame.strata") == "HIGH"
    # Options: row height, font, size, outline and texture follow the instance.
    lua(runtime, OPTIONS_CHANGE)
    assert meter.count == 9
    row = runtime.eval("DevilForever_ThreatMeter.Meter.rows[1]")
    assert row.name.size == 15 and row.name.face == "Fonts\\FRIZQT__.TTF" and row.name.flags == ""
    assert row.bar.barTexture == "Interface\\Flat" and row.bar.height == 21
    assert not runtime.eval("#detailsErrors")
    # Combat end: empty.
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED")')
    assert meter_view(runtime) == []
    clean(runtime)
    print("PASS window: real switch shows and hides the plugin, empty out of combat, SHOW in combat draws at once, "
          "hidden base frame not visible, resize/end resize for our window only, stretch strata, options change "
          "(height, font through LibSharedMedia, size, outline, texture), empty after combat")


def text_spans(runtime, width):
    """Horizontal spans of the shown texts of row 1, from their anchors and widths."""
    row = runtime.eval("DevilForever_ThreatMeter.Meter.rows[1]")
    cols = runtime.eval("DevilForever_ThreatMeter.Meter.columns")
    spans = {}
    for key in ("pct", "value", "perSecond", "difference"):
        text = row[key]
        if text.shown:
            right = -text.points[1][4]
            spans[key] = (width - right - text.width, width - right)
    left = row.name.points[1][4]
    spans["name"] = (left, left + row.name.width)
    spans["mark"] = (0, cols.mark)
    return spans


def check_meter_sizes():
    cases = 0
    for w, h, row_height, size, expected in ((403, 200, 30, 22, 6), (269, 126, 21, 15, 5), (202, 92, 16, 11, 5),
                                             (120, 92, 16, 22, None)):
        for per_second, difference in ((False, False), (True, False), (False, True), (True, True)):
            runtime = session(PARTY)
            lua(runtime, METER_LUA)
            lua(runtime, "DevilForever_ThreatMeter.Settings:Set('perSecond', %s)" % to_lua(per_second))
            lua(runtime, "DevilForever_ThreatMeter.Settings:Set('difference', %s)" % to_lua(difference))
            lua(runtime, "showMeter(%d, %d, %d, %d)" % (w, h, row_height, size))
            meter = runtime.globals().DevilForever_ThreatMeter.Meter
            if expected:
                assert meter.count == expected, (w, meter.count)
            spans = text_spans(runtime, w)
            assert "pct" in spans, (w, "percentage always shown")
            ordered = sorted(spans.values())
            for (a0, a1), (b0, b1) in zip(ordered, ordered[1:]):
                assert a1 <= b0 + 1e-9, (w, per_second, difference, spans)
            assert ordered[0][0] >= 0 and ordered[-1][1] <= w + 1e-9, (w, spans)
            name_width = spans["name"][1] - spans["name"][0]
            if expected:
                assert "value" in spans and name_width >= size * 4, (w, spans)
            else:
                assert "value" not in spans, "value column hides before the percentage"
            if per_second and expected:
                assert "perSecond" in spans
            cases += 1
    print("PASS sizes: 403x200 30/22 -> 6 rows, 269x126 21/15 -> 5, 202x92 16/11 -> 5; with per second and "
          "difference on or off the columns never overlap, the name keeps 4 em and truncates, extra columns then "
          "the value column give way, the percentage stays (%d cases)" % cases)


PARTY5 = """
group.inGroup, group.inRaid, group.size = true, false, 5
unit("party1", {id = "p1", class = "WARRIOR", role = "TANK", threat = {true, 3, 100, 100, 10000}})
unit("party2", {id = "p2", class = "ROGUE", role = "DAMAGER", threat = {false, 1, 70, 70, 7000}})
unit("party3", {id = "p3", class = "MAGE", role = "DAMAGER", threat = {false, 1, 70, 70, 8000}})
unit("party4", {id = "p4", class = "PRIEST", role = "HEALER"})
unit("partypet1", {id = "pp1", class = "HUNTER", threat = {false, 1, 20, 20, 2000}})
unit("pet", {id = "mypet", class = "HUNTER", threat = {false, 1, 10, 10, 1000}})
units.player.threat = {false, 1, 50, 50, 5000}
"""


def check_meter_members():
    # One member: the player alone.
    runtime = meter_session("units.player.threat = {false, 1, 40, 40, 4000}")
    fight(runtime)
    view = meter_view(runtime)
    assert units_of(view) == ["player", ""] and view[0]["border"] and view[0]["pct"] == "40%" and view[0]["value"] == "40", view
    # gap 4000 * (100 / 40 - 1) / 100 = 60
    assert view[1]["line"] and view[1]["gap"] == 60 and view[1]["name"] == "어그로까지 60", view[1]
    # Five with pets: holder first, scaled then raw, no-data member left out, line under the player.
    runtime = meter_session(PARTY5)
    fight(runtime)
    view = meter_view(runtime)
    assert units_of(view) == ["party1", "party3", "party2", "player", "", "partypet1"], units_of(view)
    assert [r["mark"] for r in view] == ["holder", "none", "none", "none", "none", "pet"], [r["mark"] for r in view]
    assert [r["border"] for r in view] == [False, False, False, True, False, False]
    assert view[4]["line"] and view[0]["value"] == "100" and view[1]["value"] == "80" and view[0]["pct"] == "100%"
    # Another tank that does not hold gets the tank mark.
    lua(runtime, 'units.party2.role = "TANK"; DevilForever_ThreatMeter.Reader:Invalidate(); tick(.5)')
    assert [r["mark"] for r in meter_view(runtime)][2] == "tank"
    # Forty with the player's pet: player pinned to the last member row, line after it.
    raid = raid_setup(40) + "\nunits.raid3.threat = {true, 3, 100, 100, 99999}"
    runtime = meter_session(raid)
    fight(runtime)
    for _ in range(6):
        step(runtime)
    view = meter_view(runtime)
    assert units_of(view) == ["raid3", "raid40", "raid39", "raid38", "player", ""], units_of(view)
    assert view[4]["border"] and view[5]["line"]
    # Members at or above the threshold are not pushed out for the line.
    runtime = meter_session(raid + "\n" + "\n".join(
        "units.raid%d.threat = {false, 1, %d, %d, %d}" % (i, 45 + i, 45 + i, 1000 * i) for i in range(36, 41)))
    fight(runtime)
    for _ in range(6):
        step(runtime)
    view = meter_view(runtime)
    assert units_of(view) == ["raid3", "raid40", "raid39", "raid38", "raid37", "player"], units_of(view)
    assert not any(r["line"] for r in view)
    # No line: fewer than four rows, player holder, secret scaled or raw.
    for setup, size in ((PARTY5, (403, 93, 30, 22)),
                        (PARTY5 + "units.player.threat = {true, 3, 100, 100, 12000}; "
                                  "units.party1.threat = {false, 1, 90, 90, 9000}", None),
                        (PARTY5 + "units.player.threat = {false, 1, SV(50), SV(50), 5000}", None),
                        (PARTY5 + "units.player.threat = {false, 1, 50, 50, SV(5000)}", None)):
        runtime = meter_session(setup, size) if size else meter_session(setup)
        fight(runtime)
        view = meter_view(runtime)
        assert not any(r["line"] for r in view), setup[-60:]
        assert "player" in units_of(view)
        clean(runtime)
    print("PASS members: 1 (player alone), 5 with pets (holder first, scaled then raw then roster, no-data member "
          "left out, holder/tank/pet marks, own border), 40 with the player's pet (player pinned last, line after "
          "it, line dropped before a member at or above the threshold); no line under 4 rows, as holder, or with "
          "secret scaled or raw")


def line_of(runtime):
    for row in meter_view(runtime):
        if row["line"]:
            return row
    return None


def feed(runtime, scaled, raw, holder_raw=10000):
    lua(runtime, "units.player.threat = {false, 1, %s, %s, %s}; units.party1.threat = {true, 3, 100, 100, %s}; tick(.5)"
        % (scaled, scaled, raw, holder_raw))


def check_meter_time():
    runtime = meter_session(PARTY5)
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
    for k, scaled in enumerate((50, 52.5, 55, 57.5)):
        feed(runtime, scaled, 6000 + 300 * k)
        assert line_of(runtime).get("seconds") is None, "under 2 s of samples"
    feed(runtime, 60, 7200)
    line = line_of(runtime)
    # slope (60 - 50) / 2 s = 5 per s; (100 - 60) / 5 = 8 s; gap 7200 * (100 / 60 - 1) / 100 = 48.
    assert line.get("seconds") == 8 and abs(line["gap"] - 48) < 1e-9, line
    assert line["name"] == "어그로까지 48 · 약 8초", line["name"]
    # Clearing: target change, secret sample, absent sample, a fall of more than 5.
    for label, code in (("target change", 'fire("PLAYER_TARGET_CHANGED")'),
                        ("secret sample", "units.player.threat = {false, 1, SV(62), SV(62), 7400}; tick(.5)"),
                        ("absent sample", "units.player.threat = 'NONE'; tick(.5)"),
                        ("fall", "units.player.threat = {false, 1, 54, 54, 7300}; tick(.5)")):
        runtime = meter_session(PARTY5)
        lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
        for k, scaled in enumerate((50, 52.5, 55, 57.5, 60)):
            feed(runtime, scaled, 6000 + 300 * k)
        assert line_of(runtime).get("seconds") == 8
        lua(runtime, code)
        feed(runtime, 61, 7500)
        line = line_of(runtime)
        assert line is not None and line.get("seconds") is None, (label, line)
        assert line["name"].startswith("어그로까지") and "초" not in line["name"], line["name"]
    # Slope under .5 per second, and an estimate over 99 s: no time.
    for values in ((60, 60.2, 60.4, 60.6, 60.8), (40, 40.25, 40.5, 40.75, 41)):
        runtime = meter_session(PARTY5)
        lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
        for k, scaled in enumerate(values):
            feed(runtime, scaled, 6000 + 10 * k)
        assert line_of(runtime).get("seconds") is None, values
    # Only the last 5 s count: .5 per pass for 10 passes, then 2 per pass -> slope 4 per s at the end.
    runtime = meter_session(PARTY5)
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
    scaled = 50.0
    for k in range(21):
        feed(runtime, scaled, 6000 + 100 * k)
        last = scaled
        scaled += .5 if k < 10 else 2
    # Samples kept: the 11 of the last 5 s (k = 10..20), scaled 55 -> 75 over 5 s = 4 per s; (100 - 75) / 4 -> 6.
    assert last == 75 and line_of(runtime).get("seconds") == 6, (last, line_of(runtime))
    print("PASS time to aggro: 8 s and gap 48 from hand-computed samples, cleared by target change, secret sample, "
          "absent sample and a fall over 5; none under .5/s or over 99 s; only the last 5 s count")


def check_meter_columns():
    runtime = meter_session(PARTY5, (800, 200, 30, 22))
    fight(runtime)
    view = meter_view(runtime)
    assert all(r["ps"] == "" and r["diff"] == "" for r in view), "per second and difference off by default"
    lua(runtime, "DevilForever_ThreatMeter.Settings:Set('perSecond', true); "
                 "DevilForever_ThreatMeter.Settings:Set('difference', true)")
    lua(runtime, "Details:SendEvent('DETAILS_OPTIONS_MODIFIED', nil, meterInstance)")
    for k in range(5):
        feed(runtime, 50, 1000 + 250 * k, holder_raw=9000)
    player = next(r for r in meter_view(runtime) if r["unit"] == "player")
    # (2000 - 1000) raw over 2 s = 500 per s, shown / 100 = 5; holder 9000 - 2000 = 7000, shown -70.
    assert player["ps"] == "5/s" and player["diff"] == "-70", player
    holder = meter_view(runtime)[0]
    assert holder["diff"] == ""
    print("PASS per second and difference: off by default; 5/s from raw 1000 -> 2000 over 2 s; -70 to the holder")


def check_meter_secret():
    runtime = meter_session(PARTY + "units.player.threat = {S, S, S, S, S}; units.party1.threat = {S, S, S, S, S}; "
                            "units.party2.threat = {S, S, S, S, S}; identityFault = 'secret'")
    fight(runtime)
    view = meter_view(runtime)
    assert units_of(view) == ["player", "party1", "party2"], units_of(view)
    for r in view:
        assert r["secretBar"] and r["secretPct"] and r["secretName"] and r["value"] == "", r
    clean(runtime)
    # One readable holder among secret values: holder first, the rest in roster order.
    runtime = meter_session(PARTY + "units.player.threat = {false, 1, SV(60), SV(60), 600}; "
                            "units.party1.threat = {false, 1, 95, 95, 9500}; "
                            "units.party2.threat = {true, 3, 100, 100, 9900}")
    fight(runtime)
    view = meter_view(runtime)
    assert units_of(view) == ["party2", "player", "party1"], units_of(view)
    assert not any(r["line"] for r in view)
    clean(runtime)
    print("PASS secret values: secret scaled, name and raw drawn by the client with an empty value column, no "
          "sorting, holder still first, no Lua error")


def check_meter_hidden_warns():
    runtime = session(PARTY + "units.player.threat = {false, 1, 90, 90, 900}")
    lua(runtime, ALERT_LUA)
    lua(runtime, METER_LUA)
    lua(runtime, "DevilForever_ThreatMeter.Diag.Tick = function() end")
    fight(runtime)
    lua(runtime, "calls = {}; tick(.5)")
    assert dict(runtime.eval("calls")) == {"player": 1}
    assert view(runtime)["danger"] == 1, "warning without the window"
    lua(runtime, "showMeter(403, 200, 30, 22); calls = {}; tick(.5)")
    assert set(dict(runtime.eval("calls"))) >= {"player", "party1", "party2"}
    lua(runtime, "hideMeter(); tick(.5)")
    assert view(runtime)["danger"] == 1
    print("PASS hidden window: the warning works and only the player is read; shown window reads the group")


def check_meter_objects_and_stale():
    runtime = meter_session(raid_setup(40) + "\nunits.raid3.threat = {true, 3, 100, 100, 99999}")
    fight(runtime)
    for _ in range(6):
        step(runtime)
    before = runtime.eval("created")
    for _ in range(30):
        step(runtime)
    lua(runtime, 'fire("PLAYER_TARGET_CHANGED"); tick(.5)')
    assert runtime.eval("created") == before, (before, runtime.eval("created"))
    assert len(meter_view(runtime)) == 6
    # The group shrinks: the reused rows keep no old text.
    lua(runtime, 'group.inRaid, group.size = false, 2; unit("party1", {threat = {false, 1, 30, 30, 300}}); '
                 'fire("GROUP_ROSTER_UPDATE"); tick(.5)')
    view = meter_view(runtime)
    assert units_of(view) == ["player", "", "party1", "pet"], units_of(view)
    ok = runtime.eval("{hiddenRowsBlank()}")
    assert ok[1], ok[2]
    # Secret to readable on the same rows: plain text again.
    lua(runtime, "units.party1.threat = {S, S, S, S, S}; tick(.5)")
    lua(runtime, "units.party1.threat = {false, 1, 30, 30, 300}; tick(.5)")
    party1 = next(r for r in meter_view(runtime) if r["unit"] == "party1")
    assert not party1["secretBar"] and not party1["secretPct"] and party1["pct"] == "30%"
    assert runtime.eval("created") == before
    # Test mode fills the window with the sample rows; out of combat and test mode it is empty.
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED")')
    assert meter_view(runtime) == []
    lua(runtime, "DevilForever_ThreatMeter:SetTestMode(true); tick(.3)")
    names = [r["name"] for r in meter_view(runtime)]
    assert names[0] == "탱커" and "나" in names and "소환수" in names, names
    lua(runtime, "DevilForever_ThreatMeter:SetTestMode(false)")
    assert meter_view(runtime) == []
    clean(runtime)
    print("PASS objects and reuse: no frame, texture or font string made per pass once the rows exist; shrinking "
          "group and secret-to-readable leave no old text; test mode draws the sample rows, empty after it")


def check_meter_garbage():
    """Shown meter in a raid of 41 rows: no growth once the sample rings are full. The stub's own
    allocating setters are replaced so only the addon is measured."""
    runtime = meter_session(raid_setup(40) + "\nunits.raid3.threat = {true, 3, 100, 100, 99999}")
    fight(runtime)
    for _ in range(10):
        step(runtime)
    lua(runtime, """local O = getmetatable(DevilForever_ThreatMeter.Meter.rows[1].name).__index
O.SetFormattedText = function(self, fmt) self.text = fmt end
O.SetStatusBarColor = function() end
O.SetColorTexture = function() end
O.SetTexCoord = function() end""")
    growth = runtime.eval("""(function()
      collectgarbage("collect"); collectgarbage("stop")
      for i = 1, 400 do DevilForever_ThreatMeter:Pass() end
      local before = collectgarbage("count")
      for i = 1, 400 do DevilForever_ThreatMeter:Pass() end
      local after = collectgarbage("count")
      collectgarbage("restart")
      return after - before end)()""")
    assert growth < 1, "%.2f KB" % growth
    print("PASS meter garbage: %.3f KB over 400 shown-window raid passes after the sample rings filled" % growth)


# ---------------------------------------------------------------------------------------------
# Meter fixes: number units, readable text, full-width line

SHORT_CASES = ((999.4, "999"), (999.5, "1k"), (999.99, "1k"), (1000, "1k"), (999499, "999k"), (999500, "1M"),
               (1e6, "1M"))

HOLDER_PARTY = """
group.inGroup, group.inRaid, group.size = true, false, 2
unit("party1", {id = "p1", class = "WARRIOR", role = "TANK", threat = {true, 3, 100, 100, 100}})
units.player.threat = {false, 1, 50, 50, 100}
"""


def check_meter_fixes():
    for number, text in SHORT_CASES:
        # value column raw / 100, difference to the holder, and the line's gap (scaled 50: gap = raw / 100).
        runtime = meter_session(HOLDER_PARTY, (800, 200, 30, 22))
        lua(runtime, "DevilForever_ThreatMeter.Settings:Set('difference', true)")
        raw = number * 100
        lua(runtime, "units.player.threat = {false, 1, 50, 50, %r}; units.party1.threat = {true, 3, 100, 100, %r}"
            % (raw, 2 * raw))
        fight(runtime)
        view = meter_view(runtime)
        player = next(r for r in view if r["unit"] == "player")
        line = next(r for r in view if r["line"])
        assert player["value"] == text, (number, player["value"])
        assert player["diff"] == "-" + text, (number, player["diff"])
        assert line["name"] == "어그로까지 " + text, (number, line["name"])
        # per second: raw rising by number * 100 per second for 2 s.
        runtime = meter_session(HOLDER_PARTY, (800, 200, 30, 22))
        lua(runtime, "DevilForever_ThreatMeter.Settings:Set('perSecond', true)")
        lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
        for k in range(5):
            lua(runtime, "units.player.threat = {false, 1, 50, 50, %r}; tick(.5)" % (1 + k * number * 50))
        player = next(r for r in meter_view(runtime) if r["unit"] == "player")
        assert player["ps"] == text + "/s", (number, player["ps"])
        for row in meter_view(runtime):
            for key in ("value", "ps", "diff", "name"):
                assert "e+" not in row[key], row
    # Readable text on every class colour: dark shadow on every text; outline follows the instance.
    runtime = meter_session(PARTY5)
    fight(runtime)
    texts = runtime.eval("""(function() local out = {}
      for _, r in ipairs(DevilForever_ThreatMeter.Meter.rows) do
        for _, key in ipairs({"name", "value", "pct", "perSecond", "difference"}) do out[#out + 1] = r[key] end
      end return out end)()""")
    for i in range(1, len(dict(texts)) + 1):
        t = texts[i]
        color, offset = t.shadowColor, t.shadowOffset
        assert color[1] == 0 and color[2] == 0 and color[3] == 0 and color[4] == 1, i
        assert offset[1] != 0 and offset[2] != 0 and t.flags == "OUTLINE", i
    lua(runtime, "meterInstance.row_info.textL_outline = false; Details:SendEvent('DETAILS_OPTIONS_MODIFIED', nil, meterInstance)")
    row = runtime.eval("DevilForever_ThreatMeter.Meter.rows[1]")
    assert row.name.flags == "" and row.name.shadowColor[4] == 1
    # The line uses the whole row; the widget gets the name column back as a member.
    runtime = meter_session(PARTY5)
    fight(runtime)
    meter = runtime.eval("DevilForever_ThreatMeter.Meter")
    cols = meter.columns
    line_index = next(i for i in range(1, 7) if meter.rows[i].isLine)
    name = meter.rows[line_index].name
    assert name.points[1][4] == cols.pad and abs(name.width - (403 - 2 * cols.pad)) < 1e-9
    lua(runtime, "units.player.threat = {true, 3, 100, 100, 12000}; units.party1.threat = {false, 1, 90, 90, 9000}; tick(.5)")
    reused = meter.rows[line_index]
    assert not reused.isLine
    assert reused.name.points[1][4] == cols.mark + cols.pad and abs(reused.name.width - cols.name) < 1e-9
    print("PASS meter fixes: 999.4/999.5/999.99/1000/999499/999500/1e6 print 999, 1k, 1k, 1k, 999k, 1M, 1M in the "
          "value, per second, difference and line texts (no exponent); dark shadow on every text with the "
          "instance's outline; line over the full row, name column restored on reuse")


# ---------------------------------------------------------------------------------------------
# Options, saved settings, locales, diagnostics

def lua_literal(value):
    if isinstance(value, dict):
        return "{" + ", ".join("[%s] = %s" % (lua_literal(k), lua_literal(v)) for k, v in value.items()) + "}"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return repr(value)
    if isinstance(value, str):
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    raise TypeError(type(value))


def to_py(value):
    """Plain Python copy of a Lua table (the saved data carried to the next login)."""
    if lupa_type(value) == "table":
        return {key: to_py(item) for key, item in value.items()}
    return value


def saved_db(runtime):
    return to_py(runtime.globals().DevilForever_ThreatMeterDB)


def reload(runtime, setup=""):
    """Next login with the saved table of runtime."""
    return session(setup, saved="DevilForever_ThreatMeterDB = " + lua_literal(saved_db(runtime)))


def options_session(setup=PARTY):
    runtime = session(setup)
    lua(runtime, ALERT_LUA)
    lua(runtime, METER_LUA)
    lua(runtime, "DevilForever_ThreatMeter.Options:Open()")
    return runtime


def check_options():
    runtime = options_session(PARTY + "units.player.threat = {false, 1, 90, 90, 900}")
    g = runtime.globals()
    tm = g.DevilForever_ThreatMeter
    panel = tm.Options.panel
    assert panel.shown and panel.movable and panel.strata == "DIALOG" and panel.clamped
    assert "DevilForever_ThreatMeterOptions" in runtime.eval("UISpecialFrames").values()
    assert runtime.eval("CloseSpecialWindows()") is True and not panel.shown, "Escape closes the panel"
    g.SlashCmdList.DFTHREAT("")
    assert panel.shown, "/dfthreat opens it"
    g.SlashCmdList.DFTHREAT("")
    assert not panel.shown, "/dfthreat again closes it"
    lua(runtime, "DevilForever_ThreatMeter.Options:Open()")
    lua(runtime, "showMeter(403, 200, 30, 22)")
    fight(runtime)
    assert result(runtime).stage == "danger"
    get = lambda key: runtime.eval("DevilForever_ThreatMeter.Settings:Get('%s')" % key)
    # Warnings off: the warning goes at once.
    lua(runtime, "optionControl = function(key) return DevilForever_ThreatMeter.Options.controls[key] end")
    lua(runtime, "optionControl('enabled'):Click()")
    assert get("enabled") is False and result(runtime).stage == "off" and view(runtime)["danger"] == 0
    lua(runtime, "optionControl('enabled'):Click(); tick(.5)")
    assert get("enabled") is True and result(runtime).stage == "danger"
    # Threshold and strength sliders.
    lua(runtime, "optionControl('threshold'):SetValue(70.4); tick(.5)")
    assert get("threshold") == 70 and runtime.eval("DevilForever_ThreatMeter.Alert.danger.tint.max") == 70
    assert runtime.eval("optionControl('threshold').valueText.text") == "70%"
    lua(runtime, "optionControl('strength'):SetValue(1.5); tick(.5)")
    assert abs(get("strength") - 1.5) < 1e-9
    assert abs(runtime.eval("DevilForever_ThreatMeter.Alert.danger.tint.color[4]") - .15) < 1e-9
    assert runtime.eval("optionControl('strength').valueText.text") == "150%"
    # Tint and sound.
    lua(runtime, "optionControl('tint'):Click(); tick(.5)")
    assert get("tint") is False and runtime.eval("DevilForever_ThreatMeter.Alert.danger.tint.shown") is False
    lua(runtime, "optionControl('sound'):Click()")
    assert get("sound") is True
    # Role.
    lua(runtime, "optionControl('role').tank:Click(); tick(.5)")
    assert get("role") == "tank" and tm.role == "tank"
    assert runtime.eval("optionControl('role').tank:GetChecked()") and not runtime.eval("optionControl('role').auto:GetChecked()")
    lua(runtime, "optionControl('role').damage:Click(); tick(.5)")
    assert get("role") == "damage" and tm.role == "damage"
    # Extra meter columns relayout the window at once.
    lua(runtime, "optionControl('perSecond'):Click()")
    assert get("perSecond") is True and tm.Meter.columns.perSecond > 0
    lua(runtime, "optionControl('difference'):Click()")
    assert get("difference") is True
    # Test button: unavailable in combat, with the reason.
    assert runtime.eval("DevilForever_ThreatMeter.Options.test.enabled") is False
    assert runtime.eval("DevilForever_ThreatMeter.Options.status.text") == "전투 중에는 시험할 수 없습니다."
    lua(runtime, "DevilForever_ThreatMeter.Options.test:Click()")
    assert tm.testMode is False
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED")')
    assert runtime.eval("DevilForever_ThreatMeter.Options.test.enabled") is True
    assert runtime.eval("DevilForever_ThreatMeter.Options.status.text") == ""
    lua(runtime, "DevilForever_ThreatMeter.Options.test:Click()")
    assert tm.testMode is True and runtime.eval("DevilForever_ThreatMeter.Options.test.text") == "시험 끝"
    lua(runtime, "DevilForever_ThreatMeter.Options.test:Click()")
    assert tm.testMode is False and runtime.eval("DevilForever_ThreatMeter.Options.test.text") == "시험 시작"
    # Reset to defaults.
    lua(runtime, "DevilForever_ThreatMeter.Options.reset:Click()")
    for key, value in (("enabled", True), ("threshold", 80), ("strength", 1), ("tint", True), ("sound", False),
                       ("role", "auto"), ("perSecond", False), ("difference", False)):
        assert get(key) == value, key
    assert runtime.eval("optionControl('threshold').value") == 80 and runtime.eval("optionControl('tint'):GetChecked()")
    # Opening in combat is allowed; English client.
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED"); DevilForever_ThreatMeter.Options.panel:Hide(); DevilForever_ThreatMeter.Options:Open()')
    assert panel.shown
    english = session(setup='locale = "enUS"')
    lua(english, "DevilForever_ThreatMeter.Options:Open()")
    assert english.eval("DevilForever_ThreatMeter.Options.status ~= nil")
    assert english.eval("DevilForever_ThreatMeter.Options.test.text") == "Start test"
    print("PASS options: movable panel, Escape and /dfthreat, every control (warnings, threshold, strength, tint, "
          "sound, role, per second, difference, test, reset) changes its setting and takes effect at once; test "
          "unavailable in combat with the reason; opens in combat; English on other clients")


def check_saved_settings():
    runtime = options_session()
    lua(runtime, "optionControl = function(key) return DevilForever_ThreatMeter.Options.controls[key] end")
    lua(runtime, "optionControl('threshold'):SetValue(65); optionControl('sound'):Click(); "
                 "optionControl('role').tank:Click(); optionControl('perSecond'):Click()")
    later = reload(runtime)
    s = later.globals().DevilForever_ThreatMeterDB.settings
    assert s.threshold == 65 and s.sound is True and s.role == "tank" and s.perSecond is True and s.enabled is True
    lua(later, "DevilForever_ThreatMeter.Options:Open()")
    assert later.eval("DevilForever_ThreatMeter.Options.controls.threshold.value") == 65
    # Damaged tables: settings, diag set, contexts and counts.
    damaged = session(saved='''DevilForever_ThreatMeterDB = {schema = "x", settings = {threshold = {}, role = 3},
      diag = {previous = 4, current = {addon = "0.1.0", build = "1.60.1/71542", display = 7,
        contexts = {[1] = {}, bad = 5, ["party|party|elite"] = {samples = -2, playerScaled = {readable = "x", secret = 2}, junk = 9}}}}}''')
    db = damaged.globals().DevilForever_ThreatMeterDB
    assert db.schema == 1 and db.settings.threshold == 80 and db.settings.role == "auto"
    current = db.diag.current
    ctx = current.contexts["party|party|elite"]
    assert damaged.eval("type(DevilForever_ThreatMeterDB.diag.current.display)") == "table"
    assert ctx.samples == 0 and ctx.playerScaled.readable == 0 and ctx.playerScaled.secret == 2 and ctx.junk is None
    assert current.contexts.bad is None and damaged.eval("DevilForever_ThreatMeterDB.diag.current.contexts[1]") is None
    assert db.diag.previous is None
    print("PASS saved settings: panel changes survive a reload through the saved table; damaged settings, diag set, "
          "contexts and counts repaired")


def check_locales():
    runtime = session()
    locales = runtime.eval("DevilForever_ThreatMeter.locales")
    en, ko = set(dict(locales.enUS)), set(dict(locales.koKR))
    assert en == ko, (en ^ ko)
    for key in en:
        assert isinstance(locales.koKR[key], str) and locales.koKR[key], key
    print("PASS locales: koKR and enUS have the same %d keys" % len(en))


def diag_session(setup=PARTY):
    runtime = session(setup)
    lua(runtime, ALERT_LUA)
    return runtime


def ctx_of(runtime, key):
    return runtime.eval('DevilForever_ThreatMeterDB.diag.current.contexts["%s"]' % key)


def check_diag():
    runtime = diag_session(PARTY + "units.player.threat = {false, 1, SV(50), 50, A}; units.party1.threat = 'ERR'; "
                           "situation = S")
    fight(runtime)
    for _ in range(9):
        step(runtime)
    # Passes at .5 .. 5.0 s; samples every 2 s: .5, 2.5, 4.5.
    ctx = ctx_of(runtime, "party|party|elite")
    assert ctx.samples == 3, ctx.samples
    for field, kind in (("playerTanking", "readable"), ("playerStatus", "readable"), ("playerScaled", "secret"),
                        ("playerRaw", "absent"), ("otherTanking", "error"), ("otherStatus", "error"),
                        ("otherScaled", "error"), ("otherRaw", "error"), ("situation", "secret")):
        counts = dict(ctx[field])
        assert counts[kind] == 3 and sum(counts.values()) == 3, (field, counts)
    display = runtime.eval("DevilForever_ThreatMeterDB.diag.current.display")
    assert display.setValue == "ok" and display.alpha is None
    current = runtime.eval("DevilForever_ThreatMeterDB.diag.current")
    assert current.addon == "0.1.0" and current.build == "1.60.1/71542"
    # Contexts: boss by level -1, raid, solo, unknown classification, other instance type.
    for setup, key in (("targetLevel = -1", "party|party|boss"), ("targetClass = 'normal'", "party|party|normal"),
                       ("targetClass = S", "party|party|unknown"), ("instanceInfo = {'X', 'zzz'}", "party|other|elite"),
                       ("instanceInfo = {'X', 'none'}; targetClass = 'rareelite'", "party|none|elite")):
        runtime = diag_session(PARTY + setup)
        fight(runtime)
        assert ctx_of(runtime, key) is not None, (setup, key)
    solo = diag_session("units.player.threat = {S, 3, 99, 99, 9}")
    fight(solo)
    ctx = ctx_of(solo, "solo|party|elite")
    assert ctx.samples == 1 and ctx.otherScaled is None and ctx.playerTanking.secret == 1
    assert solo.eval("DevilForever_ThreatMeterDB.diag.current.display.alpha") == "ok"
    # Meter hidden (default) and raid: still sampled with three calls, not a raid read.
    raid = diag_session(raid_setup(40))
    lua(raid, 'fire("PLAYER_REGEN_DISABLED"); tick(.5); calls = {}; DevilForever_ThreatMeter.Diag:Sample()')
    assert dict(raid.eval("calls")) == {"player": 1, "raid1": 1}
    # Display checks once per session, on their own widgets; error texts checked and shortened.
    for error_value, expected in (('makeSecret("errtext")', "secret"), ('string.rep("x", 500)', "x" * 120)):
        runtime = diag_session(PARTY + "units.player.threat = {SV(true), 1, SV(60), 60, 600}")
        lua(runtime, "local d = DevilForever_ThreatMeter.Diag; setCalls = 0; "
                     "d.hiddenBar.SetValue = function(_, v) if issecretvalue(v) then setCalls = setCalls + 1; "
                     "error(%s, 0) end end" % error_value)
        fight(runtime)
        for _ in range(8):
            step(runtime)
        assert runtime.eval("DevilForever_ThreatMeterDB.diag.current.display.setValue") == expected
        assert runtime.eval("setCalls") == 1, "once per session"
        assert runtime.eval("leak(false)") is None
        assert not runtime.eval("issecretvalue(DevilForever_ThreatMeter.Diag.hiddenFrame.alphaFlag)")
    # Another addon version or client build: the old set kept once as previous, a new one started.
    first = diag_session(PARTY + "units.player.threat = {false, 1, 40, 40, 400}")
    fight(first)
    newer = reload(first, 'addonVersion = "0.2.0"')
    diag = newer.globals().DevilForever_ThreatMeterDB.diag
    assert diag.previous.addon == "0.1.0" and diag.previous.contexts["party|party|elite"].samples == 1
    assert diag.current.addon == "0.2.0" and len(dict(diag.current.contexts)) == 0
    rebuilt = reload(newer, 'addonVersion = "0.2.0"; buildInfo = {"1.60.2", "72000", "x", 16002}')
    diag = rebuilt.globals().DevilForever_ThreatMeterDB.diag
    assert diag.previous.addon == "0.2.0" and diag.previous.build == "1.60.1/71542"
    assert diag.current.build == "1.60.2/72000"
    same = reload(rebuilt, 'addonVersion = "0.2.0"; buildInfo = {"1.60.2", "72000", "x", 16002}')
    assert same.globals().DevilForever_ThreatMeterDB.diag.previous.addon == "0.2.0"
    # Bounded: every group, instance and mob kind gives at most 3 x 8 x 4 keys with the fixed fields.
    runtime = diag_session(PARTY)
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
    keys = 0
    for group in ("group.inGroup, group.inRaid = false, false", "group.inGroup, group.inRaid = true, false",
                  "group.inGroup, group.inRaid = true, true"):
        for instance in ("none", "party", "raid", "pvp", "arena", "scenario", "weird1", "weird2"):
            for mob in ("targetClass, targetLevel = 'worldboss', 60", "targetClass, targetLevel = 'elite', 60",
                        "targetClass, targetLevel = 'trivial', 60", "targetClass, targetLevel = S, 60"):
                lua(runtime, "%s; instanceInfo = {'X', '%s'}; %s; DevilForever_ThreatMeter.Diag:Sample()" % (group, instance, mob))
    contexts = dict(runtime.eval("DevilForever_ThreatMeterDB.diag.current.contexts"))
    assert len(contexts) <= 3 * 8 * 4 and len(contexts) == 3 * 7 * 4, len(contexts)
    allowed = set(runtime.eval("DevilForever_ThreatMeter.Diag.FIELDS").values()) | {"samples"}
    for ctx in contexts.values():
        assert set(dict(ctx)) <= allowed
    print("PASS diagnostics: counts per field against known readable/secret/absent/error inputs every 2 s, "
          "context keys (group, instance, boss by level or classification, elite, normal, unknown, other), solo, "
          "hidden meter in a raid sampled with three calls, display checks once per session with secret and long "
          "error texts, previous set kept once on a new version or build, bounded keys and fields")


def scan_saved(db, forbidden_strings, forbidden_numbers):
    found = []

    def walk(value, path):
        if isinstance(value, dict):
            for k, v in value.items():
                walk(k, path + "[key]")
                walk(v, path + "." + str(k))
        elif isinstance(value, str):
            for bad in forbidden_strings:
                if bad in value:
                    found.append((path, value))
        elif isinstance(value, (int, float)) and not isinstance(value, bool):
            if value in forbidden_numbers:
                found.append((path, value))
        elif not isinstance(value, bool):
            found.append((path, type(value).__name__))
    walk(db, "DB")
    return found


def check_saved_privacy():
    setup = '''
group.inGroup, group.inRaid, group.size = true, false, 3
units.player.name = "Zarathustra"
unit("party1", {id = "p1", name = "Brunhilde", class = "PRIEST", role = "TANK", threat = {true, 3, 100, 100, 765432}})
unit("party2", {id = "p2", name = "Kunigunde", class = "ROGUE", threat = {false, 1, SV(73.25), SV(73.25), SV(123457)}})
units.player.threat = {false, 1, 81.75, 81.75, 234567}
target.guid = "Creature-0-4242-1-777-12345-0000ABCDEF"
situation = 2
'''
    runtime = diag_session(setup)
    lua(runtime, METER_LUA)
    lua(runtime, "showMeter(403, 200, 30, 22)")
    lua(runtime, 'DevilForever_ThreatMeter.Options:Open()')
    fight(runtime)
    for _ in range(12):
        step(runtime)
    lua(runtime, "units.player.threat = {SV(true), 3, SV(100), SV(100), SV(345678)}")
    for _ in range(6):
        step(runtime)
    db = saved_db(runtime)
    assert "diag" in db and db["diag"]["current"]["contexts"]
    found = scan_saved(db, ("Zarathustra", "Brunhilde", "Kunigunde", "Creature-", "ABCDEF"),
                       (765432, 7654.32, 73.25, 123457, 1234.57, 81.75, 234567, 2345.67, 345678, 3456.78))
    assert not found, found
    assert runtime.eval("""(function()
      local function walk(t) for k, v in pairs(t) do
        if issecretvalue(k) or issecretvalue(v) then return false end
        if type(v) == "table" and not walk(v) then return false end end return true end
      return walk(DevilForever_ThreatMeterDB) end)()""")
    print("PASS saved table: after combat with names, GUID, readable and secret threat values the whole saved table "
          "holds no name, GUID, threat number or secret, only settings, counts, context keys and display results")


# ---------------------------------------------------------------------------------------------
# New work: no six consecutive identical non-trivial lines shared with the four sources

SOURCES = Path("D:/Projects/Project_WF/_local_only/ThreatSources-20261222/Sources")
TRIVIAL = re.compile(r"^(end|else|do|then|\}|\{|\)|\]|return|break|end\)|end,|\},|local _|--.*|)$")


def normalized(path):
    lines = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = " ".join(raw.split())
        if len(line) < 6 or TRIVIAL.match(line):
            continue
        lines.append(line)
    return lines


def check_no_copy():
    assert SOURCES.is_dir(), SOURCES
    windows = set()
    files = 0
    for path in SOURCES.rglob("*.lua"):
        lines = normalized(path)
        files += 1
        for i in range(len(lines) - 5):
            windows.add(tuple(lines[i:i + 6]))
    hits = []
    ours = [ADDON / name for name in toc_files()]
    for path in ours:
        lines = normalized(path)
        for i in range(len(lines) - 5):
            if tuple(lines[i:i + 6]) in windows:
                hits.append((path.name, i, lines[i]))
    assert not hits, hits[:5]
    print("PASS no copy: %d own files against %d source Lua files, no 6 consecutive identical non-trivial lines"
          % (len(ours), files))


# ---------------------------------------------------------------------------------------------
# Review fixes: secret flow (C1, M4), corpse (M1), target's target (M2), stance grace (M3)

# Fields that hold secrets, client calls whose results may be secret, and helpers that pass such
# results on. Every later use of them in the same function is checked, not only the first.
SECRET_FIELDS = ("tankingSecret", "scaledSecret", "rawSecret", "nameSecret", "redFlag", "dangerSecret")
SECRET_CALLS = ("UnitDetailedThreatSituation", "UnitThreatSituation", "UnitName", "UnitClass", "UnitGroupRolesAssigned",
                "UnitIsUnit", "GetPartyAssignment", "UnitClassification", "UnitLevel")
SECRET_HELPERS = ("countUnit",)
LEFT_BAD = re.compile(r"(?:\bif|\bnot|\band|\bor|\belseif|\bwhile|\buntil|==|~=|<=|>=|<|>|\.\.|\[|#|[+*/%^]|[^-]-)\s*$")
RIGHT_BAD = re.compile(r"^\s*(?:and\b|or\b|then\b|do\b|==|~=|<=|>=|<|>|\.\.|\[|[+*/%^]|-(?!-))")
TOP_FUNCTION = re.compile(r"^(?:local\s+)?function\b|^[\w.:]+\s*=\s*function\b", re.M)
SECRET_ASSIGN = re.compile(r"local\s+([\w\s,]+?)\s*=\s*(?:pcall\(\s*(?:\w+\.)?(%s)\b|(%s)\()"
                           % ("|".join(SECRET_CALLS), "|".join(SECRET_HELPERS)))


def bad_context(text, start, end):
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", end)
    left = text[line_start:start]
    right = text[end:line_end if line_end >= 0 else len(text)]
    return LEFT_BAD.search(left) or RIGHT_BAD.match(right)


def secret_uses(text):
    """Places where a secret-capable value meets a truth test, comparison, arithmetic, concatenation
    or table index, function by function."""
    text = strip_comments(text)
    starts = [m.start() for m in TOP_FUNCTION.finditer(text)] + [len(text)]
    found = []
    for a, b in zip([0] + starts[:-1], starts):
        chunk = text[a:b]
        for field in SECRET_FIELDS:
            for m in re.finditer(r"[\w.]*\.%s\b" % field, chunk):
                if bad_context(chunk, m.start(), m.end()):
                    found.append(chunk[chunk.rfind("\n", 0, m.start()) + 1:chunk.find("\n", m.end())].strip())
        for m in SECRET_ASSIGN.finditer(chunk):
            names = [n.strip() for n in m.group(1).split(",")]
            if m.group(2):
                names = names[1:]
            for name in names:
                if name == "_" or name.endswith("Kind"):
                    continue
                guarded = None
                guard = re.search(r"secret\(\s*%s\s*\)" % name, chunk[m.end():])
                if guard:
                    guarded = m.end() + guard.start()
                for use in re.finditer(r"(?<![\w.])%s\b" % name, chunk[m.end():]):
                    at = m.end() + use.start()
                    if guarded is not None and at >= guarded:
                        break
                    if bad_context(chunk, at, at + len(name)):
                        found.append(chunk[chunk.rfind("\n", 0, at) + 1:chunk.find("\n", at)].strip())
    return found


OLD_C1 = '''
local function countUnit(ctx, prefix, unit)
  local ok, tanking, status, scaled, _, raw = pcall(UnitDetailedThreatSituation, unit, "target")
  local tankingKind, scaledKind = BooleanKind(tanking), NumberKind(scaled)
  return tankingKind == "s" and tanking or nil, scaledKind == "s" and scaled or nil
end

function Diag:Sample()
  local tanking, scaled = countUnit(ctx, "player", "player")
  local other = firstOther()
  if other then
    local otherTanking, otherScaled = countUnit(ctx, "other", other)
    tanking, scaled = tanking or otherTanking, scaled or otherScaled
  end
  if scaled ~= nil then checkSetValue(scaled) end
  if tanking ~= nil then checkAlpha(tanking) end
end
'''
OLD_M4 = '''
local function paint(widget, row, holder)
  if row.nameSecret ~= nil then widget.name:SetText(row.nameSecret)
  else widget.name:SetText(row.name or "") end
end
'''


def check_secret_flow():
    old_c1 = secret_uses(OLD_C1)
    assert any("tankingKind == \"s\" and tanking" in line for line in old_c1), old_c1
    assert any("tanking or otherTanking" in line for line in old_c1), old_c1
    assert any("if scaled ~= nil" in line for line in old_c1) and any("if tanking ~= nil" in line for line in old_c1)
    old_m4 = secret_uses(OLD_M4)
    assert old_m4 == ["if row.nameSecret ~= nil then widget.name:SetText(row.nameSecret)"], old_m4
    checked = 0
    for name in toc_files():
        found = secret_uses((ADDON / name).read_text(encoding="utf-8-sig"))
        assert not found, (name, found)
        checked += 1
    print("PASS secret flow: secret fields and values from threat, name, class, role, classification and unit "
          "comparison calls (and countUnit) followed through each function; the old C1 lines (%d) and M4 line "
          "are caught; %d addon files clean" % (len(old_c1), checked))


def check_diag_cannot_stop_warning():
    runtime = session(PARTY + "units.player.threat = {false, 1, 90, 90, 900}")
    lua(runtime, ALERT_LUA)
    lua(runtime, "sampleCalls = 0; DevilForever_ThreatMeter.Diag.Sample = function() sampleCalls = sampleCalls + 1; "
                 "error('diag failure') end")
    fight(runtime)
    assert result(runtime).stage == "danger" and view(runtime)["danger"] == 1
    for _ in range(8):
        step(runtime)
    assert result(runtime).stage == "danger"
    # The failing sample is tried once per 2 s, not on every pass: passes at .5 .. 4.5 s.
    assert runtime.eval("sampleCalls") == 3, runtime.eval("sampleCalls")
    # The secret values of the other member alone are enough for the display checks.
    runtime = diag_session(PARTY + "units.player.threat = {false, 1, 40, 40, 400}; "
                           "units.party1.threat = {SV(true), 1, SV(60), SV(60), SV(600)}")
    fight(runtime)
    display = runtime.eval("DevilForever_ThreatMeterDB.diag.current.display")
    assert display.setValue == "ok" and display.alpha == "ok"
    clean(runtime)
    print("PASS diagnostics after the draw and protected: a throwing Diag leaves the warning on every pass and "
          "is retried every 2 s only; display checks decide by kind (other member's secrets)")


def check_corpse():
    runtime = meter_session(PARTY + "units.player.threat = {true, 3, 100, 100, 900}")
    lua(runtime, "resetReasons = {}; local reset = DevilForever_ThreatMeter.Reset; "
                 "DevilForever_ThreatMeter.Reset = function(self, r) resetReasons[#resetReasons + 1] = r; return reset(self, r) end")
    fight(runtime)
    assert result(runtime).stage == "red"
    lua(runtime, "target.dead = true; situation = 2; tick(.5)")
    assert result(runtime).stage == "red", "aggro from another mob while the target is a corpse"
    for _ in range(4):
        step(runtime)
    assert result(runtime).stage == "red"
    reasons = list(runtime.eval("resetReasons").values())
    assert reasons.count("targetdeath") == 1, reasons
    assert meter_view(runtime) == [], "nothing shown for a corpse"
    lua(runtime, "situation = 0; tick(.5)")
    assert result(runtime).stage == "safe" and view(runtime)["red"] == 0
    # A new target, alive, then dead: one more reset.
    lua(runtime, 'target.dead = false; target.guid = "Creature-77"; fire("PLAYER_TARGET_CHANGED"); tick(.5)')
    assert result(runtime).stage == "red" and len(meter_view(runtime)) >= 1
    lua(runtime, "target.dead = true; tick(.5); tick(.5)")
    assert list(runtime.eval("resetReasons").values()).count("targetdeath") == 2
    # Tank with a corpse targeted: no loss warning from the target rules.
    tank = meter_session(TANK)
    fight(tank)
    lua(tank, "target.dead = true; " + LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}; tick(.5)")
    assert result(tank).stage == "safe"
    clean(runtime)
    print("PASS corpse: aggro from another mob stays red with a dead target, one reset per corpse, empty meter, "
          "new target counted again; a tank gets no target-based warning from a corpse")


def check_target_of_target():
    runtime = session(PARTY + "units.player.threat = {false, 1, 40, 40, 400}; target.of = 'me'")
    lua(runtime, ALERT_LUA)
    fight(runtime)
    assert result(runtime).stage == "safe", "a readable isTanking=false beats the target's target"
    lua(runtime, "units.player.threat = {A, 1, 40, 40, 400}; tick(.5)")
    assert result(runtime).stage == "safe", "a readable status 1 beats it too"
    lua(runtime, "units.player.threat = {A, A, 40, 40, 400}; tick(.5)")
    assert result(runtime).stage == "red", "only target's target known: it counts"
    lua(runtime, "units.player.threat = {S, S, 40, 40, 400}; tick(.5)")
    assert result(runtime).red == "plain", "secret isTanking and status: the readable target's target decides"
    clean(runtime)
    print("PASS target's target: ignored when isTanking or status is readable; used when neither is")


STANCE = PARTY + '''
units.player.class = "WARRIOR"; units.player.role = "NONE"; form = 18
units.player.threat = {true, 3, 100, 100, 9000}
units.party1.threat = {false, 1, 50, 50, 500}; units.party1.role = "DAMAGER"
'''


def check_stance_grace():
    def start():
        runtime = session(STANCE)
        lua(runtime, ALERT_LUA)
        lua(runtime, "resetReasons = {}; local reset = DevilForever_ThreatMeter.Reset; "
                     "DevilForever_ThreatMeter.Reset = function(self, r) resetReasons[#resetReasons + 1] = r; return reset(self, r) end")
        fight(runtime)
        assert runtime.globals().DevilForever_ThreatMeter.role == "tank"
        return runtime
    reasons = lambda runtime: list(runtime.eval("resetReasons").values())
    # Leave the stance and come back after 3 s: still tank, no reset, the held target kept.
    runtime = start()
    lua(runtime, "form = 17")
    for _ in range(6):
        step(runtime)
    assert runtime.globals().DevilForever_ThreatMeter.role == "tank"
    lua(runtime, "form = 18; tick(.5)")
    assert "role" not in reasons(runtime) and runtime.globals().DevilForever_ThreatMeter.role == "tank"
    lua(runtime, LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}; tick(.5)")
    assert result(runtime).stage == "red", "loss after a stance dance is still a tank's loss"
    # Out of the stance: tank at 10 s, damage at 11 s with a role reset.
    runtime = start()
    lua(runtime, "form = 17")
    left = runtime.eval("now")
    while runtime.eval("now") - left < 10:
        step(runtime)
    assert runtime.globals().DevilForever_ThreatMeter.role == "tank" and "role" not in reasons(runtime)
    lua(runtime, "tick(.5); tick(.5)")
    assert runtime.globals().DevilForever_ThreatMeter.role == "damage" and "role" in reasons(runtime)
    # After the grace the old loss rule is gone: the player is a damage dealer now.
    lua(runtime, LOSE + "; units.party1.threat = {true, 3, 100, 100, 9500}; tick(.5)")
    assert result(runtime).stage == "danger", result(runtime).stage
    # An assigned role or the option wins at once, also inside the grace.
    runtime = start()
    lua(runtime, 'form = 17; tick(.5); units.player.role = "DAMAGER"; tick(.5)')
    assert runtime.globals().DevilForever_ThreatMeter.role == "damage"
    runtime = start()
    lua(runtime, "form = 17; tick(.5); DevilForever_ThreatMeter.Settings:Set('role', 'damage')")
    assert runtime.globals().DevilForever_ThreatMeter.role == "damage"
    # Out of combat the form counts at once.
    runtime = start()
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED"); form = 17')
    assert runtime.eval('DevilForever_ThreatMeter.Reader:PlayerRole("auto", now, false)') == "damage"
    print("PASS stance grace: back in the stance after 3 s without a reset and with the held target; still tank "
          "at 10 s, damage with a role reset at 11 s; assigned role and option win at once; out of combat the "
          "form counts at once")


def check_name_kind():
    runtime = meter_session(PARTY + "units.party1.threat = {false, 1, 30, 30, 300}; units.party1.name = nil; "
                            "units.player.threat = {false, 1, 50, 50, 500}")
    fight(runtime)
    names = {r["unit"]: (r["name"], r["secretName"]) for r in meter_view(runtime)}
    assert names["party1"] == ("", False) and names["player"] == ("player", False), names
    lua(runtime, "identityFault = 'secret'; tick(.5)")
    names = {r["unit"]: r["secretName"] for r in meter_view(runtime) if r["unit"]}
    assert names["party1"] and names["player"]
    lua(runtime, "identityFault = nil; tick(.5)")
    names = {r["unit"]: (r["name"], r["secretName"]) for r in meter_view(runtime)}
    assert names["player"] == ("player", False) and names["party1"] == ("", False)
    clean(runtime)
    print("PASS name kind: readable, secret and absent names drawn by kind; no stale secret name after it turns readable")


def check_stance_between_fights():
    def start():
        runtime = session(STANCE)
        lua(runtime, ALERT_LUA)
        lua(runtime, "resetReasons = {}; local reset = DevilForever_ThreatMeter.Reset; "
                     "DevilForever_ThreatMeter.Reset = function(self, r) resetReasons[#resetReasons + 1] = r; return reset(self, r) end")
        fight(runtime)
        for _ in range(3):
            step(runtime)
        assert runtime.globals().DevilForever_ThreatMeter.role == "tank"
        return runtime
    tm = lambda runtime: runtime.globals().DevilForever_ThreatMeter
    # Battle Stance taken out of combat, next fight within 10 s while holding aggro: damage and RED at once.
    runtime = start()
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED"); form = 17; tick(3); fire("PLAYER_REGEN_DISABLED"); tick(.5)')
    assert tm(runtime).role == "damage" and result(runtime).stage == "red", (tm(runtime).role, result(runtime).stage)
    lua(runtime, "resetReasons = {}")
    for _ in range(24):
        step(runtime)
        assert tm(runtime).role == "damage" and result(runtime).stage == "red"
    assert "role" not in runtime.eval("resetReasons").values()
    # Stance kept: tank through the second fight, no role change.
    runtime = start()
    lua(runtime, 'fire("PLAYER_REGEN_ENABLED"); tick(3); fire("PLAYER_REGEN_DISABLED"); tick(.5)')
    lua(runtime, "resetReasons = {}")
    for _ in range(24):
        step(runtime)
        assert tm(runtime).role == "tank" and result(runtime).stage == "safe"
    assert "role" not in runtime.eval("resetReasons").values()
    # Entering the world in combat (zoning during a fight) also ends the grace.
    runtime = start()
    lua(runtime, "form = 17; tick(.5)")
    assert tm(runtime).role == "tank", "grace inside the fight"
    lua(runtime, 'combatLock = true; fire("PLAYER_ENTERING_WORLD"); tick(.5)')
    assert tm(runtime).inCombat is True and tm(runtime).role == "damage" and result(runtime).stage == "red"
    print("PASS stance between fights: a stance left out of combat counts at the first pass of the next fight "
          "(damage, RED, no later role change); kept stance stays tank; entering the world in combat ends the grace")

def run():
    check_load()
    check_threshold()
    check_combinations()
    check_aggro_elsewhere()
    check_roles()
    check_tank()
    check_resets()
    check_solo()
    check_driver()
    check_raid_reads()
    check_garbage()
    check_alert_values()
    check_alert_flag()
    check_alert_leftovers()
    check_alert_pulse()
    check_alert_edges()
    check_alert_settings()
    check_alert_sound()
    check_alert_no_new_frames()
    check_test_mode()
    check_alert_line()
    check_meter_install()
    check_meter_window()
    check_meter_sizes()
    check_meter_members()
    check_meter_time()
    check_meter_columns()
    check_meter_secret()
    check_meter_hidden_warns()
    check_meter_objects_and_stale()
    check_meter_garbage()
    check_meter_fixes()
    check_options()
    check_saved_settings()
    check_locales()
    check_diag()
    check_saved_privacy()
    check_no_copy()
    check_secret_flow()
    check_diag_cannot_stop_warning()
    check_corpse()
    check_target_of_target()
    check_stance_grace()
    check_stance_between_fights()
    check_name_kind()
    check_static()


if __name__ == "__main__":
    run()
