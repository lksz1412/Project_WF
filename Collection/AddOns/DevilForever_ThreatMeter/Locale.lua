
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
  OPTIONS_TITLE = "DevilForever Threat Meter",
  OPT_ENABLED = "Full-screen threat warnings",
  OPT_THRESHOLD = "Warning threshold",
  OPT_STRENGTH = "Warning strength",
  OPT_TINT = "Faint full-screen tint",
  OPT_SOUND = "Sound on a new warning",
  OPT_ROLE = "Role",
  OPT_PER_SECOND = "Threat per second column",
  OPT_DIFFERENCE = "Difference to the aggro holder column",
  TEST_START = "Start test",
  TEST_STOP = "Stop test",
  TEST_IN_COMBAT = "The test cannot run in combat.",
  RESET_DEFAULTS = "Reset to defaults",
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
  OPTIONS_TITLE = "DevilForever 위협 미터",
  OPT_ENABLED = "화면 전체 위협 경고",
  OPT_THRESHOLD = "경고 기준",
  OPT_STRENGTH = "경고 강도",
  OPT_TINT = "옅은 화면 전체 색",
  OPT_SOUND = "새 경고 때 소리",
  OPT_ROLE = "역할",
  OPT_PER_SECOND = "초당 위협량 칸",
  OPT_DIFFERENCE = "어그로 보유자와의 차이 칸",
  TEST_START = "시험 시작",
  TEST_STOP = "시험 끝",
  TEST_IN_COMBAT = "전투 중에는 시험할 수 없습니다.",
  RESET_DEFAULTS = "기본값으로",
}

-- Korean client: Korean text, any key Korean lacks falls back to English; other clients: English.
local locale = type(GetLocale) == "function" and GetLocale() or "enUS"
if locale == "koKR" then
  TM.L = setmetatable(koKR, {__index = enUS})
else
  TM.L = enUS
end
TM.locales = {enUS = enUS, koKR = koKR}
