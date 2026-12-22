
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
  TEST_CAPTION = "Threat warning test - ends when combat starts",
  TEST_TANK = "Tank",
  TEST_YOU = "You",
  TEST_DAMAGE = "Damage dealer",
  TEST_HEALER = "Healer",
  TEST_PET = "Pet",
  TO_AGGRO = "to aggro: %.3g%s",
  TO_AGGRO_TIME = "to aggro: %.3g%s, about %d s",
  PLUGIN_DESCRIPTION = "Threat of the group on your target, with full-screen warnings.",
  INSTALL_ERROR = "the Details! window could not be installed",
}

local koKR = {
  ADDON_TITLE = "DevilForever 위협 미터",
  PLUGIN_NAME = "위협 (DevilForever)",
  ROLE_AUTO = "자동",
  ROLE_TANK = "탱커",
  ROLE_DAMAGE = "딜러·힐러",
  TEST_CAPTION = "위협 경고 시험 중 - 전투가 시작되면 끝남",
  TEST_TANK = "탱커",
  TEST_YOU = "나",
  TEST_DAMAGE = "딜러",
  TEST_HEALER = "힐러",
  TEST_PET = "소환수",
  TO_AGGRO = "어그로까지 %.3g%s",
  TO_AGGRO_TIME = "어그로까지 %.3g%s · 약 %d초",
  PLUGIN_DESCRIPTION = "내 대상에 대한 파티의 위협 수치와 전체 화면 경고.",
  INSTALL_ERROR = "Details! 창을 설치하지 못했습니다",
}

-- Korean client: Korean text, any key Korean lacks falls back to English; other clients: English.
local locale = type(GetLocale) == "function" and GetLocale() or "enUS"
if locale == "koKR" then
  TM.L = setmetatable(koKR, {__index = enUS})
else
  TM.L = enUS
end
TM.locales = {enUS = enUS, koKR = koKR}
