
local TM = DevilForever_ThreatMeter
local Settings = {}
TM.Settings = Settings

Settings.SCHEMA = 1

-- kind: "boolean", "number" (clamped to min..max) or "choice" (one of choices).
Settings.spec = {
  enabled = {kind = "boolean", default = true},
  threshold = {kind = "number", default = 80, min = 60, max = 95},
  strength = {kind = "number", default = 1, min = .25, max = 2},
  tint = {kind = "boolean", default = true},
  sound = {kind = "boolean", default = false},
  role = {kind = "choice", default = "auto", choices = {auto = true, tank = true, damage = true}},
  perSecond = {kind = "boolean", default = false},
  difference = {kind = "boolean", default = false},
}

-- A valid value for key, or nil when value does not fit the spec.
local function valid(spec, value)
  if spec.kind == "boolean" then
    if type(value) == "boolean" then return value end
  elseif spec.kind == "number" then
    if type(value) == "number" and value == value and value > -math.huge and value < math.huge then
      if value < spec.min then return spec.min end
      if value > spec.max then return spec.max end
      return value
    end
  elseif spec.kind == "choice" then
    if type(value) == "string" and spec.choices[value] then return value end
  end
  return nil
end

-- Repairs DevilForever_ThreatMeterDB in place: wrong types become defaults, unknown keys stay.
function Settings:Load()
  local db = DevilForever_ThreatMeterDB
  if type(db) ~= "table" then
    db = {}
    DevilForever_ThreatMeterDB = db
  end
  db.schema = Settings.SCHEMA
  if type(db.settings) ~= "table" then db.settings = {} end
  if type(db.diag) ~= "table" then db.diag = {} end
  local values = db.settings
  for key, spec in pairs(Settings.spec) do
    local value = valid(spec, values[key])
    if value == nil then value = spec.default end
    values[key] = value
  end
  self.db, self.values = db, values
  return db
end

function Settings:Get(key)
  local values = self.values
  if values then return values[key] end
  local spec = Settings.spec[key]
  return spec and spec.default
end

-- Stores a valid value and tells the addon; returns the stored value, or nil when rejected.
function Settings:Set(key, value)
  local spec = Settings.spec[key]
  if not spec or not self.values then return nil end
  local stored = valid(spec, value)
  if stored == nil then return nil end
  local before = self.values[key]
  self.values[key] = stored
  if before ~= stored and TM.OnSettingChanged then TM:OnSettingChanged(key, stored, before) end
  return stored
end
