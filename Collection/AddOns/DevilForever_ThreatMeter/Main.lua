
local TM = DevilForever_ThreatMeter
local Reader, Judge, Settings = TM.Reader, TM.Judge, TM.Settings
local secret = TM.IsSecret

-- Redraw at most every MIN_GAP seconds after an event, and at least every MAX_GAP seconds.
local MIN_GAP, MAX_GAP = .2, .5
-- Modules told about every reset, in this order, when they are loaded.
local RESET_ORDER = {"Alert", "Meter", "Diag"}

TM.inCombat = false
TM.testMode = false
TM.dirty = true
TM.role = nil
TM.wasInGroup = false
TM.result = Judge.out

local ctx = {active = false, role = "damage", threshold = 80}
TM.ctx = ctx

local frame = CreateFrame("Frame")
TM.frame = frame
local elapsed = 0

-- Clears every layer, every remembered value and the hysteresis.
-- reason: target, targetdeath, combat, group, role, option, death, world, test.
function TM:Reset(reason)
  Judge:Reset(reason)
  Reader:ClearValues()
  for i = 1, #RESET_ORDER do
    local module = TM[RESET_ORDER[i]]
    if module and module.Reset then module:Reset(reason) end
  end
  self.result = Judge.out
end

-- Test mode: safe TEST_SAFE s, DANGER rising from the threshold to 99 over TEST_DANGER s, RED
-- TEST_RED s (the strong pulse, then the faint one), repeating. TM.Test has the shape the meter
-- reads from Reader (rows, count, player, holderIndex) with sample rows; all values readable.
local TEST_SAFE, TEST_DANGER, TEST_RED, TEST_TOP = 2, 2, 5, 99
local testStart = 0
local testOut = {
  stage = "safe", red = "none", danger = "none", dangerValue = 0,
  redFlag = nil, redInvert = false, dangerSecret = nil,
  redStarted = false, dangerStarted = false, role = "damage",
}
local testLast = "safe"

local function sampleRow(name, class, assigned, scaled, raw, holder, isPlayer, isPet)
  return {
    unit = nil, name = name, nameKind = "r", class = class, assigned = assigned, isPlayer = isPlayer, isPet = isPet,
    role = assigned == "TANK" and "tank" or (isPet and "unknown" or "nontank"), active = true,
    tankingKind = "r", tanking = holder, statusKind = "r", status = holder and 3 or 1,
    scaledKind = "r", scaled = scaled, rawKind = "r", raw = raw, ttKind = "a", readPass = 1,
  }
end

local L = TM.L
local Test = {
  rows = {
    sampleRow(L.TEST_TANK, "WARRIOR", "TANK", 100, 1840000, true, false, false),
    sampleRow(L.TEST_YOU, "MAGE", "DAMAGER", 60, 1104000, false, true, false),
    sampleRow(L.TEST_DAMAGE, "ROGUE", "DAMAGER", 66, 1210000, false, false, false),
    sampleRow(L.TEST_HEALER, "PRIEST", "HEALER", 33, 600000, false, false, false),
    sampleRow(L.TEST_PET, "HUNTER", nil, 12, 220000, false, false, true),
  },
  count = 5, holderIndex = 1,
}
Test.player = Test.rows[2]
TM.Test = Test

local function testPass(self)
  local threshold = Settings:Get("threshold")
  local t = (GetTime() - testStart) % (TEST_SAFE + TEST_DANGER + TEST_RED)
  local tank, player = Test.rows[1], Test.rows[2]
  local stage, value = "safe", 0
  if t >= TEST_SAFE + TEST_DANGER then
    stage, value = "red", 100
  elseif t >= TEST_SAFE then
    stage = "danger"
    value = threshold + (TEST_TOP - threshold) * (t - TEST_SAFE) / TEST_DANGER
    if value > TEST_TOP then value = TEST_TOP end
  else
    value = threshold - 20
  end
  testOut.stage, testOut.role = stage, self.role or "damage"
  testOut.red = stage == "red" and "plain" or "none"
  testOut.danger = stage == "danger" and "plain" or "none"
  testOut.dangerValue = stage == "danger" and value or 0
  testOut.redStarted = stage == "red" and testLast ~= "red"
  testOut.dangerStarted = stage == "danger" and testLast ~= "danger"
  testLast = stage
  local holder = stage == "red"
  player.tanking, player.status, player.scaled = holder, holder and 3 or 1, value
  player.raw, player.readPass = value * 18400, player.readPass + 1
  tank.tanking, tank.status, tank.scaled = not holder, holder and 1 or 3, holder and 95 or 100
  Test.holderIndex = holder and 2 or 1
  self.result = testOut
  if TM.Alert and TM.Alert.Draw then TM.Alert:Draw(testOut) end
  if TM.Meter and TM.Meter.Draw then TM.Meter:Draw(Test, testOut) end
  self.dirty = true
end

-- Test mode works solo and out of combat only; combat start ends it. Returns true when the
-- requested state is in place.
function TM:SetTestMode(on)
  on = on == true
  if on and self.inCombat then return false end
  if on == self.testMode then return true end
  self.testMode = on
  self:Reset("test")
  testStart, testLast = GetTime(), "safe"
  if TM.Alert and TM.Alert.SetTestCaption then TM.Alert:SetTestCaption(on) end
  self.dirty = true
  self:UpdateDriver()
  return true
end

local function meterShown()
  local meter = TM.Meter
  return meter ~= nil and meter.IsShown ~= nil and meter:IsShown() == true
end

-- One read, judgement and draw.
function TM:Pass()
  self.dirty, elapsed = false, 0
  if not Settings.values then return end
  if self.testMode then return testPass(self) end
  local role = Reader:PlayerRole(Settings:Get("role"), GetTime(), self.inCombat)
  if self.role ~= nil and role ~= self.role then self:Reset("role") end
  self.role = role
  if Reader.stale then Reader:BuildRoster() end
  ctx.active = Settings:Get("enabled") == true and Reader.inGroup and self.inCombat and not Reader:PlayerDead()
  ctx.role, ctx.threshold = role, Settings:Get("threshold")
  -- Nothing is read while warnings are closed and the meter is hidden. A damage dealer with the
  -- meter hidden needs only the own row; a tank always reads the others.
  local shown = meterShown()
  if ctx.active or shown then
    Reader:Read(role == "tank" or shown)
  else
    Reader:ClearValues()
  end
  local result = Judge:Evaluate(Reader, ctx)
  self.result = result
  if TM.Alert and TM.Alert.Draw then TM.Alert:Draw(result) end
  if TM.Meter and TM.Meter.Draw then TM.Meter:Draw(Reader, result) end
  -- Diagnostics run after the draw and protected: an error there cannot stop or delay a warning.
  if self.inCombat and TM.Diag then pcall(TM.Diag.Tick, TM.Diag, GetTime()) end
end

local function onUpdate(_, delta)
  elapsed = elapsed + delta
  if elapsed >= MAX_GAP or (TM.dirty and elapsed >= MIN_GAP) then TM:Pass() end
end

-- The driver runs only in combat or in test mode.
function TM:UpdateDriver()
  if self.inCombat or self.testMode then
    if not frame:IsShown() then
      elapsed = MAX_GAP
      frame:Show()
    end
  else
    frame:Hide()
  end
end

local function running() return frame:IsShown() end

local function groupCheck()
  local inGroup = Reader.Ask(IsInGroup) == true
  if TM.wasInGroup and not inGroup then TM:Reset("group") end
  TM.wasInGroup = inGroup
end

function TM:OnSettingChanged(key, value)
  if key == "enabled" and value == false then self:Reset("option") end
  -- The extra columns change the window layout.
  if (key == "perSecond" or key == "difference") and TM.Meter and TM.Meter:IsShown() then TM.Meter:Layout() end
  self.dirty = true
  if running() then self:Pass() end
end

-- Event arguments (unit tokens) may be secret: only ADDON_LOADED's name is looked at.
local handlers = {}

function handlers.ADDON_LOADED(name)
  if secret(name) or name ~= TM.ADDON then return end
  Settings:Load()
  if TM.Diag then TM.Diag:Load() end
  frame:UnregisterEvent("ADDON_LOADED")
end

function handlers.PLAYER_ENTERING_WORLD()
  TM.inCombat = InCombatLockdown and InCombatLockdown() == true or false
  Reader:ForgetStance()
  Reader:Invalidate()
  groupCheck()
  TM:Reset("world")
  TM.dirty = true
  TM:UpdateDriver()
end

function handlers.PLAYER_REGEN_DISABLED()
  if TM.testMode then TM:SetTestMode(false) end
  TM.inCombat = true
  TM.dirty = true
  TM:UpdateDriver()
end

function handlers.PLAYER_REGEN_ENABLED()
  TM.inCombat = false
  Reader:ForgetStance()
  TM:Reset("combat")
  TM:UpdateDriver()
end

function handlers.PLAYER_TARGET_CHANGED()
  TM:Reset("target")
  TM.dirty = true
  if running() then TM:Pass() end
end

function handlers.GROUP_ROSTER_UPDATE()
  Reader:Invalidate()
  groupCheck()
  TM.dirty = true
end

function handlers.PLAYER_DEAD()
  TM:Reset("death")
  TM.dirty = true
end

local function rosterChanged()
  Reader:Invalidate()
  TM.dirty = true
end
handlers.UNIT_PET = rosterChanged
handlers.PLAYER_ROLES_ASSIGNED = rosterChanged

local function markDirty() TM.dirty = true end
handlers.UNIT_THREAT_LIST_UPDATE = markDirty
handlers.UNIT_THREAT_SITUATION_UPDATE = markDirty
handlers.UPDATE_SHAPESHIFT_FORM = markDirty

frame:SetScript("OnEvent", function(_, event, arg1)
  local handler = handlers[event]
  if handler then handler(arg1) end
end)
for event in pairs(handlers) do frame:RegisterEvent(event) end
frame:SetScript("OnUpdate", onUpdate)
frame:Hide()
