---@class addonTableChattynator
local addonTable = select(2, ...)

---@class ChatFrameMixin: Frame
addonTable.Display.ChatFrameMixin = {}

function addonTable.Display.ChatFrameMixin:OnLoad()
  self:SetHyperlinkPropagateToParent(true)
  self:SetMovable(true)
  self:SetResizable(true)
  self:SetResizeBounds(240, 140)
  self:SetClampedToScreen(true)

  self.editBoxBaseOffset = 6

  self:SetScript("OnSizeChanged", function()
    self.ButtonsBar:Update()
    self:SavePosition()
    self:SaveSize()
    if self.devilForeverManaged then self.ScrollingMessages:Render() end
  end)

  self.ScrollingMessagesWrapper = CreateFrame("Frame", nil, self)
  self.ScrollingMessagesWrapper:SetHyperlinkPropagateToParent(true)
  self.ScrollingMessages = CreateFrame("Frame", nil, self.ScrollingMessagesWrapper)
  self.ScrollingMessages:SetPoint("TOPLEFT")
  self.ScrollingMessages:SetPoint("BOTTOMRIGHT", -5, 0)
  Mixin(self.ScrollingMessages, addonTable.Display.ScrollingMessagesMixin)
  self.ScrollingMessages:MyOnLoad()

  self.ScrollingMessagesWrapper:SetPoint("TOPLEFT", 34, -27)
  self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 38)

  self.resizeWidget = CreateFrame("Button", nil, self)
  self.resizeWidget:SetSize(20, 22)
  self.resizeWidget:SetPoint("TOPRIGHT", self.ScrollingMessages, -5,  0)
  self.resizeWidget:RegisterForDrag("LeftButton")
  self.resizeWidget:SetScript("OnDragStart", function()
    self:StartSizing("TOPRIGHT")
  end)
  self.resizeWidget:SetScript("OnDragStop", function()
    self:StopMovingOrSizing()
    self:SaveSize()
  end)
  addonTable.Skins.AddFrame("ResizeWidget", self.resizeWidget)
  self.resizeWidget:SetShown(not addonTable.Config.Get(addonTable.Config.Options.LOCKED))

  self.TabsBar = CreateFrame("Frame", nil, self)
  Mixin(self.TabsBar, addonTable.Display.TabsBarMixin)
  self.TabsBar:OnLoad()
  self.TabsBar:SetPoint("TOPLEFT", 32, 0)
  self.TabsBar:SetPoint("TOPRIGHT")
  self.TabsBar:SetHeight(22)

  self.ButtonsBar = CreateFrame("Frame", nil, self)
  Mixin(self.ButtonsBar, addonTable.Display.ButtonsBarMixin)
  self.ButtonsBar:OnLoad()
  self.ButtonsBar:SetShown(addonTable.Config.Get(addonTable.Config.Options.SHOW_BUTTONS) ~= "never")

  addonTable.CallbackRegistry:RegisterCallback("Render", function(_, newMessages)
    if self:GetID() == 0 then
      return
    end
    self.TabsBar:ApplyFlashing(newMessages)
    self.ScrollingMessages:Render(newMessages)
  end, self)

  addonTable.CallbackRegistry:RegisterCallback("RefreshStateChange", function(_, refreshState)
    if self:GetID() ~= 0 and refreshState[addonTable.Constants.RefreshReason.Tabs] then
      self.TabsBar:RefreshTabs()
      self.ScrollingMessages:Render()
    end
    if refreshState[addonTable.Constants.RefreshReason.MessageWidget] then
      if self:GetID() ~= 0 then
        self.ScrollingMessages:Render()
      end
    end
    if refreshState[addonTable.Constants.RefreshReason.Locked] then
      self.resizeWidget:SetShown(not addonTable.Config.Get(addonTable.Config.Options.LOCKED))
      self:ApplyPreparedInterior()
    end
    if refreshState[addonTable.Constants.RefreshReason.MessageFont] then
      self:UpdateEditBox()
    end
  end)

  addonTable.CallbackRegistry:RegisterCallback("SettingChanged", function(_, settingName)
    if self:GetID() == 0 then
      return
    end
    if settingName == addonTable.Config.Options.WINDOWS then
      local ownWindowData = addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()]
      if not ownWindowData then
        addonTable.Core.ReleaseClosedChatFrame(self:GetID())
      else
        self:UpdatePreparedBounds()
        self:ClearAllPoints()
        self:SetPoint(unpack(addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].position))
        self:SetSize(unpack(addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].size))
        self:ApplyPreparedInterior()
        self.ButtonsBar:Update()
      end
    elseif settingName == addonTable.Config.Options.BUTTON_POSITION then
      self.ButtonsBar:Update()
      self:ApplyButtonPositionAnchors()
      self:ApplyTabsShowing()
      self.ScrollingMessages:Render()
    elseif settingName == addonTable.Config.Options.SHOW_BUTTONS then
      self.ButtonsBar:SetShown(addonTable.Config.Get(addonTable.Config.Options.SHOW_BUTTONS) ~= "never")
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.EDIT_BOX_POSITION and self:GetID() == 1 then
      self:UpdateEditBox()
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.EDIT_BOX_WIDTH and self:GetID() == 1 then
      self:UpdateEditBox()
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.EDIT_BOX_HEIGHT and self:GetID() == 1 then
      self:UpdateEditBox()
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.EDIT_BOX_HORIZONTAL_OFFSET and self:GetID() == 1 then
      self:UpdateEditBox()
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.EDIT_BOX_VERTICAL_OFFSET and self:GetID() == 1 then
      self:UpdateEditBox()
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.SHOW_TABS then
      self:ApplyTabsShowing()
      self.ButtonsBar:Update()
    elseif settingName == addonTable.Config.Options.FADE_COMPLETELY then
      self.shouldFadeCompletely = addonTable.Config.Get(addonTable.Config.Options.FADE_COMPLETELY)
    elseif settingName == addonTable.Config.Options.FADED_ALPHA then
      self.fadedAlpha = addonTable.Config.Get(addonTable.Config.Options.FADED_ALPHA)
    end
  end)

  addonTable.Skins.AddFrame("ChatFrame", self)

  self.shouldFadeCompletely = addonTable.Config.Get(addonTable.Config.Options.FADE_COMPLETELY)
  self.fadedAlpha = addonTable.Config.Get(addonTable.Config.Options.FADED_ALPHA)

  local step = 0.08
  C_Timer.NewTicker(step, function()
    local alpha = self:GetAlpha()
    if not self.shouldFadeCompletely or self:IsMouseOver() or self.ButtonsBar:IsMouseOver() or ChatFrame1EditBox:HasFocus() or self.ScrollingMessages:IsAnyShown() or not self.ScrollingMessages:IsShown() then
      if alpha < 1 then
        self:SetAlpha(alpha + step * 8)
      end
    elseif alpha < self.fadedAlpha then
      self:SetAlpha(math.min(alpha + step * 8, self.fadedAlpha))
    elseif self.shouldFadeCompletely then
      if alpha > self.fadedAlpha and not self.ScrollingMessages:IsAnyShown() then
        local newAlpha = math.max(self.fadedAlpha, alpha - 1/3 * step)
        self:SetAlpha(newAlpha)
      end
    end
    if self:GetID() == 1 then
      ChatFrame1EditBox:SetAlpha(self:GetAlpha())
    end
    self:UpdatePreparedHover()
  end)
end

function addonTable.Display.ChatFrameMixin:Reset()
  self:UpdatePreparedBounds()
  local function SetPosition()
    self:SetPoint(unpack(addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].position))
  end
  local state = pcall(SetPosition)
  if not state then
    self:SetPoint("CENTER", UIParent)
  end
  self:SetSize(unpack(addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].size))

  self.filterFunc = nil

  self.tabIndex = 1

  self.TabsBar:Reset()

  self:RepositionBlizzardWidgets()
  if self:GetID() == 1 then
    self.ButtonsBar:AddBlizzardButtons()
  end
  self.ButtonsBar:AddButtons()
  self.ButtonsBar:Update()
  self:AdjustMessageAnchors()
  self:ApplyButtonPositionAnchors()
  self:ApplyTabsShowing()

  self:ApplyPreparedInterior()
  self.TabsBar:RefreshTabs()
end

function addonTable.Display.ChatFrameMixin:SavePosition()
  local point1, anchorFrame, point2, x, y = self:GetPoint(1)
  local anchorFrameName = anchorFrame and anchorFrame:GetName() or "UIParent"
  addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].position = {point1, anchorFrameName, point2, x, y}
end

function addonTable.Display.ChatFrameMixin:SaveSize()
  local x, y = self:GetSize()
  addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].size = {x, y}
end

function addonTable.Display.ChatFrameMixin:RepositionBlizzardWidgets()
  if self:GetID() == 1 and not addonTable.Data.BlizzardEditBoxAssigned then
    addonTable.Data.BlizzardEditBoxAssigned = true

    -- We use the default edit box rather than instantiating our own so that the keyboard shortcuts to open it work
    self:UpdateEditBox()
    addonTable.Skins.AddFrame("ChatEditBox", ChatFrame1EditBox)
  end
end

function addonTable.Display.ChatFrameMixin:AdjustMessageAnchors()
  if self:GetID() == 1 then
    return
  end
  self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 5)
end

function addonTable.Display.ChatFrameMixin:ApplyButtonPositionAnchors()
  local position = addonTable.Config.Get(addonTable.Config.Options.BUTTON_POSITION)
  if position:match("outside_left") then
    self.TabsBar:SetPoint("TOPLEFT", 32, 0)
  else
    self.TabsBar:SetPoint("TOPLEFT", 4, 0)
  end
end

function addonTable.Display.ChatFrameMixin:UpdatePreparedBounds()
  local setup = DevilForever_ChatSetup
  self.devilForeverManaged = setup and setup.IsManagedChattynatorWindow and setup.IsManagedChattynatorWindow(self:GetID()) or false
  self.ScrollingMessages.devilForeverManaged = self.devilForeverManaged
  if not setup or not setup.IsManagedChattynatorWindow then
    local size = addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].size
    self:SetResizeBounds(math.min(240, size[1]), math.min(140, size[2]))
  else
    self:SetResizeBounds(self.devilForeverManaged and 80 or 240, self.devilForeverManaged and 80 or 140)
  end
end

function addonTable.Display.ChatFrameMixin:ApplyPreparedInterior()
  if not self.devilForeverManaged or addonTable.Config.Get(addonTable.Config.Options.CURRENT_SKIN) ~= "devilforever" then return end
  local position = addonTable.Config.Get(addonTable.Config.Options.BUTTON_POSITION)
  local buttons = addonTable.Config.Get(addonTable.Config.Options.SHOW_BUTTONS)
  local buttonsVisible = buttons == "always" or buttons == "hover" and self.preparedButtons
  self.ScrollingMessagesWrapper:SetPoint("TOPLEFT", buttonsVisible and position == "inside_left" and 32 or 4,
    -4)
  self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", buttonsVisible and position == "inside_right" and -32 or -1, 7)
  local setup = DevilForever_ChatSetup
  local centre = setup and setup.GetChattynatorTabCentre and setup.GetChattynatorTabCentre()
  if centre then
    local windowTop = addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[self:GetID()].position[5]
    local offset = centre - windowTop + 6
    self.TabsBar:ClearAllPoints()
    self.TabsBar:SetPoint("TOPLEFT", self, "TOPLEFT", 4, offset)
    self.TabsBar:SetPoint("TOPRIGHT", self, "TOPRIGHT", -26, offset)
    self.TabsBar:SetHeight(12)
  end
  self.resizeWidget:ClearAllPoints()
  self.resizeWidget:SetSize(12, 12)
  self.resizeWidget:SetPoint("TOPRIGHT", self.TabsBar, "TOPRIGHT", 24, 0)
  self.resizeWidget:SetShown(self.preparedTools and not addonTable.Config.Get(addonTable.Config.Options.LOCKED) or false)
  self.ScrollingMessages.devilForeverManaged = true
  if self:GetID() == 1 and addonTable.Config.Get(addonTable.Config.Options.EDIT_BOX_POSITION) == "bottom" then
    local bottom = setup and setup.GetChattynatorInputBottom and setup.GetChattynatorInputBottom()
    if bottom then
      local windowTop = addonTable.Config.Get(addonTable.Config.Options.WINDOWS)[1].position[5]
      ChatFrame1EditBox:ClearAllPoints()
      ChatFrame1EditBox:SetPoint("BOTTOMLEFT", self, "TOPLEFT", 8, bottom - windowTop)
      ChatFrame1EditBox:SetPoint("BOTTOMRIGHT", self, "TOPRIGHT", -24, bottom - windowTop)
    end
  end
end

function addonTable.Display.ChatFrameMixin:UpdatePreparedHover()
  if not self.devilForeverManaged or addonTable.Config.Get(addonTable.Config.Options.CURRENT_SKIN) ~= "devilforever" then return end
  local tabs = addonTable.Config.Get(addonTable.Config.Options.SHOW_TABS) == "hover"
  local buttons = addonTable.Config.Get(addonTable.Config.Options.SHOW_BUTTONS) == "hover"
  local tabHover = self.TabsBar:IsMouseOver() or self.resizeWidget:IsMouseOver() or false
  local buttonHover = self.ButtonsBar.active and self.ButtonsBar:IsMouseOver() or false
  if self:IsMouseOver() then
    local x = GetCursorPosition() / self:GetEffectiveScale() - self:GetLeft()
    buttonHover = buttonHover or x >= 0 and x <= 8
  end
  local buttonOpen = buttonHover or buttons and self.ButtonsBar.active or false
  local tabOpen = tabHover or tabs and self.TabsBar.active or false
  local widthChanged = buttonOpen ~= (self.preparedButtons or false)
  if widthChanged or tabOpen ~= (self.preparedTools or false) then
    self.preparedButtons, self.preparedTools = buttonOpen, tabOpen
    self:ApplyPreparedInterior()
    if widthChanged then
      self.ButtonsBar:Update()
      self.ScrollingMessages:Render()
    end
  end
  if tabs and tabHover ~= self.preparedTabHover then
    self.preparedTabHover = tabHover
    if tabHover then self.TabsBar:OnEnter() else self.TabsBar:OnLeave() end
  end
  if buttons and buttonHover ~= self.preparedButtonHover then
    self.preparedButtonHover = buttonHover
    if buttonHover then self.ButtonsBar:OnEnter() else self.ButtonsBar:OnLeave() end
  end
end

function addonTable.Display.ChatFrameMixin:ApplyTabsShowing()
  local position = addonTable.Config.Get(addonTable.Config.Options.BUTTON_POSITION)
  self.ScrollingMessages:SetPoint("TOPRIGHT",position == "outside_right" and -34 or 0, 0)
  if addonTable.Config.Get(addonTable.Config.Options.SHOW_TABS) ~= "never" then
    self.ScrollingMessagesWrapper:SetPoint("TOPLEFT", position == "outside_left" and 34 or 2, -27)
  else
    self.ScrollingMessagesWrapper:SetPoint("TOPLEFT", position == "outside_left" and 34 or 2, -5)
  end
  self:ApplyPreparedInterior()
end

function addonTable.Display.ChatFrameMixin:UpdateEditBox()
  if self:GetID() ~= 1 then
    return
  end
  local position = addonTable.Config.Get(addonTable.Config.Options.EDIT_BOX_POSITION)
  local xOffset = addonTable.Config.Get(addonTable.Config.Options.EDIT_BOX_HORIZONTAL_OFFSET)
  local yOffset = addonTable.Config.Get(addonTable.Config.Options.EDIT_BOX_VERTICAL_OFFSET)
  local width = addonTable.Config.Get(addonTable.Config.Options.EDIT_BOX_WIDTH)/2
  local scale = addonTable.Core.GetFontScalingFactor()
  local height = addonTable.Config.Get(addonTable.Config.Options.EDIT_BOX_HEIGHT)
  ChatFrame1EditBox:ClearAllPoints()
  -- A scaled edit box loses IME language switching (the Korean Hangul/English key), so the box stays at
  -- scale 1 and its height, anchor offsets and fonts carry the factor instead.
  ChatFrame1EditBox:SetScale(1)
  ChatFrame1EditBox:SetHeight(height * scale)

  if position == "bottom" then
    local _, _, _, clampBottom = self:GetClampRectInsets()
    self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 6 + ChatFrame1EditBox:GetHeight() - clampBottom)
    ChatFrame1EditBox:SetPoint("TOPLEFT", self, "BOTTOMLEFT", 0, (yOffset + height - clampBottom * scale) * scale)
    ChatFrame1EditBox:SetPoint("TOPRIGHT", self, "BOTTOMRIGHT", 0, (height - clampBottom * scale) * scale)
  elseif position == "top" then
    self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 5)
    ChatFrame1EditBox:SetPoint("TOPLEFT", self, "TOPLEFT", 0, yOffset * scale)
    ChatFrame1EditBox:SetPoint("TOPRIGHT", self, "TOPRIGHT", 0, 0)
  elseif position == "screenBottom" then
    self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 5)
    ChatFrame1EditBox:SetPoint("BOTTOMLEFT", nil, "BOTTOM", (-width + xOffset) * scale, yOffset * scale)
    ChatFrame1EditBox:SetPoint("BOTTOMRIGHT", nil, "BOTTOM", (width + xOffset) * scale, 0)
  elseif position == "screenCenter" then
    self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 5)
    ChatFrame1EditBox:SetPoint("LEFT", nil, "CENTER", (-width + xOffset) * scale, yOffset * scale)
    ChatFrame1EditBox:SetPoint("RIGHT", nil, "CENTER", (width + xOffset) * scale, 0)
  elseif position == "screenTop" then
    self.ScrollingMessagesWrapper:SetPoint("BOTTOMRIGHT", 0, 5)
    ChatFrame1EditBox:SetPoint("TOPLEFT", nil, "TOP", (-width + xOffset) * scale, yOffset * scale)
    ChatFrame1EditBox:SetPoint("TOPRIGHT", nil, "TOP", (width + xOffset) * scale, 0)
  end

  local font = addonTable.Core.GetScaledFont(addonTable.Core.GetFontByID(addonTable.Config.Get(addonTable.Config.Options.MESSAGE_FONT)), scale)
  ChatFrame1EditBox:SetFontObject(font)
  for _, r in pairs({ChatFrame1EditBox:GetRegions()}) do
    if r:IsObjectType("FontString") then
      r:SetFontObject(font)
    end
  end
  self:ApplyPreparedInterior()
end

function addonTable.Display.ChatFrameMixin:SetFilter(func)
  if addonTable.API.RejectionFilters[self:GetID()] and addonTable.API.RejectionFilters[self:GetID()][self.tabIndex] then
    local filters = addonTable.API.RejectionFilters[self:GetID()] and addonTable.API.RejectionFilters[self:GetID()][self.tabIndex]
    local oldFunc = func
    func = function(data)
      if not oldFunc(data) then
        return false
      end
      local copy = CopyTable(data)
      for _, f in ipairs(filters) do
        if not f(copy) then
          return false
        end
      end
      return true
    end
  end
  self.ScrollingMessages:SetFilter(func)
end

function addonTable.Display.ChatFrameMixin:SetBackgroundColor(r, g, b)
  self.backgroundColor = {r = r, g = g, b = b}
end

function addonTable.Display.ChatFrameMixin:SetTabSelectedOnly(index)
  self.tabIndex = index
end

function addonTable.Display.ChatFrameMixin:SetTabSelectedAndFilter(index, func)
  self.tabIndex = index
  self.ScrollingMessages:Reset()

  self:SetFilter(func)
end
