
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
-- reason: target, targetdeath, combat, group, role, option, death, world.
function TM:Reset(reason)
  Judge:Reset(reason)
  Reader:ClearValues()
  for i = 1, #RESET_ORDER do
    local module = TM[RESET_ORDER[i]]
    if module and module.Reset then module:Reset(reason) end
  end
  self.result = Judge.out
end

local function meterShown()
  local meter = TM.Meter
  return meter ~= nil and meter.IsShown ~= nil and meter:IsShown() == true
end

-- One read, judgement and draw.
function TM:Pass()
  self.dirty, elapsed = false, 0
  if not Settings.values then return end
  local role = Reader:PlayerRole(Settings:Get("role"))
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
  self.dirty = true
  if running() then self:Pass() end
end

-- Event arguments (unit tokens) may be secret: only ADDON_LOADED's name is looked at.
local handlers = {}

function handlers.ADDON_LOADED(name)
  if secret(name) or name ~= TM.ADDON then return end
  Settings:Load()
  frame:UnregisterEvent("ADDON_LOADED")
end

function handlers.PLAYER_ENTERING_WORLD()
  TM.inCombat = InCombatLockdown and InCombatLockdown() == true or false
  Reader:Invalidate()
  groupCheck()
  TM:Reset("world")
  TM.dirty = true
  TM:UpdateDriver()
end

function handlers.PLAYER_REGEN_DISABLED()
  TM.inCombat = true
  TM.dirty = true
  TM:UpdateDriver()
end

function handlers.PLAYER_REGEN_ENABLED()
  TM.inCombat = false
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
