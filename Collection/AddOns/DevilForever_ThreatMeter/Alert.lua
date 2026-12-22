
local TM = DevilForever_ThreatMeter
local Alert = {}
TM.Alert = Alert

local pcall, min = pcall, math.min

local DANGER_COLOR = {1, .55, 0}
local RED_COLOR = {1, .08, .05}
-- Alphas at strength 1.
local DANGER_TINT, RED_TINT = .10, .13
local DANGER_BAND, RED_BAND = .45, .6
-- Edge thickness as a share of the screen height: DANGER base band, DANGER full growth, RED band.
local DANGER_BASE_SHARE, DANGER_FULL_SHARE, RED_SHARE = .012, .04, .07
-- RED's pale line on the inner border of its bands: a shape cue that does not depend on colour.
local LINE_COLOR, LINE_ALPHA, LINE_SHARE = {1, .9, .85}, .85, .005
-- The tint and base bands fill over [threshold - TINT_SPAN, threshold].
local TINT_SPAN = .1
local TOP_VALUE = 100
local STRONG_SECONDS = 2
-- Pulse: alpha bounces between 1 and low over duration seconds.
local STRONG_LOW, STRONG_DURATION = .3, .25
local FAINT_LOW, FAINT_DURATION = .7, 1.2
local SOUND_GAP = 3
local RED_SOUND, DANGER_SOUND = 8959, 12889
local TEXTURE = "Interface\\Buttons\\WHITE8X8"
local SIDES = {"top", "bottom", "left", "right"}

local root, danger, red, caption, captionFrame
local built = false
local layoutHeight
local applied = {strength = nil, tint = nil, threshold = nil}
local strongUntil = 0
local lastSound = -math.huge
-- What each layer shows now: "none", "plain" or "secret".
local redShown, dangerShown = "none", "none"

-- Mouse off; keyboard input is off by default (EnableKeyboard is protected, so it is not called).
local function quiet(frame)
  frame:EnableMouse(false)
  return frame
end

-- wrap: the frame whose alpha may be set by the client from a secret flag. inner: its full-size
-- child that carries the pulse and the parts.
local function newLayer()
  local wrap = quiet(CreateFrame("Frame", nil, root))
  wrap:SetAllPoints(root)
  wrap:Hide()
  local inner = quiet(CreateFrame("Frame", nil, wrap))
  inner:SetAllPoints(wrap)
  return {wrap = wrap, inner = inner, bands = {}}
end

local function newBar(parent)
  local bar = quiet(CreateFrame("StatusBar", nil, parent))
  bar:SetStatusBarTexture(TEXTURE)
  bar:SetMinMaxValues(0, 1)
  bar:SetValue(0)
  return bar
end

local function edge(part, side, thickness)
  part:ClearAllPoints()
  if side == "top" then
    part:SetPoint("TOPLEFT", root, "TOPLEFT")
    part:SetPoint("TOPRIGHT", root, "TOPRIGHT")
    part:SetHeight(thickness)
  elseif side == "bottom" then
    part:SetPoint("BOTTOMLEFT", root, "BOTTOMLEFT")
    part:SetPoint("BOTTOMRIGHT", root, "BOTTOMRIGHT")
    part:SetHeight(thickness)
  elseif side == "left" then
    part:SetPoint("TOPLEFT", root, "TOPLEFT")
    part:SetPoint("BOTTOMLEFT", root, "BOTTOMLEFT")
    part:SetWidth(thickness)
  else
    part:SetPoint("TOPRIGHT", root, "TOPRIGHT")
    part:SetPoint("BOTTOMRIGHT", root, "BOTTOMRIGHT")
    part:SetWidth(thickness)
  end
end

local function newPulse(frame, low, duration)
  local group = frame:CreateAnimationGroup()
  group:SetLooping("BOUNCE")
  local fade = group:CreateAnimation("Alpha")
  fade:SetFromAlpha(1)
  fade:SetToAlpha(low)
  fade:SetDuration(duration)
  return group
end

local function build()
  built = true
  root = quiet(CreateFrame("Frame", nil, UIParent))
  root:SetAllPoints(UIParent)
  -- Below action bars, chat, unit frames and Details: the warning colours the game view only.
  root:SetFrameStrata("BACKGROUND")
  Alert.root = root

  danger = newLayer()
  danger.tint = newBar(danger.inner)
  danger.tint:SetAllPoints(danger.inner)
  danger.grow = {}
  for i, side in ipairs(SIDES) do
    danger.bands[i] = newBar(danger.inner)
    local grow = newBar(danger.inner)
    -- Growing bands fill from the screen edge inward.
    if side == "top" or side == "bottom" then grow:SetOrientation("VERTICAL") else grow:SetOrientation("HORIZONTAL") end
    grow:SetReverseFill(side == "top" or side == "right")
    if side == "left" or side == "right" then danger.bands[i]:SetOrientation("VERTICAL") end
    danger.grow[i] = grow
  end
  danger.all = {danger.tint}
  for i = 1, #SIDES do
    danger.all[#danger.all + 1] = danger.bands[i]
    danger.all[#danger.all + 1] = danger.grow[i]
  end
  Alert.danger = danger

  red = newLayer()
  red.tint = red.inner:CreateTexture(nil, "BACKGROUND")
  red.tint:SetAllPoints(red.inner)
  red.lines = {}
  for i = 1, #SIDES do
    red.bands[i] = red.inner:CreateTexture(nil, "ARTWORK")
    red.lines[i] = red.inner:CreateTexture(nil, "OVERLAY")
  end
  red.strong = newPulse(red.inner, STRONG_LOW, STRONG_DURATION)
  red.faint = newPulse(red.inner, FAINT_LOW, FAINT_DURATION)
  Alert.red = red

  -- The test caption alone sits above the interface, in its own small frame.
  captionFrame = quiet(CreateFrame("Frame", nil, UIParent))
  captionFrame:SetFrameStrata("HIGH")
  captionFrame:SetSize(800, 40)
  captionFrame:SetPoint("TOP", UIParent, "TOP", 0, -120)
  captionFrame:Hide()
  caption = captionFrame:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
  caption:SetPoint("CENTER", captionFrame, "CENTER", 0, 0)
  caption:SetText(TM.L.TEST_CAPTION)
  Alert.caption, Alert.captionFrame = caption, captionFrame
end

-- The pale line lies inside the RED bands along their inner border (thickness line, band width
-- band): top and bottom lines span the full inner width including the corners, left and right
-- lines run between them, so the rectangle closes without overlap or overshoot.
local function lines(band, line)
  local o = band - line
  local top, bottom, left, right = red.lines[1], red.lines[2], red.lines[3], red.lines[4]
  for i = 1, 4 do red.lines[i]:ClearAllPoints() end
  top:SetPoint("TOPLEFT", root, "TOPLEFT", o, -o)
  top:SetPoint("TOPRIGHT", root, "TOPRIGHT", -o, -o)
  top:SetHeight(line)
  bottom:SetPoint("BOTTOMLEFT", root, "BOTTOMLEFT", o, o)
  bottom:SetPoint("BOTTOMRIGHT", root, "BOTTOMRIGHT", -o, o)
  bottom:SetHeight(line)
  left:SetPoint("TOPLEFT", root, "TOPLEFT", o, -band)
  left:SetPoint("BOTTOMLEFT", root, "BOTTOMLEFT", o, band)
  left:SetWidth(line)
  right:SetPoint("TOPRIGHT", root, "TOPRIGHT", -o, -band)
  right:SetPoint("BOTTOMRIGHT", root, "BOTTOMRIGHT", -o, band)
  right:SetWidth(line)
end

-- Thickness follows the UI height, so it is the same share of the screen at every UI scale.
local function layout()
  local height = UIParent:GetHeight()
  if height == layoutHeight then return end
  layoutHeight = height
  for i, side in ipairs(SIDES) do
    edge(danger.bands[i], side, height * DANGER_BASE_SHARE)
    edge(danger.grow[i], side, height * DANGER_FULL_SHARE)
    edge(red.bands[i], side, height * RED_SHARE)
  end
  lines(height * RED_SHARE, height * LINE_SHARE)
end

local function settings()
  local get = TM.Settings
  local strength, tint, threshold = get:Get("strength"), get:Get("tint"), get:Get("threshold")
  if strength == applied.strength and tint == applied.tint and threshold == applied.threshold then return end
  applied.strength, applied.tint, applied.threshold = strength, tint, threshold
  local r, g, b = DANGER_COLOR[1], DANGER_COLOR[2], DANGER_COLOR[3]
  danger.tint:SetStatusBarColor(r, g, b, min(1, DANGER_TINT * strength))
  danger.tint:SetMinMaxValues(threshold - TINT_SPAN, threshold)
  if tint then danger.tint:Show() else danger.tint:Hide() end
  local bandAlpha = min(1, DANGER_BAND * strength)
  for i = 1, #SIDES do
    danger.bands[i]:SetStatusBarColor(r, g, b, bandAlpha)
    danger.bands[i]:SetMinMaxValues(threshold - TINT_SPAN, threshold)
    danger.grow[i]:SetStatusBarColor(r, g, b, bandAlpha)
    danger.grow[i]:SetMinMaxValues(threshold, TOP_VALUE)
  end
  r, g, b = RED_COLOR[1], RED_COLOR[2], RED_COLOR[3]
  red.tint:SetColorTexture(r, g, b, min(1, RED_TINT * strength))
  if tint then red.tint:Show() else red.tint:Hide() end
  bandAlpha = min(1, RED_BAND * strength)
  for i = 1, #SIDES do red.bands[i]:SetColorTexture(r, g, b, bandAlpha) end
  local lineAlpha = min(1, LINE_ALPHA * strength)
  for i = 1, #SIDES do red.lines[i]:SetColorTexture(LINE_COLOR[1], LINE_COLOR[2], LINE_COLOR[3], lineAlpha) end
end

local function stopPulse()
  red.strong:Stop()
  red.faint:Stop()
end

local function playPulse(group)
  local other = group == red.strong and red.faint or red.strong
  if other:IsPlaying() then other:Stop() end
  if not group:IsPlaying() then group:Play() end
end

local function hideRed()
  stopPulse()
  red.wrap:SetAlpha(0)
  red.wrap:Hide()
  strongUntil = 0
  redShown = "none"
end

local function hideDanger()
  local parts = danger.all
  for i = 1, #parts do parts[i]:SetValue(0) end
  danger.wrap:SetAlpha(0)
  danger.wrap:Hide()
  dangerShown = "none"
end

local function sound(result)
  if not (result.redStarted or result.dangerStarted) or TM.Settings:Get("sound") ~= true then return end
  local now = GetTime()
  if now - lastSound < SOUND_GAP then return end
  lastSound = now
  pcall(PlaySound, result.redStarted and RED_SOUND or DANGER_SOUND, "Master")
end

-- result: TM.Judge.out or the test mode result (same fields). redFlag and dangerSecret go only
-- to SetAlphaFromBoolean and StatusBar:SetValue.
function Alert:Draw(result)
  if not built then build() end
  layout()
  settings()
  local redMode, dangerMode = result.red, result.danger
  if redMode == "plain" then
    if redShown ~= "plain" then red.wrap:SetAlpha(1) end
    red.wrap:Show()
    if result.redStarted then strongUntil = GetTime() + STRONG_SECONDS end
    playPulse(GetTime() < strongUntil and red.strong or red.faint)
    redShown = "plain"
  elseif redMode == "secret" then
    local invert = result.redInvert == true
    red.wrap:Show()
    red.wrap:SetAlphaFromBoolean(result.redFlag, invert and 0 or 1, invert and 1 or 0)
    strongUntil = 0
    playPulse(red.faint)
    redShown = "secret"
  elseif redShown ~= "none" then
    hideRed()
  end
  if dangerMode == "none" then
    if dangerShown ~= "none" then hideDanger() end
  else
    danger.wrap:Show()
    if redMode == "secret" then
      -- Orange shows exactly where red does not.
      local invert = result.redInvert == true
      danger.wrap:SetAlphaFromBoolean(result.redFlag, invert and 1 or 0, invert and 0 or 1)
    else
      danger.wrap:SetAlpha(1)
    end
    local value
    if dangerMode == "plain" then value = result.dangerValue else value = result.dangerSecret end
    local parts = danger.all
    for i = 1, #parts do parts[i]:SetValue(value) end
    dangerShown = dangerMode
  end
  sound(result)
end

-- Every reset leaves both layers hidden with alpha 0, empty bars and no pulse.
function Alert:Reset()
  if not built then return end
  hideRed()
  hideDanger()
end

function Alert:SetTestCaption(on)
  if not built then build() end
  if on then captionFrame:Show() else captionFrame:Hide() end
end
