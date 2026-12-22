
local TM = DevilForever_ThreatMeter
local Reader = TM.Reader
local Diag = {}
TM.Diag = Diag

local pcall, type = pcall, type
local secret = TM.IsSecret
local ask = Reader.Ask
local NumberKind, BooleanKind = Reader.NumberKind, Reader.BooleanKind

-- Seconds between two samples in combat.
local INTERVAL = 2
local ERROR_LENGTH = 120
-- Saved count names per value kind.
local KIND_NAME = {r = "readable", s = "secret", a = "absent", e = "error"}
-- The fixed set of fields; with the fixed context parts below this bounds the saved table.
local FIELDS = {"playerTanking", "playerStatus", "playerScaled", "playerRaw",
                "otherTanking", "otherStatus", "otherScaled", "otherRaw", "situation"}
local INSTANCE_TYPES = {none = true, party = true, raid = true, pvp = true, arena = true, scenario = true}

local last = -math.huge
local current
-- Display checks run once per session, each on its own hidden widget made at load.
local checked = {setValue = false, alpha = false}
local hiddenBar, hiddenFrame

local function readableString(v)
  if secret(v) or type(v) ~= "string" then return nil end
  return v
end

local function addonVersion()
  local get = (type(C_AddOns) == "table" and C_AddOns.GetAddOnMetadata) or GetAddOnMetadata
  local ok, version = pcall(get, TM.ADDON, "Version")
  return ok and readableString(version) or "unknown"
end

-- "version/build" of the client, read once per load.
local function clientBuild()
  local ok, version, build = pcall(GetBuildInfo)
  if not ok then return "unknown" end
  return (readableString(version) or "?") .. "/" .. (readableString(build) or "?")
end

local function newCounts()
  return {readable = 0, secret = 0, absent = 0, error = 0}
end

-- Keeps only count tables with numeric counts; anything else is replaced.
local function repairContexts(contexts)
  for key, ctx in pairs(contexts) do
    if type(key) ~= "string" or type(ctx) ~= "table" then
      contexts[key] = nil
    else
      for field, counts in pairs(ctx) do
        if field == "samples" then
          if type(counts) ~= "number" or counts < 0 then ctx.samples = 0 end
        elseif type(counts) ~= "table" then
          ctx[field] = nil
        else
          for name in pairs(KIND_NAME) do
            local kind = KIND_NAME[name]
            if type(counts[kind]) ~= "number" or counts[kind] < 0 then counts[kind] = 0 end
          end
        end
      end
    end
  end
end

-- diag = {current = set, previous = the one set before}. A set belongs to one addon version and
-- one client build; another version or build starts a new set and keeps the old one as previous.
function Diag:Load()
  local db = TM.Settings.db
  if type(db) ~= "table" then return end
  if type(db.diag) ~= "table" then db.diag = {} end
  local diag = db.diag
  local addon, build = addonVersion(), clientBuild()
  local set = diag.current
  if type(set) ~= "table" or set.addon ~= addon or set.build ~= build then
    if type(set) == "table" then diag.previous = set end
    set = {addon = addon, build = build, contexts = {}, display = {}}
    diag.current = set
  end
  if type(set.contexts) ~= "table" then set.contexts = {} end
  if type(set.display) ~= "table" then set.display = {} end
  repairContexts(set.contexts)
  if type(diag.previous) ~= "table" then diag.previous = nil end
  current = set
  self.current = set
  if not hiddenBar then
    hiddenBar = CreateFrame("StatusBar", nil, UIParent)
    hiddenBar:Hide()
    hiddenBar:SetMinMaxValues(0, 100)
    hiddenFrame = CreateFrame("Frame", nil, UIParent)
    hiddenFrame:Hide()
    Diag.hiddenBar, Diag.hiddenFrame = hiddenBar, hiddenFrame
  end
end

-- solo|party|raid / instance type / boss|elite|normal|unknown
local function contextKey()
  local group = "solo"
  if ask(IsInRaid) == true then group = "raid" elseif ask(IsInGroup) == true then group = "party" end
  local instance = "unknown"
  local ok, _, instanceType = pcall(GetInstanceInfo)
  if ok then
    local value = readableString(instanceType)
    if value then instance = INSTANCE_TYPES[value] and value or "other" end
  end
  local mob = "unknown"
  local okClass, classification = pcall(UnitClassification, "target")
  local okLevel, level = pcall(UnitLevel, "target")
  local class = nil
  if okClass and not secret(classification) and type(classification) == "string" then class = classification end
  local bossLevel = okLevel and not secret(level) and type(level) == "number" and level == -1
  if class == "worldboss" or bossLevel then mob = "boss"
  elseif class == "elite" or class == "rareelite" then mob = "elite"
  elseif class then mob = "normal" end
  return group .. "|" .. instance .. "|" .. mob
end

local function count(ctx, field, kind)
  local counts = ctx[field]
  if not counts then
    counts = newCounts()
    ctx[field] = counts
  end
  local name = KIND_NAME[kind]
  counts[name] = counts[name] + 1
end

-- Error text of a display call: "secret" when the text itself is secret, else at most
-- ERROR_LENGTH characters.
local function errorText(err)
  if secret(err) then return "secret" end
  if type(err) ~= "string" then return "error" end
  return err:sub(1, ERROR_LENGTH)
end

local function checkSetValue(value)
  if checked.setValue then return end
  checked.setValue = true
  local ok, err = pcall(hiddenBar.SetValue, hiddenBar, value)
  current.display.setValue = ok and "ok" or errorText(err)
  hiddenBar:SetValue(0)
end

local function checkAlpha(flag)
  if checked.alpha then return end
  checked.alpha = true
  local ok, err = pcall(hiddenFrame.SetAlphaFromBoolean, hiddenFrame, flag, 1, 0)
  current.display.alpha = ok and "ok" or errorText(err)
  hiddenFrame:SetAlpha(1)
end

-- Counts the kinds of one unit's threat values on the target; returns isTanking's kind and value
-- and scaled's kind and value. Callers decide by the kinds only.
local function countUnit(ctx, prefix, unit)
  local ok, tanking, status, scaled, _, raw = pcall(UnitDetailedThreatSituation, unit, "target")
  if not ok then
    count(ctx, prefix .. "Tanking", "e")
    count(ctx, prefix .. "Status", "e")
    count(ctx, prefix .. "Scaled", "e")
    count(ctx, prefix .. "Raw", "e")
    return "e", nil, "e", nil
  end
  local tankingKind, scaledKind = BooleanKind(tanking), NumberKind(scaled)
  count(ctx, prefix .. "Tanking", tankingKind)
  count(ctx, prefix .. "Status", NumberKind(status))
  count(ctx, prefix .. "Scaled", scaledKind)
  count(ctx, prefix .. "Raw", NumberKind(raw))
  return tankingKind, tanking, scaledKind, scaled
end

-- Display checks for whichever value of this unit came back secret.
local function checkUnit(tankingKind, tanking, scaledKind, scaled)
  if scaledKind == "s" then checkSetValue(scaled) end
  if tankingKind == "s" then checkAlpha(tanking) end
end

local function firstOther()
  local rows = Reader.rows
  for i = 1, Reader.count do
    local row = rows[i]
    if not row.isPlayer and not row.isPet and ask(UnitExists, row.unit) ~= false then return row.unit end
  end
  return nil
end

-- One sample: the player, the first other group member and UnitThreatSituation, read here with
-- three calls so the raid is not read a second time and a hidden meter makes no difference.
function Diag:Sample()
  if not current then return end
  local key = contextKey()
  local contexts = current.contexts
  local ctx = contexts[key]
  if not ctx then
    ctx = {samples = 0}
    contexts[key] = ctx
  end
  ctx.samples = ctx.samples + 1
  checkUnit(countUnit(ctx, "player", "player"))
  local other = firstOther()
  if other then checkUnit(countUnit(ctx, "other", other)) end
  local okSituation, state = pcall(UnitThreatSituation, "player")
  count(ctx, "situation", okSituation and NumberKind(state) or "e")
end

-- Called by every pass in combat; samples every INTERVAL seconds. The time is taken first, so a
-- failing sample is not retried on every pass.
function Diag:Tick(now)
  if now - last < INTERVAL then return end
  last = now
  self:Sample()
end

Diag.FIELDS = FIELDS
