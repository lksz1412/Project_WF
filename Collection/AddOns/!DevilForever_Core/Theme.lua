-- Named theme tokens for appearance code.
--
-- A token set maps token names to values. The base set "devil" defines the
-- token names; a token missing from the active set falls back to "devil".
-- Values (colors {r, g, b, a}, texture paths, font paths, sizes) are supplied
-- by appearance code through RegisterSet; Core ships the names only, so every
-- token reads nil until a set with values is registered.
-- Set names are non-empty strings without spaces (/dfp theme takes one word).
-- Registering a set other than the base logs the base tokens it lacks; those
-- tokens read the base value.
-- Listeners are called with (newName, oldName) and never while
-- InCombatLockdown() is true: a switch, a replacement of the active set (or
-- of the base set, whose values fill the active one), and the restore of the
-- saved set at login are held until PLAYER_REGEN_ENABLED.

local _, Core = ...

local type, pairs, ipairs, sort = type, pairs, ipairs, table.sort

local Theme = {}
Core.Theme = Theme

Theme.BASE_SET = "devil"
Theme.version = 0
-- Built-in sets no longer offered (the release leaves their files out): a saved one is replaced by
-- the base set at login, saved once and logged once.
Theme.RETIRED = {devil2 = true}

local LABEL_INDEX = GetLocale and GetLocale() == "koKR" and 2 or 3
local CHOICES = {
  {"devil", "데빌", "Devil"}, {"alliance", "얼라", "Alliance"}, {"horde", "호드", "Horde"},
  {"human", "인간", "Human"}, {"dwarf", "드워프", "Dwarf"}, {"gnome", "노움", "Gnome"},
  {"nightelf", "나이트 엘프", "Night Elf"}, {"orc", "오크", "Orc"}, {"tauren", "타우렌", "Tauren"},
  {"undead", "언데드", "Undead"},
  {"skyborne", "스카이본(얼라)", "Skyborne (Alliance)"}, {"skyborne-horde", "스카이본(호드)", "Skyborne (Horde)"},
  {"troll", "트롤", "Troll"}, {"clear", "투명", "Clear"},
}

-- Token names of the base set. Kinds: color = {r, g, b, a} (0..1),
-- texture = file path, font = file path, size/number = number.
Theme.TOKENS = {
  ["color.panel.background"] = "color",
  ["color.panel.border"] = "color",
  ["color.divider"] = "color",
  ["color.accent"] = "color",
  ["color.text.normal"] = "color",
  ["color.text.highlight"] = "color",
  ["color.text.disabled"] = "color",
  ["texture.panel"] = "texture",
  ["texture.divider"] = "texture",
  ["texture.ornament.left"] = "texture",
  ["texture.ornament.right"] = "texture",
  ["texture.statusbar"] = "texture",
  ["font.normal"] = "font",
  ["font.header"] = "font",
  ["font.number"] = "font",
  ["font.size.small"] = "size",
  ["font.size.normal"] = "size",
  ["font.size.header"] = "size",
  ["border.size"] = "size",
  ["spacing.default"] = "number",
}

local sets = {[Theme.BASE_SET] = {}}
local activeName = Theme.BASE_SET
local pendingName
local pendingNotify = false
local listeners = Core.NewCallbackList()

local function validValue(kind, value)
  if kind == "color" then
    if type(value) ~= "table" then return false end
    for i = 1, 3 do
      local c = value[i]
      if type(c) ~= "number" or c < 0 or c > 1 then return false end
    end
    local a = value[4]
    return a == nil or (type(a) == "number" and a >= 0 and a <= 1)
  elseif kind == "texture" or kind == "font" then
    return type(value) == "string" and value ~= ""
  end
  return type(value) == "number"
end

-- Registers or replaces token set `name` with `values` ({[token] = value}).
-- Unknown token names and values of the wrong kind are dropped and logged.
-- Returns the number of tokens kept (0 and logged for a bad name or values).
-- Replacing the active set or the base set notifies listeners with
-- (activeName, activeName), after combat when in combat.
function Theme:RegisterSet(name, values)
  if type(name) ~= "string" or name == "" or name:find("%s") or type(values) ~= "table" then
    Core:Log("error", "Theme", "RegisterSet needs a name without spaces and a table of values")
    return 0
  end
  local set, kept = {}, 0
  for token, value in pairs(values) do
    local kind = Theme.TOKENS[token]
    if not kind then
      Core:Log("skip", "Theme:" .. name, "unknown token " .. tostring(token))
    elseif not validValue(kind, value) then
      Core:Log("skip", "Theme:" .. name, "value of " .. token .. " is not a " .. kind)
    else
      set[token] = Core.CopyTable(value)
      kept = kept + 1
    end
  end
  sets[name] = set
  Theme.version = Theme.version + 1
  if name ~= Theme.BASE_SET then
    local missing = {}
    for _, token in ipairs(Theme:ListTokens()) do
      if set[token] == nil then missing[#missing + 1] = token end
    end
    if #missing > 0 then
      Core:Log("info", "Theme:" .. name, #missing .. " tokens not set, base set values used: "
        .. table.concat(missing, ", "))
    end
  end
  if name == activeName or name == Theme.BASE_SET then
    if Core.InCombat() then
      pendingNotify = true
    else
      listeners:Fire(activeName, activeName)
    end
  end
  return kept
end

-- Value of `token` in the active set, else in the base set; nil when unset.
-- Theme.version changes whenever a set is registered or the active set switches.
-- Table values are returned as copies.
function Theme:Get(token)
  local value = sets[activeName] and sets[activeName][token]
  if value == nil then value = sets[Theme.BASE_SET][token] end
  return Core.CopyTable(value)
end

-- Value of `token` in set `name` only (no fallback).
function Theme:GetFromSet(name, token)
  local set = sets[name]
  return set and Core.CopyTable(set[token]) or nil
end

function Theme:GetSet()
  return activeName, pendingName
end

function Theme:ListSets()
  local names = {}
  for name in pairs(sets) do names[#names + 1] = name end
  sort(names)
  return names
end

function Theme:GetChoiceName(number)
  if type(number) ~= "number" or number % 1 ~= 0 then return nil end
  local choice = CHOICES[number + 1]
  return choice and choice[1] or nil
end

function Theme:GetDisplayName(name)
  for _, choice in ipairs(CHOICES) do
    if choice[1] == name then return choice[LABEL_INDEX] end
  end
  return name
end

function Theme:ListChoices()
  local out = {}
  for index, choice in ipairs(CHOICES) do
    if sets[choice[1]] then out[#out + 1] = {number=index - 1, name=choice[1], label=choice[LABEL_INDEX]} end
  end
  return out
end

function Theme:Cycle(direction)
  if direction ~= -1 and direction ~= 1 then return false, "direction must be -1 or 1" end
  if Core.InCombat() then return false, "combat" end
  local choices = self:ListChoices()
  if #choices == 0 then return false, "no choices" end
  local index = direction < 0 and 1 or 0
  for i, choice in ipairs(choices) do if choice.name == activeName then index = i; break end end
  local nextIndex = (index - 1 + direction) % #choices + 1
  return self:SetActiveSet(choices[nextIndex].name)
end

function Theme:ListTokens()
  local names = {}
  for name in pairs(Theme.TOKENS) do names[#names + 1] = name end
  sort(names)
  return names
end

-- Every change of the active set goes through here (SetActiveSet, the end of
-- combat, the login restore): version, saved choice, listeners.
local function switch(name)
  local old = activeName
  activeName = name
  Theme.version = Theme.version + 1
  pendingName = nil
  pendingNotify = false
  if Core.ready then Core:DBTable("theme").active = name end
  if old ~= name then listeners:Fire(name, old) end
end

-- Makes `name` the active set and saves the choice in
-- DevilForever_CoreDB.theme.active. Returns true, "applied" | "queued" |
-- "unchanged", or false, reason. In combat the switch (and the save) waits for
-- PLAYER_REGEN_ENABLED; a later call replaces a waiting one.
function Theme:SetActiveSet(name)
  if not sets[name] then return false, "unknown set" end
  if Core.InCombat() then
    pendingName = name
    return true, "queued"
  end
  if name == activeName then
    pendingName = nil
    if Core.ready then Core:DBTable("theme").active = name end
    return true, "unchanged"
  end
  switch(name)
  return true, "applied"
end

-- fn(newName, oldName); one function per owner.
function Theme:RegisterCallback(owner, fn) return listeners:Register(owner, fn) end
function Theme:UnregisterCallback(owner) return listeners:Unregister(owner) end

Core:On("PLAYER_REGEN_ENABLED", function()
  local name = pendingName
  pendingName = nil
  if name and sets[name] then
    if name ~= activeName then return switch(name) end
    if Core.ready then Core:DBTable("theme").active = name end
  end
  if pendingNotify then
    pendingNotify = false
    listeners:Fire(activeName, activeName)
  end
end)

-- The saved active set is restored at PLAYER_LOGIN, after every addon file
-- (and so every RegisterSet call made at load time) has run. A saved name that
-- no addon registered leaves the base set active; a saved retired set is
-- replaced by the base set in the saved choice too.
Core:On("PLAYER_LOGIN", function()
  local saved = Core.ready and Core:DBTable("theme").active
  if type(saved) ~= "string" or saved == activeName then return end
  if Theme.RETIRED[saved] and not sets[saved] then
    Core:DBTable("theme").active = Theme.BASE_SET
    Core:Log("info", "Theme", "saved set " .. saved .. " is retired; base set " .. Theme.BASE_SET .. " saved")
    return
  end
  if not sets[saved] then
    Core:Log("skip", "Theme", "saved set " .. saved .. " is not registered; base set kept")
    return
  end
  if Core.InCombat() then
    pendingName = pendingName or saved
    return
  end
  switch(saved)
end)
