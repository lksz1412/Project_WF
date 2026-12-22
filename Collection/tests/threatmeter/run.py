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
    from lupa.lua51 import LuaRuntime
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
function Object:Show() self.shown = true end
function Object:Hide() self.shown = false end
function Object:IsShown() return self.shown end
function Object:SetAllPoints(rel) plain(rel); self.points = {{"ALL", rel}} end
function Object:SetPoint(point, rel, relPoint, x, y) plain(point, rel, relPoint, x, y); self.points[#self.points + 1] = {point, rel, relPoint or point, x or 0, y or 0} end
function Object:ClearAllPoints() self.points = {} end
function Object:SetWidth(w) plain(w); self.width = w end
function Object:SetHeight(h) plain(h); self.height = h end
function Object:SetFrameStrata(strata) plain(strata); self.strata = strata end
function Object:EnableMouse(on) plain(on); self.mouse = on; if on then mouseEnabled = true end end
function Object:EnableKeyboard(on) plain(on); self.keyboard = on end
function Object:SetAlpha(a) plain(a); assert(type(a) == "number" and a >= 0 and a <= 1); self.alpha, self.alphaMode, self.alphaFlag = a, "plain", nil end
function Object:SetAlphaFromBoolean(flag, yes, no)
  plain(yes, no)
  assert(issecretvalue(flag) or type(flag) == "boolean")
  assert(type(yes) == "number" and yes >= 0 and yes <= 1 and type(no) == "number" and no >= 0 and no <= 1)
  self.alphaMode, self.alphaFlag, self.alphaTrue, self.alphaFalse, self.clientDriven = "flag", flag, yes, no, true
end
function Object:SetStatusBarTexture(t) plain(t) end
function Object:SetStatusBarColor(r, g, b, a) plain(r, g, b, a); self.color = {r, g, b, a} end
function Object:SetColorTexture(r, g, b, a) plain(r, g, b, a); self.color = {r, g, b, a} end
function Object:SetMinMaxValues(lo, hi) plain(lo, hi); self.min, self.max = lo, hi end
function Object:SetValue(v) assert(issecretvalue(v) or type(v) == "number"); self.value = v end
function Object:SetOrientation(o) plain(o); self.orientation = o end
function Object:SetReverseFill(r) plain(r); self.reverse = r end
function Object:SetText(t) self.text = t end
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
function CreateFrame(kind, name, parent)
  local f = object(kind, parent)
  frames[#frames + 1] = f
  return f
end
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
local function give(v, label)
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


def toc_files():
    lines = (ADDON / "DevilForever_ThreatMeter.toc").read_text(encoding="utf-8-sig").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def session(setup=None, saved=None):
    """Fresh client with the addon loaded and the world entered; setup runs before the files."""
    runtime = LuaRuntime(unpack_returned_tuples=True)
    runtime.execute(STUB)
    runtime.execute('unit("player", {id = "me", class = "MAGE"})')
    if saved:
        runtime.execute(saved)
    if setup:
        runtime.execute(setup)
    namespace = runtime.eval("{}")
    for name in toc_files():
        chunk = runtime.eval("function(text, name) return assert(loadstring(text, '@' .. name)) end")(
            (ADDON / name).read_text(encoding="utf-8-sig"), name)
        chunk(ADDON_NAME, namespace)
    runtime.execute('fire("ADDON_LOADED", "%s"); fire("PLAYER_ENTERING_WORLD")' % ADDON_NAME)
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
    assert files == ["Locale.lua", "Settings.lua", "Reader.lua", "Judge.lua", "Alert.lua", "Main.lua"], files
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
    stub = LuaRuntime(unpack_returned_tuples=True)
    stub.execute(STUB)
    stub.execute('unit("player", {id = "me", class = "MAGE"})')
    before = set(stub.eval("(function() local n = {} for k in pairs(_G) do n[k] = true end return n end)()").keys())
    added = {name for name in names.values() if name not in before}
    assert added == {"DevilForever_ThreatMeter", "DevilForever_ThreatMeterDB"}, added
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
    print("PASS load: toc lists the six present files in order; two globals only; defaults; enUS/koKR; "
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
             "ShouldSpellAuraBeSecret", "IsInGroup", "IsInRaid", "GetNumGroupMembers")
SECRET_FIRST = re.compile(r"^\s*local\s+ok\w*\s*,\s*([\w\s,]+?)\s*=\s*pcall\(", re.M)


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
                assert root.strata == "HIGH"
                sides = (("TOPLEFT", "TOPRIGHT", "height"), ("BOTTOMLEFT", "BOTTOMRIGHT", "height"),
                         ("TOPLEFT", "BOTTOMLEFT", "width"), ("TOPRIGHT", "BOTTOMRIGHT", "width"))
                for parts, share in ((alert.danger.bands, .012), (alert.danger.grow, .06), (alert.red.bands, .07)):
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
          "with UI scales .53/.64/1/1.15 and a later scale change; thickness 1.2%%/6%%/7%% of screen height (%d cases)"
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
    assert runtime.eval("DevilForever_ThreatMeter.Alert.caption.shown") is True
    lua(runtime, "tick(.01)")
    assert result(runtime).stage == "safe"
    lua(runtime, "tick(2)")
    out = result(runtime)
    assert out.stage == "danger" and 80 <= out.dangerValue < 81, out.dangerValue
    assert view(runtime)["danger"] == 1
    lua(runtime, "tick(.95)")
    assert 89 < result(runtime).dangerValue < 91
    lua(runtime, "tick(.95)")
    assert 98 < result(runtime).dangerValue <= 99
    assert tm.Test.player.scaled == result(runtime).dangerValue
    lua(runtime, "tick(.2)")
    out = result(runtime)
    assert out.stage == "red" and view(runtime)["strong"] and view(runtime)["danger"] == 0
    assert tm.Test.holderIndex == 2 and tm.Test.player.tanking is True
    lua(runtime, "tick(2)")
    assert result(runtime).stage == "safe", "repeats"
    assert tm.Test.count == 5 and tm.Test.rows[5].isPet is True and tm.Test.rows[1].assigned == "TANK"
    # Combat start ends it and clears everything; it cannot start in combat.
    lua(runtime, "tick(2.1)")
    assert result(runtime).stage == "danger"
    lua(runtime, 'fire("PLAYER_REGEN_DISABLED")')
    assert tm.testMode is False and runtime.eval("DevilForever_ThreatMeter.Alert.caption.shown") is False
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
    assert_hygiene(runtime)
    print("PASS test mode: solo, safe -> DANGER 80..99 -> RED 2 s each, repeating, sample rows for the meter, "
          "caption, ends at combat start, refused in combat, off clears everything")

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
    check_static()


if __name__ == "__main__":
    run()
