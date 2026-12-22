
-- First file of the addon: creates the one global table every other file extends.
DevilForever_ThreatMeter = DevilForever_ThreatMeter or {}
local TM = DevilForever_ThreatMeter
TM.ADDON = "DevilForever_ThreatMeter"

local enUS = {
  ADDON_TITLE = "DevilForever Threat Meter",
  PLUGIN_NAME = "Threat (DevilForever)",
  ROLE_AUTO = "Automatic",
  ROLE_TANK = "Tank",
  ROLE_DAMAGE = "Damage / healer",
}

local koKR = {
  ADDON_TITLE = "DevilForever 위협 미터",
  PLUGIN_NAME = "위협 (DevilForever)",
  ROLE_AUTO = "자동",
  ROLE_TANK = "탱커",
  ROLE_DAMAGE = "딜러·힐러",
}

-- Korean client: Korean text, any key Korean lacks falls back to English; other clients: English.
local locale = type(GetLocale) == "function" and GetLocale() or "enUS"
if locale == "koKR" then
  TM.L = setmetatable(koKR, {__index = enUS})
else
  TM.L = enUS
end
TM.locales = {enUS = enUS, koKR = koKR}
