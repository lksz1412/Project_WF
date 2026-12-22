
local TM = DevilForever_ThreatMeter
local L = TM.L
local Settings = TM.Settings
local Options = {}
TM.Options = Options

local floor = math.floor
-- Named so UISpecialFrames can close it with Escape.
local PANEL_NAME = "DevilForever_ThreatMeterOptions"
local WIDTH, HEIGHT = 380, 520
local LEFT, LINE = 18, 32
local SLIDER_WIDTH = 220

local panel
local controls = {}
Options.controls = controls
local refreshing = false

local function set(key, value)
  if refreshing then return end
  Settings:Set(key, value)
  Options:Refresh()
end

local function label(parent, text, x, y, font)
  local fs = parent:CreateFontString(nil, "OVERLAY", font or "GameFontHighlight")
  fs:SetPoint("TOPLEFT", parent, "TOPLEFT", x, y)
  fs:SetText(text)
  return fs
end

local function checkbox(key, text, y)
  local box = CreateFrame("CheckButton", nil, panel, "UICheckButtonTemplate")
  box:SetSize(24, 24)
  box:SetPoint("TOPLEFT", panel, "TOPLEFT", LEFT, y)
  box.label = label(panel, text, LEFT + 30, y - 5)
  box:SetScript("OnClick", function(self) set(key, self:GetChecked() == true) end)
  box.refresh = function() box:SetChecked(Settings:Get(key) == true) end
  controls[key] = box
  return box
end

-- Slider over min..max in steps; shown text = format(value * scale).
local function slider(key, text, y, min, max, step, format, scale)
  local title = label(panel, text, LEFT, y)
  local bar = CreateFrame("Slider", nil, panel)
  bar:SetOrientation("HORIZONTAL")
  bar:SetSize(SLIDER_WIDTH, 16)
  bar:SetPoint("TOPLEFT", panel, "TOPLEFT", LEFT, y - 18)
  bar:SetMinMaxValues(min, max)
  bar:SetValueStep(step)
  if bar.SetObeyStepOnDrag then bar:SetObeyStepOnDrag(true) end
  bar:SetThumbTexture("Interface\\Buttons\\UI-SliderBar-Button-Horizontal")
  local track = bar:CreateTexture(nil, "BACKGROUND")
  track:SetAllPoints(bar)
  track:SetColorTexture(1, 1, 1, .15)
  local shown = label(panel, "", LEFT + SLIDER_WIDTH + 12, y - 18)
  bar.title, bar.valueText = title, shown
  bar:SetScript("OnValueChanged", function(_, value)
    set(key, floor(value / step + .5) * step)
  end)
  bar.refresh = function()
    local value = Settings:Get(key)
    bar:SetValue(value)
    shown:SetFormattedText(format, value * scale)
  end
  controls[key] = bar
  return bar
end

local ROLES = {"auto", "tank", "damage"}
local ROLE_TEXT = {auto = "ROLE_AUTO", tank = "ROLE_TANK", damage = "ROLE_DAMAGE"}

local function roleChoice(y)
  label(panel, L.OPT_ROLE, LEFT, y)
  local boxes = {}
  for i, role in ipairs(ROLES) do
    local box = CreateFrame("CheckButton", nil, panel, "UICheckButtonTemplate")
    box:SetSize(24, 24)
    box:SetPoint("TOPLEFT", panel, "TOPLEFT", LEFT + (i - 1) * 112, y - 18)
    box.label = label(panel, L[ROLE_TEXT[role]], LEFT + (i - 1) * 112 + 28, y - 23)
    box:SetScript("OnClick", function() set("role", role) end)
    boxes[role] = box
  end
  boxes.refresh = function()
    local current = Settings:Get("role")
    for _, role in ipairs(ROLES) do boxes[role]:SetChecked(current == role) end
  end
  controls.role = boxes
end

local function button(text, x, y, width, onClick)
  local b = CreateFrame("Button", nil, panel, "UIPanelButtonTemplate")
  b:SetSize(width, 24)
  b:SetPoint("TOPLEFT", panel, "TOPLEFT", x, y)
  b:SetText(text)
  b:SetScript("OnClick", onClick)
  return b
end

local function build()
  panel = CreateFrame("Frame", PANEL_NAME, UIParent)
  panel:SetSize(WIDTH, HEIGHT)
  panel:SetPoint("CENTER", UIParent, "CENTER", 0, 0)
  panel:SetFrameStrata("DIALOG")
  panel:SetClampedToScreen(true)
  panel:SetMovable(true)
  panel:EnableMouse(true)
  panel:RegisterForDrag("LeftButton")
  panel:SetScript("OnDragStart", function(self) self:StartMoving() end)
  panel:SetScript("OnDragStop", function(self) self:StopMovingOrSizing() end)
  panel:Hide()
  local back = panel:CreateTexture(nil, "BACKGROUND")
  back:SetAllPoints(panel)
  back:SetColorTexture(.05, .05, .07, .92)
  if type(UISpecialFrames) == "table" then UISpecialFrames[#UISpecialFrames + 1] = PANEL_NAME end
  Options.panel = panel

  label(panel, L.OPTIONS_TITLE, LEFT, -14, "GameFontNormalLarge")
  local close = CreateFrame("Button", nil, panel, "UIPanelCloseButton")
  close:SetPoint("TOPRIGHT", panel, "TOPRIGHT", -4, -4)
  close:SetScript("OnClick", function() panel:Hide() end)
  Options.close = close

  local y = -46
  checkbox("enabled", L.OPT_ENABLED, y); y = y - LINE
  slider("threshold", L.OPT_THRESHOLD, y, 60, 95, 1, "%.0f%%", 1); y = y - LINE - 20
  slider("strength", L.OPT_STRENGTH, y, .25, 2, .05, "%.0f%%", 100); y = y - LINE - 20
  checkbox("tint", L.OPT_TINT, y); y = y - LINE
  checkbox("sound", L.OPT_SOUND, y); y = y - LINE
  roleChoice(y); y = y - LINE - 20
  checkbox("perSecond", L.OPT_PER_SECOND, y); y = y - LINE
  checkbox("difference", L.OPT_DIFFERENCE, y); y = y - LINE - 6

  Options.test = button(L.TEST_START, LEFT, y, 160, function()
    if TM.testMode then
      TM:SetTestMode(false)
    else
      TM:SetTestMode(true)
    end
    Options:Refresh()
  end)
  Options.reset = button(L.RESET_DEFAULTS, LEFT + 180, y, 160, function()
    for key, spec in pairs(Settings.spec) do Settings:Set(key, spec.default) end
    Options:Refresh()
  end)
  Options.status = label(panel, "", LEFT, y - 32, "GameFontNormalSmall")

  -- Combat start and end change what the test button can do.
  panel:RegisterEvent("PLAYER_REGEN_DISABLED")
  panel:RegisterEvent("PLAYER_REGEN_ENABLED")
  panel:SetScript("OnEvent", function()
    if panel:IsShown() then Options:Refresh() end
  end)
end

-- Puts every control on its stored value; the test button says why it is unavailable in combat.
function Options:Refresh()
  if not panel then return end
  refreshing = true
  for _, control in pairs(controls) do control.refresh() end
  refreshing = false
  local test = self.test
  if TM.inCombat then
    test:SetText(L.TEST_START)
    test:Disable()
    self.status:SetText(L.TEST_IN_COMBAT)
  else
    test:SetText(TM.testMode and L.TEST_STOP or L.TEST_START)
    test:Enable()
    self.status:SetText("")
  end
end

function Options:Open()
  if not panel then build() end
  self:Refresh()
  panel:Show()
end

function Options:Toggle()
  if panel and panel:IsShown() then panel:Hide() else self:Open() end
end

if type(SlashCmdList) == "table" then
  SLASH_DFTHREAT1 = "/dfthreat"
  SlashCmdList.DFTHREAT = function() Options:Toggle() end
end
