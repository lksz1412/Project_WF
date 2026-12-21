
local PitBull4 = _G.PitBull4
local L = PitBull4.L
local IsValueAccessible = PitBull4.Compat.IsValueAccessible

local EXAMPLE_VALUE = 0.6
local PowerBarColor = _G.PowerBarColor
local securecallfunction = _G.securecallfunction

local PitBull4_PowerBar = PitBull4:NewModule("PowerBar")

PitBull4_PowerBar:SetModuleType("bar")
PitBull4_PowerBar:SetName(L["Power bar"])
PitBull4_PowerBar:SetDescription(L["Show a bar for your primary resource."])
PitBull4_PowerBar.allow_animations = true
PitBull4_PowerBar:SetDefaults({
	position = 2,
	hide_no_mana = false,
	hide_no_power = false,
	use_atlas = false,
})

-- Frames to redraw at the next OnUpdate: by unit token (matched against each
-- frame's best unit) and the frames showing that unit at event time.
local units_to_update = {}
local frames_to_update = {}
local function queue_unit(unit)
	units_to_update[unit] = true
	for frame in PitBull4:IterateFramesForUnitID(unit) do
		frames_to_update[frame] = true
	end
end
local type_to_token = {
	"MANA", "RAGE", "FOCUS", "ENERGY", "CHI",
	"RUNES", "RUNIC_POWER", "SOUL_SHARDS", "LUNAR_POWER",
	"HOLY_POWER", "MAELSTROM", "INSANITY", "FURY", "PAIN"
}
local power_bar_atlas = {}
for power_token, info in next, PowerBarColor do
	if info.atlas then
		power_bar_atlas[power_token] = info.atlas
	end
end

local timerFrame = CreateFrame("Frame")
timerFrame:Hide()

local function to_safe_number(value)
	if not IsValueAccessible(value) then
		return nil
	end
	if type(value) == "number" then
		return value
	elseif type(value) == "string" then
		return tonumber(value)
	end
end

function PitBull4_PowerBar:OnEnable()
	-- UNIT_POWER_FREQUENT fires on every change UNIT_POWER_UPDATE reports.
	self:RegisterEvent("UNIT_POWER_FREQUENT")
	self:RegisterEvent("UNIT_MAXPOWER", "UNIT_POWER_FREQUENT")
	self:RegisterEvent("UNIT_DISPLAYPOWER")
	self:RegisterEvent("PLAYER_ENTERING_WORLD")
	self:RegisterEvent("UNIT_POWER_BAR_SHOW", "UNIT_DISPLAYPOWER")
	self:RegisterEvent("UNIT_POWER_BAR_HIDE", "UNIT_DISPLAYPOWER")
	pcall(self.RegisterEvent, self, "UPDATE_SHAPESHIFT_FORM", function()
		queue_unit("player")
	end)

	timerFrame:Show()
end

function PitBull4_PowerBar:OnDisable()
	timerFrame:Hide()
end

-- One redraw per frame per rendered frame, however many power events came.
timerFrame:SetScript("OnUpdate", function()
	if next(units_to_update) or next(frames_to_update) then
		for frame in PitBull4:IterateFrames() do
			local unit = frame.best_unit or frame.unit
			if frames_to_update[frame] or (unit and units_to_update[unit]) then
				PitBull4_PowerBar:Update(frame)
			end
		end
		wipe(units_to_update)
		wipe(frames_to_update)
	end
end)

local function power_value_of(unit, hide_no_mana, hide_no_power)
	local max = to_safe_number(UnitPowerMax(unit))
	local power_type = to_safe_number(UnitPowerType(unit))

	if hide_no_mana and power_type ~= 0 then
		return nil
	elseif hide_no_power and (not max or max <= 0) then
		return nil
	end

	if not max then
		return nil
	end
	if max == 0 then
		return 0
	end

	local current = to_safe_number(UnitPower(unit))
	if not current then
		return nil
	end
	local value = current / max
	if value < 0 then
		return 0
	elseif value > 1 then
		return 1
	end
	return value
end

local function get_power_value(unit, hide_no_mana, hide_no_power)
	local ok, result = pcall(power_value_of, unit, hide_no_mana, hide_no_power)
	if ok then
		return result
	end
	return nil
end

function PitBull4_PowerBar:GetValue(frame)
	if PitBull4:IsInConfigMode() then
		return EXAMPLE_VALUE
	end

	if PitBull4.HasRestrictedUnitData and PitBull4:HasRestrictedUnitData() then
		if frame.force_show then
			return EXAMPLE_VALUE
		end
		return nil
	end

	local unit = frame.best_unit or frame.unit
	local layout_db = self:GetLayoutDB(frame)
	return get_power_value(unit, layout_db.hide_no_mana, layout_db.hide_no_power)
end

function PitBull4_PowerBar:GetRawValue(frame)
	local unit = frame.best_unit or frame.unit
	if not unit then
		return nil, nil
	end
	local power_type = to_safe_number(UnitPowerType(unit))
	local layout_db = self:GetLayoutDB(frame)
	if power_type ~= nil and layout_db.hide_no_mana and power_type ~= 0 then
		return nil, nil
	end
	local maximum = UnitPowerMax(unit, power_type)
	local public_maximum = to_safe_number(maximum)
	if layout_db.hide_no_power and public_maximum ~= nil and public_maximum <= 0 then
		return nil, nil
	end
	return UnitPower(unit, power_type), maximum
end

function PitBull4_PowerBar:GetNativeValue(frame, deficit)
	local unit = frame.best_unit or frame.unit
	local curve = deficit and PitBull4.Compat.GetReverseCurve() or nil
	if unit and UnitPowerPercent and (not deficit or curve) then
		return UnitPowerPercent(unit, nil, false, curve)
	end
end

function PitBull4_PowerBar:GetExampleValue(frame)
	return EXAMPLE_VALUE
end

local function get_unit_power_type(unit)
	return UnitPowerType(unit)
end

-- Forever: 전투 중(제한 상태)에도 실제 자원 색을 쓰도록 처리
local last_token_by_unit = {}
local DRUID_FORM_TOKEN = { [1] = "ENERGY", [5] = "RAGE", [8] = "RAGE" } -- 표범 / 곰 / 광포한 곰

local function druid_form_token(unit)
	if not unit or not UnitIsUnit then return nil end
	local is_player = UnitIsUnit(unit, "player")
	if not IsValueAccessible(is_player) or not is_player then return nil end
	local _, class = UnitClass("player")
	if not IsValueAccessible(class) or class ~= "DRUID" then return nil end
	local form = GetShapeshiftFormID and GetShapeshiftFormID()
	if form ~= nil and not IsValueAccessible(form) then return nil end
	return DRUID_FORM_TOKEN[form or 0] or "MANA"
end

local function resolve_power(unit)
	local ok, power_type, power_token, r, g, b
	if securecallfunction then
		ok, power_type, power_token, r, g, b = pcall(securecallfunction, get_unit_power_type, unit)
	else
		ok, power_type, power_token, r, g, b = pcall(get_unit_power_type, unit)
	end
	if not ok then
		power_type, power_token, r, g, b = nil, nil, nil, nil, nil
	end
	power_type = to_safe_number(power_type)
	if not IsValueAccessible(power_token) or type(power_token) ~= "string" then power_token = nil end
	if not (IsValueAccessible(r) and IsValueAccessible(g) and IsValueAccessible(b)) then r, g, b = nil, nil, nil end

	if not power_token and power_type then
		power_token = type_to_token[power_type + 1] or type_to_token[power_type]
	end
	local form_token = druid_form_token(unit)
	if form_token then
		power_token = form_token
		r, g, b = nil, nil, nil
	end
	if power_token then
		last_token_by_unit[unit] = power_token
	else
		power_token = last_token_by_unit[unit]
	end
	return power_type, power_token, r, g, b
end

function PitBull4_PowerBar:GetColor(frame, value)
	if PitBull4:IsInConfigMode() then
		return self:GetExampleColor(frame)
	end

	local unit = frame.best_unit or frame.unit
	local power_type, power_token, r, g, b = resolve_power(unit)
	local color = power_token and PitBull4.PowerColors[power_token]

	if not color then
		if not r then
			color = (power_type and PitBull4.PowerColors[type_to_token[power_type + 1]]) or PitBull4.PowerColors.MANA
			r, g, b = color[1], color[2], color[3]
		end
	else
		r, g, b = color[1], color[2], color[3]
	end

	return r, g, b, nil, nil, self:GetLayoutDB(frame).use_atlas and power_bar_atlas[power_token]
end
function PitBull4_PowerBar:GetExampleColor(frame)
	return unpack(PitBull4.PowerColors.MANA)
end

function PitBull4_PowerBar:GetBackgroundColor(frame)
	if self:GetLayoutDB(frame).custom_background then
		return nil
	end
	if PitBull4:IsInConfigMode() or (frame.force_show and not PitBull4.Utils.FrameHasUnit(frame)) then
		return nil, nil, nil, 0
	end
	local _, power_token = resolve_power(frame.best_unit or frame.unit)
	if power_token == "MANA" then
		return nil, nil, nil, 0
	end
end
PitBull4_PowerBar.GetExampleBackgroundColor = PitBull4_PowerBar.GetBackgroundColor

function PitBull4_PowerBar:UNIT_POWER_FREQUENT(event, unit, power_type)
	if not unit then return end
	queue_unit(unit)
end

function PitBull4_PowerBar:PLAYER_ENTERING_WORLD()
	self:UpdateAll()
end

function PitBull4_PowerBar:UNIT_DISPLAYPOWER(event, unit)
	if type(unit) ~= "string" then
		return
	end
	queue_unit(unit)
end

PitBull4_PowerBar:SetLayoutOptionsFunction(function(self)
	local function get(info)
		return PitBull4.Options.GetLayoutDB(self)[info[#info]]
	end
	local function set(info, value)
		PitBull4.Options.GetLayoutDB(self)[info[#info]] = value
		PitBull4.Options.UpdateFrames()
	end

	return 'hide_no_mana', {
		name = L["Hide non-mana"],
		desc = L["Hides the power bar if the unit's current power is not mana."],
		type = "toggle",
		get = get,
		set = set,
	}, 'hide_no_power', {
		name = L["Hide non-power"],
		desc = L["Hides the power bar if the unit has no power."],
		type = "toggle",
		get = get,
		set = set,
	}, 'use_atlas', {
		name = L["Use power texture"],
		desc = L["Use the provided power-specific texture if available instead of the set texture."],
		type = "toggle",
		get = get,
		set = set,
	}
end)
