
local TM = DevilForever_ThreatMeter
local Reader = TM.Reader
local L = TM.L
local Meter = {}
TM.Meter = Meter

local floor, pcall, type = math.floor, pcall, type
local HolderOf, OnList = Reader.HolderOf, Reader.OnList
local READABLE, SECRET = Reader.READABLE, Reader.SECRET

local PLUGIN_NAME = "DETAILS_PLUGIN_DEVIL_THREAT"
local FRAME_NAME = "DevilForever_ThreatMeterPlugin"
local ICON = "Interface\\Icons\\Ability_Warrior_DefensiveStance"
local MIN_DETAILS_VERSION, AUTHOR, VERSION = 1, "DevilForever", "v0.1.0"
local NEUTRAL = {r = .55, g = .55, b = .55}
local MARK_TEXTURE = {
  holder = "Interface\\GroupFrame\\UI-Group-MainTankIcon",
  tank = "Interface\\LFGFrame\\UI-LFG-ICON-PORTRAITROLES",
  pet = "Interface\\Icons\\Ability_Hunter_Pet_Wolf",
}
local TANK_COORDS = {0, .28125, .328125, .625}
-- Time estimate: samples of the last WINDOW seconds, at least SPAN seconds apart, rising at least
-- MIN_SLOPE per second; shown up to MAX_SECONDS. A fall of more than DROP clears the samples.
local WINDOW, SPAN, MIN_SLOPE, MAX_SECONDS, DROP = 5, 2, .5, 99, 5
local SAMPLE_CAP = 40
-- The "to aggro" line needs at least LINE_MIN_ROWS rows in the window.
local LINE_MIN_ROWS = 4
local MIN_NAME_EM = 4

local Details = _G.Details
local plugin
local frame
local rows = {}          -- row widgets, reused
local shownCount = 0     -- rows that fit the window
local layoutDone = false
local columns = {pct = 0, value = 0, perSecond = 0, difference = 0, name = 0, mark = 0, pad = 0}
local entries = {}       -- source rows to show, in order, reused
local history = {}       -- [source row] = samples, reused
local probe
Meter.rows, Meter.columns = rows, columns

-- Shortened number: value and suffix for "%.3g%s". The unit changes where three significant
-- digits would round up to 1000 (from 999.5), so "%.3g" never prints an exponent; below .005 is 0.
local function short(n)
  local size = n < 0 and -n or n
  if size >= 999.5e6 then return n / 1e9, "G" end
  if size >= 999.5e3 then return n / 1e6, "M" end
  if size >= 999.5 then return n / 1e3, "k" end
  if size < .005 then return 0, "" end
  return n, ""
end
Meter.Short = short

local function fetchMedia(kind, name, fallback)
  local stub = _G.LibStub
  if type(stub) == "table" or type(stub) == "function" then
    local ok, media = pcall(stub, "LibSharedMedia-3.0", true)
    if ok and media and type(name) == "string" then
      local found, path = pcall(media.Fetch, media, kind, name, true)
      if found and path then return path end
    end
  end
  return fallback
end

local function onePixel(region)
  local util = _G.PixelUtil
  if type(util) == "table" and util.GetNearestPixelSize and region.GetEffectiveScale then
    local ok, size = pcall(util.GetNearestPixelSize, 1, region:GetEffectiveScale(), 1)
    if ok and type(size) == "number" and size > 0 then return size end
  end
  return 1
end

-- Texts carry a dark shadow so they stay readable on every class colour (light ones included);
-- the outline still follows the instance's setting through SetFont.
local function newText(parent, justify)
  local text = parent:CreateFontString(nil, "OVERLAY")
  text:SetShadowColor(0, 0, 0, 1)
  text:SetShadowOffset(1, -1)
  text:SetJustifyH(justify)
  text:SetWordWrap(false)
  if text.SetMaxLines then text:SetMaxLines(1) end
  return text
end

local function newRow()
  local bar = CreateFrame("StatusBar", nil, frame)
  bar:EnableMouse(false)
  bar:SetMinMaxValues(0, 100)
  bar:SetValue(0)
  local back = bar:CreateTexture(nil, "BACKGROUND")
  back:SetAllPoints(bar)
  back:SetColorTexture(0, 0, 0, .35)
  local row = {bar = bar, back = back, mark = bar:CreateTexture(nil, "OVERLAY"), border = {}}
  row.name = newText(bar, "LEFT")
  row.value = newText(bar, "RIGHT")
  row.pct = newText(bar, "RIGHT")
  row.perSecond = newText(bar, "RIGHT")
  row.difference = newText(bar, "RIGHT")
  for i = 1, 4 do
    local edge = bar:CreateTexture(nil, "OVERLAY")
    edge:SetColorTexture(1, 1, 1, .9)
    edge:Hide()
    row.border[i] = edge
  end
  bar:Hide()
  return row
end

local function measure(text)
  probe:SetText(text)
  return probe:GetStringWidth()
end

-- Column widths for the current font. Optional columns (difference, then per second) and then the
-- value column give way so the name keeps at least MIN_NAME_EM font sizes; the name truncates.
local function fitColumns(width, rowHeight, size)
  local settings = TM.Settings
  local pad = floor(size * .25 + .5)
  columns.pad, columns.mark = pad, rowHeight
  columns.pct = measure("100%")
  columns.value = measure("99.9k")
  columns.perSecond = settings:Get("perSecond") == true and measure("99.9k/s") or 0
  columns.difference = settings:Get("difference") == true and measure("-99.9k") or 0
  local minName = size * MIN_NAME_EM
  local function nameWidth()
    local used = columns.mark + columns.pct + pad * 2
    for _, key in ipairs({"value", "perSecond", "difference"}) do
      if columns[key] > 0 then used = used + columns[key] + pad end
    end
    return width - used
  end
  for _, key in ipairs({"difference", "perSecond", "value"}) do
    if nameWidth() >= minName then break end
    columns[key] = 0
  end
  columns.name = nameWidth()
  if columns.name < 0 then columns.name = 0 end
end

local function placeText(row, key, right, width)
  local text = row[key]
  text:ClearAllPoints()
  if width > 0 then
    text:SetPoint("RIGHT", row.bar, "RIGHT", -right, 0)
    text:SetWidth(width)
    text:Show()
    return right + width + columns.pad
  end
  text:SetText("")
  text:Hide()
  return right
end

-- Name text: the name column, or (wide) the whole row for the "to aggro" line.
local rowWidth = 0
local function placeName(row, wide)
  if row.wide == wide then return end
  row.wide = wide
  local name = row.name
  name:ClearAllPoints()
  if wide then
    name:SetPoint("LEFT", row.bar, "LEFT", columns.pad, 0)
    name:SetWidth(rowWidth - 2 * columns.pad)
  else
    name:SetPoint("LEFT", row.bar, "LEFT", columns.mark + columns.pad, 0)
    name:SetWidth(columns.name)
  end
end

local function configureRow(row, index, width, rowHeight, spacing, face, size, flags, texture)
  local bar = row.bar
  bar:ClearAllPoints()
  bar:SetPoint("TOPLEFT", frame, "TOPLEFT", 0, -(index - 1) * (rowHeight + spacing))
  bar:SetWidth(width)
  bar:SetHeight(rowHeight)
  bar:SetStatusBarTexture(texture)
  for _, key in ipairs({"name", "value", "pct", "perSecond", "difference"}) do
    row[key]:SetFont(face, size, flags)
  end
  row.mark:ClearAllPoints()
  row.mark:SetPoint("LEFT", bar, "LEFT", 0, 0)
  row.mark:SetWidth(rowHeight)
  row.mark:SetHeight(rowHeight)
  local right = columns.pad
  right = placeText(row, "pct", right, columns.pct)
  right = placeText(row, "value", right, columns.value)
  right = placeText(row, "perSecond", right, columns.perSecond)
  placeText(row, "difference", right, columns.difference)
  row.wide = nil
  placeName(row, false)
  local px = onePixel(bar)
  local b = row.border
  b[1]:ClearAllPoints(); b[1]:SetPoint("TOPLEFT", bar, "TOPLEFT"); b[1]:SetPoint("TOPRIGHT", bar, "TOPRIGHT"); b[1]:SetHeight(px)
  b[2]:ClearAllPoints(); b[2]:SetPoint("BOTTOMLEFT", bar, "BOTTOMLEFT"); b[2]:SetPoint("BOTTOMRIGHT", bar, "BOTTOMRIGHT"); b[2]:SetHeight(px)
  b[3]:ClearAllPoints(); b[3]:SetPoint("TOPLEFT", bar, "TOPLEFT"); b[3]:SetPoint("BOTTOMLEFT", bar, "BOTTOMLEFT"); b[3]:SetWidth(px)
  b[4]:ClearAllPoints(); b[4]:SetPoint("TOPRIGHT", bar, "TOPRIGHT"); b[4]:SetPoint("BOTTOMRIGHT", bar, "BOTTOMRIGHT"); b[4]:SetWidth(px)
end

local function blank(row)
  row.bar:SetValue(0)
  row.bar:SetStatusBarColor(NEUTRAL.r, NEUTRAL.g, NEUTRAL.b, 1)
  row.name:SetText("")
  row.value:SetText("")
  row.pct:SetText("")
  row.perSecond:SetText("")
  row.difference:SetText("")
  row.mark:Hide()
  row.markState = nil
  for i = 1, 4 do row.border[i]:Hide() end
  row.source, row.isLine, row.lineGap, row.lineSeconds = nil, false, nil, nil
end

-- Empties every row widget.
local function clearRows()
  for i = 1, #rows do
    blank(rows[i])
    rows[i].bar:Hide()
  end
end

local function instance()
  if not plugin then return nil end
  local ok, found = pcall(plugin.GetPluginInstance, plugin)
  if ok then return found end
  return nil
end

-- Rows = floor(height / (row height + spacing)); the spacing is the instance's row spacing (1 by
-- default). Font, size, outline and texture come from the instance's row_info.
function Meter:Layout()
  local inst = instance()
  if not frame or not inst or type(inst.row_info) ~= "table" then return false end
  local okSize, width, height = pcall(inst.GetSize, inst)
  if not okSize or type(width) ~= "number" or type(height) ~= "number" then return false end
  local info = inst.row_info
  local rowHeight = type(info.height) == "number" and info.height > 0 and info.height or 14
  local size = type(info.font_size) == "number" and info.font_size > 0 and info.font_size or 10
  local spacing = type(info.space) == "table" and type(info.space.between) == "number" and info.space.between or 1
  local face = fetchMedia("font", info.font_face, info.font_face_file)
  local flags = info.textL_outline and "OUTLINE" or ""
  local texture = fetchMedia("statusbar", info.texture, info.texture_file)
  frame:SetSize(width, height)
  if not probe then
    probe = frame:CreateFontString(nil, "OVERLAY")
    probe:Hide()
  end
  probe:SetFont(face, size, flags)
  fitColumns(width, rowHeight, size)
  rowWidth = width
  shownCount = floor(height / (rowHeight + spacing))
  if shownCount < 0 then shownCount = 0 end
  for i = #rows + 1, shownCount do rows[i] = newRow() end
  for i = 1, #rows do
    configureRow(rows[i], i, width, rowHeight, spacing, face, size, flags, texture)
  end
  layoutDone = true
  self.count = shownCount
  clearRows()
  return true
end

-- True only while the plugin frame is visible.
function Meter:IsShown()
  return frame ~= nil and frame:IsVisible() == true
end

-- Samples per source row: times, scaled and raw (readable only).
local function samplesOf(row)
  local h = history[row]
  if not h then
    h = {t = {}, s = {}, r = {}, first = 1, n = 0, pass = nil, version = nil}
    history[row] = h
  end
  return h
end

local function clearSamples(h) h.first, h.n = 1, 0 end

local function addSample(row, now)
  local h = samplesOf(row)
  local version = Reader.rosterVersion
  if h.version ~= version then
    clearSamples(h)
    h.version = version
  end
  if row.readPass == h.pass then return h end
  h.pass = row.readPass
  if row.scaledKind ~= READABLE or row.rawKind ~= READABLE then
    clearSamples(h)
    return h
  end
  local scaled, raw = row.scaled, row.raw
  if h.n > 0 then
    local last = (h.first + h.n - 2) % SAMPLE_CAP + 1
    if h.s[last] - scaled > DROP or raw < h.r[last] then clearSamples(h) end
  end
  while h.n > 0 and now - h.t[h.first] > WINDOW do
    h.first = h.first % SAMPLE_CAP + 1
    h.n = h.n - 1
  end
  if h.n == SAMPLE_CAP then
    h.first = h.first % SAMPLE_CAP + 1
    h.n = h.n - 1
  end
  local slot = (h.first + h.n - 1) % SAMPLE_CAP + 1
  h.t[slot], h.s[slot], h.r[slot] = now, scaled, raw
  h.n = h.n + 1
  return h
end

-- Span in seconds between the oldest and the newest sample, with both indices; nil under SPAN.
local function spanOf(h)
  if not h or h.n < 2 then return nil end
  local last = (h.first + h.n - 2) % SAMPLE_CAP + 1
  local span = h.t[last] - h.t[h.first]
  if span < SPAN then return nil end
  return span, h.first, last
end

-- Seconds until scaled reaches 100, or nil.
local function secondsToAggro(h)
  local span, first, last = spanOf(h)
  if not span then return nil end
  local slope = (h.s[last] - h.s[first]) / span
  if slope < MIN_SLOPE then return nil end
  local seconds = (100 - h.s[last]) / slope
  if seconds > MAX_SECONDS then return nil end
  return floor(seconds + .5)
end

-- Raw threat per second shown / 100, or nil.
local function perSecond(h)
  local span, first, last = spanOf(h)
  if not span then return nil end
  return (h.r[last] - h.r[first]) / span / 100
end
Meter.SecondsToAggro, Meter.PerSecond, Meter.history = secondsToAggro, perSecond, history

local function hasData(row)
  if OnList(row) then return true end
  return row.rawKind == READABLE or row.rawKind == SECRET
end

local function scaledOrder(row)
  if row.scaledKind == READABLE then return row.scaled end
  return -1
end

local function rawOrder(row)
  if row.rawKind == READABLE then return row.raw end
  return -1
end

-- Readable scaled descending, raw threat descending, roster order.
local function before(a, b)
  local sa, sb = scaledOrder(a), scaledOrder(b)
  if sa ~= sb then return sa > sb end
  local ra, rb = rawOrder(a), rawOrder(b)
  if ra ~= rb then return ra > rb end
  return (a.order or 0) < (b.order or 0)
end

local function eligible(row)
  return row and row.active ~= false and (row.isPlayer or hasData(row))
end

-- entries = holder first, then sorted (or roster order when any scaled is secret); returns count,
-- the player's index and the holder row.
local function collect(source)
  local list, count = source.rows, source.count or 0
  local holder, anySecret = nil, false
  for i = 1, count do
    local row = list[i]
    if eligible(row) then
      if not holder and HolderOf(row) == true then holder = row end
      if row.scaledKind == SECRET then anySecret = true end
    end
  end
  local n = 0
  if holder then
    n = 1
    entries[1] = holder
  end
  local first = n + 1
  for i = 1, count do
    local row = list[i]
    if row ~= holder and eligible(row) then
      n = n + 1
      entries[n] = row
    end
  end
  for i = n + 1, #entries do entries[i] = nil end
  if not anySecret then
    -- Insertion sort of entries[first..n]: no table allocation.
    for i = first + 1, n do
      local row = entries[i]
      local j = i - 1
      while j >= first and before(row, entries[j]) do
        entries[j + 1] = entries[j]
        j = j - 1
      end
      entries[j + 1] = row
    end
  end
  local playerIndex
  for i = 1, n do
    if entries[i].isPlayer then
      playerIndex = i
      break
    end
  end
  return n, playerIndex, holder
end

local function classColor(row)
  local colors = _G.RAID_CLASS_COLORS
  local class = row.class
  if type(class) == "string" and type(colors) == "table" and colors[class] then return colors[class] end
  return NEUTRAL
end

local function setMark(row, state)
  row.markState = state
  local mark = row.mark
  if not state then
    mark:Hide()
    return
  end
  mark:SetTexture(MARK_TEXTURE[state])
  if state == "tank" then mark:SetTexCoord(TANK_COORDS[1], TANK_COORDS[2], TANK_COORDS[3], TANK_COORDS[4])
  else mark:SetTexCoord(0, 1, 0, 1) end
  mark:Show()
end

local function paint(widget, row, holder)
  widget.source, widget.isLine = row, false
  placeName(widget, false)
  widget.bar:Show()
  local color = classColor(row)
  widget.bar:SetStatusBarColor(color.r, color.g, color.b, 1)
  local nameKind = row.nameKind
  if nameKind == SECRET then widget.name:SetText(row.nameSecret)
  elseif nameKind == READABLE then widget.name:SetText(row.name)
  else widget.name:SetText("") end
  if row.scaledKind == READABLE then
    widget.bar:SetValue(row.scaled)
    widget.pct:SetFormattedText("%.0f%%", row.scaled)
  elseif row.scaledKind == SECRET then
    widget.bar:SetValue(row.scaledSecret)
    widget.pct:SetFormattedText("%.0f%%", row.scaledSecret)
  else
    widget.bar:SetValue(0)
    widget.pct:SetText("")
  end
  if columns.value > 0 and row.rawKind == READABLE then
    local value, suffix = short(row.raw / 100)
    widget.value:SetFormattedText("%.3g%s", value, suffix)
  else
    widget.value:SetText("")
  end
  local h = history[row]
  local rate = columns.perSecond > 0 and perSecond(h) or nil
  if rate then
    local value, suffix = short(rate)
    widget.perSecond:SetFormattedText("%.3g%s/s", value, suffix)
  else
    widget.perSecond:SetText("")
  end
  if columns.difference > 0 and holder and holder ~= row and row.rawKind == READABLE and holder.rawKind == READABLE then
    local d = (holder.raw - row.raw) / 100
    if d >= 0 then
      local value, suffix = short(d)
      widget.difference:SetFormattedText("-%.3g%s", value, suffix)
    else
      local value, suffix = short(-d)
      widget.difference:SetFormattedText("+%.3g%s", value, suffix)
    end
  else
    widget.difference:SetText("")
  end
  if row == holder then setMark(widget, "holder")
  elseif row.isPet then setMark(widget, "pet")
  elseif row.role == "tank" then setMark(widget, "tank")
  else setMark(widget, nil) end
  local own = row.isPlayer == true
  for i = 1, 4 do
    if own then widget.border[i]:Show() else widget.border[i]:Hide() end
  end
end

-- "to aggro: gap, about N s" for a readable player row that is not the holder; false otherwise.
local function paintLine(widget, player)
  blank(widget)
  widget.isLine = true
  placeName(widget, true)
  widget.bar:Show()
  local scaled, raw = player.scaled, player.raw
  local gap = raw * (100 / scaled - 1) / 100
  local value, suffix = short(gap)
  local seconds = secondsToAggro(history[player])
  if seconds then
    widget.name:SetFormattedText(L.TO_AGGRO_TIME, value, suffix, seconds)
  else
    widget.name:SetFormattedText(L.TO_AGGRO, value, suffix)
  end
  widget.lineGap, widget.lineSeconds = gap, seconds
end

local function lineWanted(player, holder)
  if not player or player == holder or shownCount < LINE_MIN_ROWS then return false end
  if player.scaledKind ~= READABLE or player.rawKind ~= READABLE then return false end
  return player.scaled > 0
end

-- Not readably below the threshold: a member that must not be pushed out for the line.
local function important(row, threshold)
  if not row then return false end
  if row.scaledKind ~= READABLE then return true end
  return row.scaled >= threshold
end

-- State of the current draw, kept at file level so a pass makes no closures.
local drawn, drawHolder, drawPlayer, drawLine = 0, nil, nil, false

local function put(row)
  drawn = drawn + 1
  paint(rows[drawn], row, drawHolder)
  if drawLine and row == drawPlayer then
    drawn = drawn + 1
    paintLine(rows[drawn], drawPlayer)
  end
end

-- source: Reader or TM.Test (rows, count, player).
function Meter:Draw(source, result)
  if not self:IsShown() or not layoutDone then return end
  -- Nothing to show for a dead target.
  local target = source.target
  if target and target.exists ~= false and target.dead == true then
    if self.drawn ~= 0 then clearRows() end
    self.drawn = 0
    return
  end
  local now = GetTime()
  local list = source.rows
  for i = 1, source.count or 0 do
    local row = list[i]
    if row and row.active ~= false then addSample(row, now) end
  end
  local n, playerIndex, holder = collect(source)
  local slots = shownCount
  local player = playerIndex and entries[playerIndex] or nil
  local withLine = lineWanted(player, holder)
  if withLine and n + 1 > slots then
    local dropped
    if playerIndex <= slots - 1 then dropped = entries[slots] else dropped = entries[slots - 1] end
    if dropped == player then dropped = nil end
    if important(dropped, TM.Settings:Get("threshold")) then withLine = false end
  end
  drawn, drawHolder, drawPlayer, drawLine = 0, holder, player, withLine
  local memberSlots = withLine and slots - 1 or slots
  if memberSlots > 0 then
    if not playerIndex or playerIndex <= memberSlots then
      for i = 1, (n < memberSlots and n or memberSlots) do put(entries[i]) end
    else
      for i = 1, memberSlots - 1 do put(entries[i]) end
      put(player)
    end
  end
  for i = drawn + 1, #rows do
    blank(rows[i])
    rows[i].bar:Hide()
  end
  drawHolder, drawPlayer = nil, nil
  self.drawn = drawn
end

-- Every reset empties the window and forgets the samples.
function Meter:Reset()
  for _, h in pairs(history) do clearSamples(h) end
  clearRows()
  self.drawn = 0
end

local function redraw()
  if TM.frame and TM.frame:IsShown() and TM.Pass then TM:Pass() else clearRows() end
end

local function onDetailsEvent(self, event, ...)
  if event == "SHOW" then
    Meter:Layout()
    redraw()
  elseif event == "HIDE" then
    clearRows()
  elseif event == "DETAILS_INSTANCE_SIZECHANGED" or event == "DETAILS_INSTANCE_ENDRESIZE" or event == "DETAILS_OPTIONS_MODIFIED" then
    local which = ...
    if which ~= nil and which == instance() then
      Meter:Layout()
      redraw()
    end
  elseif event == "DETAILS_INSTANCE_STARTSTRETCH" then
    local inst = instance()
    if frame and inst and inst.baseframe then
      frame:SetFrameStrata("TOOLTIP")
      frame:SetFrameLevel(inst.baseframe:GetFrameLevel() + 1)
    end
  elseif event == "DETAILS_INSTANCE_ENDSTRETCH" then
    if frame then frame:SetFrameStrata("HIGH") end
  end
end

local function install()
  if Meter.installed then return end
  local okCall, done, saved = pcall(Details.InstallPlugin, Details, "RAID", L.PLUGIN_NAME, ICON, plugin, PLUGIN_NAME,
    MIN_DETAILS_VERSION, AUTHOR, VERSION, {})
  if not okCall then
    Meter.installError = tostring(done)
  elseif type(done) == "table" then
    Meter.installError = tostring(done.errortext)
  elseif done ~= true then
    Meter.installError = "name taken"
  end
  if Meter.installError then
    print(L.ADDON_TITLE .. ": " .. L.INSTALL_ERROR .. " (" .. Meter.installError .. ")")
    return
  end
  for _, event in ipairs({"DETAILS_INSTANCE_SIZECHANGED", "DETAILS_INSTANCE_ENDRESIZE", "DETAILS_INSTANCE_STARTSTRETCH",
                          "DETAILS_INSTANCE_ENDSTRETCH", "DETAILS_OPTIONS_MODIFIED"}) do
    Details:RegisterEvent(plugin, event)
  end
  Meter.installed, Meter.saved = true, saved
end

-- The plugin object inherits Details' methods; only OnEvent, OnDetailsEvent and OpenOptionsPanel
-- are set on it.
if type(Details) == "table" and type(Details.NewPluginObject) == "function" then
  plugin = Details:NewPluginObject(FRAME_NAME)
  frame = plugin.Frame
  Meter.plugin, Meter.frame = plugin, frame
  if plugin.SetPluginDescription then plugin:SetPluginDescription(L.PLUGIN_DESCRIPTION) end
  -- NewPluginObject calls this with ADDON_LOADED at PLAYER_LOGIN.
  plugin.OnEvent = function(_, _, event)
    if event == "ADDON_LOADED" then install() end
  end
  plugin.OnDetailsEvent = onDetailsEvent
  plugin.OpenOptionsPanel = function()
    local options = TM.Options
    if options and options.Open then options:Open() end
  end
end
