-- Two prepared physical-pixel surfaces; edited layouts retain the individual shell.
-- A theme that ships every HUD part for the active preset is built from those parts instead.
local Core = DevilForever_Core
local Composition = {}
DevilForever_Composition = Composition

local families = {devil = true, horde = true, alliance = true}
local presets = {fhd = true, qhd = true, uhd = true}

-- Calibrated inner shadow lips in the shipped 2048 x 256 top textures.
local lips = {
  alliance = {fhd = {78, 1965, 151, 215}, qhd = {201, 1842, 150, 213}, uhd = {247, 1795.25, 150, 216}},
  devil = {fhd = {80, 1964, 149, 215}, qhd = {203, 1842, 148, 214}, uhd = {248.75, 1795, 148, 216}},
  dwarf = {fhd = {122, 1913, 156, 231}, qhd = {240, 1798, 155, 229}, uhd = {282, 1753, 156, 232}},
  gnome = {fhd = {76, 1968, 150, 231}, qhd = {200, 1846, 149, 231}, uhd = {246.25, 1798, 149, 232}},
  horde = {fhd = {91, 1949.75, 160, 221}, qhd = {213, 1829, 159, 220}, uhd = {257.75, 1783, 160, 221}},
  human = {fhd = {84.5, 1958, 154, 235}, qhd = {207, 1837, 152, 236}, uhd = {252.5, 1790.75, 152, 237}},
  nightelf = {fhd = {190, 1869.0, 157, 232}, qhd = {300.25, 1759, 156, 230}, uhd = {335.25, 1723.0, 157, 231}},
  orc = {fhd = {140, 1890, 156, 241}, qhd = {256.75, 1779, 155, 241}, uhd = {298, 1735, 155, 242}},
  skyborne = {fhd = {83, 1956, 149, 239}, qhd = {206, 1835, 148, 240}, uhd = {252, 1787.5, 147, 241}},
  ["skyborne-horde"] = {fhd = {137, 1829.25, 148, 235}, qhd = {254, 1724.75, 147, 235}, uhd = {294.75, 1689.5, 147, 236}},
  tauren = {fhd = {136, 1897, 154, 229}, qhd = {253, 1784, 153, 228}, uhd = {293, 1739, 153, 230}},
  undead = {fhd = {75.25, 1970, 149, 237}, qhd = {198, 1856.0, 148, 236}, uhd = {245, 1802.0, 148, 238}},
}

local covered = {"chat1", "chat2", "chat3", "action", "minimap", "ribbon", "upper", "aux",
  "ornamentLeft", "ornamentRight", "status", "seam1", "seam2", "seam3", "seam4"}
Composition.covered = covered

-- A. HUD parts -------------------------------------------------------------
-- One texel is one physical pixel of the preset. Sizes in pixels: band and deck = heights of the
-- two surfaces, cap = end cap width, fill = repeat length of a fill strip, joint = width of the
-- piece over a panel boundary, rivet = rivet side, crest = crest side, border = thickness of the
-- bar surround, edge = repeat length of a surround edge, gap = space between a bar and its surround,
-- backing = repeat length of a pane backing on both axes.
local PART_SIZES = {
  fhd = {band = 124, deck = 214, cap = 48, fill = 256, joint = 16, rivet = 8, crest = 128, border = 6, edge = 64, gap = 2,
    backing = 256},
  qhd = {band = 144, deck = 248, cap = 64, fill = 256, joint = 20, rivet = 10, crest = 160, border = 8, edge = 64, gap = 2,
    backing = 256},
  uhd = {band = 204, deck = 332, cap = 96, fill = 256, joint = 32, rivet = 16, crest = 224, border = 12, edge = 64, gap = 2,
    backing = 256},
}

-- Part name -> {width size key, height size key, repeat axis or nil}.
local PART_SHAPES = {
  band_cap_left = {"cap", "band"}, band_cap_right = {"cap", "band"}, band_fill = {"fill", "band", "x"},
  deck_cap_left = {"cap", "deck"}, deck_cap_right = {"cap", "deck"}, deck_fill = {"fill", "deck", "x"},
  deck_joint = {"joint", "deck"}, rivet = {"rivet", "rivet"}, deck_crest = {"crest", "crest"},
  surround_corner_tl = {"border", "border"}, surround_corner_tr = {"border", "border"},
  surround_corner_bl = {"border", "border"}, surround_corner_br = {"border", "border"},
  surround_edge_top = {"edge", "border", "x"}, surround_edge_bottom = {"edge", "border", "x"},
  surround_edge_left = {"border", "edge", "y"}, surround_edge_right = {"border", "edge", "y"},
  pane_backing = {"backing", "backing", "xy"}, pane_backing_minimap = {"backing", "backing", "xy"},
  pane_backing_aux = {"backing", "backing", "xy"},
}
local REQUIRED_PARTS = {"band_cap_left", "band_cap_right", "band_fill", "deck_cap_left", "deck_cap_right",
  "deck_fill", "deck_joint", "rivet", "surround_corner_tl", "surround_corner_tr", "surround_corner_bl",
  "surround_corner_br", "surround_edge_top", "surround_edge_bottom", "surround_edge_left", "surround_edge_right"}
local OPTIONAL_PARTS = {"deck_crest", "pane_backing", "pane_backing_minimap", "pane_backing_aux"}
-- Pane backing part -> the appearance panels it lies under.
local PANE_BACKINGS = {
  {part = "pane_backing", panels = {"chat1", "chat2", "chat3"}},
  {part = "pane_backing_minimap", panels = {"minimap"}},
  {part = "pane_backing_aux", panels = {"aux"}},
}

-- Optional per-theme extensions; a theme without an entry draws exactly as without this table.
-- parts = optional part names the theme ships besides its standard set, surround = thickness of the
-- bar surround per preset (pixels; replaces border for the surround parts and their margin only),
-- textInset = distance of the chat text from the panel edge per preset (pixels; replaces border there),
-- edge = repeat length of the surround edge parts per preset (pixels; replaces edge for them only; a run
-- shorter than one repeat is cut through the texture coordinates, never stretched),
-- backingInset = distance of a pane backing from its panel edge per panel key (pixels, every preset;
-- replaces border for that panel's backing only),
-- rivets = false leaves out the rivets on the panel joints (the rivet part still ships).
local THEME_EXTENSIONS = {
  alliance = {parts = {"pane_backing"}, surround = {fhd = 14, qhd = 19, uhd = 28},
    textInset = {fhd = 10, qhd = 14, uhd = 20}, edge = {fhd = 512, qhd = 512, uhd = 512}},
  tauren = {rivets = false},
}

local PARTS_SHIPPED = {}
local PART_THEMES = {"devil", "alliance", "horde", "human", "dwarf", "gnome", "nightelf", "orc",
  "tauren", "undead", "skyborne", "skyborne-horde", "devil2"}
for _, theme in ipairs(PART_THEMES) do
  PARTS_SHIPPED[theme] = {}
  local extension = THEME_EXTENSIONS[theme]
  for preset in pairs(PART_SIZES) do
    local names = {}
    for _, name in ipairs(REQUIRED_PARTS) do names[#names + 1] = name end
    if theme ~= "devil" and theme ~= "devil2" then names[#names + 1] = "deck_crest" end
    for _, name in ipairs(extension and extension.parts or {}) do names[#names + 1] = name end
    PARTS_SHIPPED[theme][preset] = names
  end
end

-- Frames whose layout drives the surround and the Dominos methods after which it is re-measured.
local SURROUND_BARS = {"DominosFrame1", "DominosFrame2", "DominosFrame3"}
-- SavePosition ends every user move (drag stick to frame/grid/edge or free, keyboard nudge).
local BAR_METHODS = {"Layout", "RestorePosition", "SavePosition", "SetFrameScale", "UpdateDisplayLayer",
  "UpdateDisplayLevel", "ShowFrame", "HideFrame"}
local STRATA = {"BACKGROUND", "LOW", "MEDIUM", "HIGH", "DIALOG", "FULLSCREEN", "FULLSCREEN_DIALOG", "TOOLTIP"}
local MAX_LEVEL = 10000

local function powerOfTwo(n)
  local value = 1
  while value < n do value = value * 2 end
  return value
end

-- Thickness of a theme's bar surround in a preset: its surround extension, else the section border.
local function surroundBorder(theme, preset)
  local extension = theme and THEME_EXTENSIONS[theme]
  local value = extension and extension.surround and extension.surround[preset]
  if type(value) == "number" and value > 0 then return value end
  return PART_SIZES[preset] and PART_SIZES[preset].border
end

-- Repeat length of a theme's surround edges in a preset: its edge extension, else the preset edge.
local function surroundEdge(theme, preset)
  local extension = theme and THEME_EXTENSIONS[theme]
  local value = extension and extension.edge and extension.edge[preset]
  if type(value) == "number" and value > 0 then return value end
  return PART_SIZES[preset] and PART_SIZES[preset].edge
end

-- Distance of a theme's pane backing from the edge of panel `key`: its backingInset extension, else `border`.
local function backingInset(theme, key, border)
  local extension = theme and THEME_EXTENSIONS[theme]
  local value = extension and extension.backingInset and extension.backingInset[key]
  if type(value) == "number" and value >= 0 then return value end
  return border
end

-- Chat text inset of a theme in a preset (pixels from the panel edge), or nil for the section border.
local function textInset(theme, preset)
  local extension = theme and THEME_EXTENSIONS[theme]
  local value = extension and extension.textInset and extension.textInset[preset]
  if type(value) == "number" and value >= 0 then return value end
end

-- Drawn size, power-of-two canvas (the drawing sits at its top-left) and repeat axis of a part; with a
-- theme, the surround parts take that theme's surround thickness and edge repeat length.
local function partSize(preset, name, theme)
  local sizes, shape = PART_SIZES[preset], PART_SHAPES[name]
  if not sizes or not shape then return end
  local width, height = sizes[shape[1]], sizes[shape[2]]
  if theme and name:sub(1, 9) == "surround_" then
    local border, edge = surroundBorder(theme, preset), surroundEdge(theme, preset)
    if shape[1] == "border" then width = border elseif shape[1] == "edge" then width = edge end
    if shape[2] == "border" then height = border elseif shape[2] == "edge" then height = edge end
  end
  return {width = width, height = height, canvasWidth = powerOfTwo(width), canvasHeight = powerOfTwo(height),
    tile = shape[3]}
end

local function partPath(theme, preset, name)
  return "Interface\\AddOns\\DevilForever_Appearance\\Themes\\" .. theme .. "\\Parts\\" .. preset .. "\\" .. name .. ".tga"
end

Composition.parts = {sizes = PART_SIZES, shapes = PART_SHAPES, required = REQUIRED_PARTS, optional = OPTIONAL_PARTS,
  shipped = PARTS_SHIPPED, bars = SURROUND_BARS, backings = PANE_BACKINGS, extensions = THEME_EXTENSIONS,
  Size = partSize, Path = partPath, SurroundBorder = surroundBorder, SurroundEdge = surroundEdge,
  TextInset = textInset, BackingInset = backingInset}

-- B. Layout geometry -------------------------------------------------------

-- A crest entry of family "devil" (no crest texture) is a devil variant: devil tokens and surfaces.
function Composition:GetFamily(name)
  if families[name] then return name end
  local crest = DevilForever_ChatCrests and DevilForever_ChatCrests[name]
  if type(crest) == "table" and families[crest.family] then return crest.family end
end

function Composition:RegisterCrestThemes()
  for id, crest in pairs(DevilForever_ChatCrests or {}) do
    if type(id) == "string" and not families[id] and type(crest) == "table"
        and ((type(crest.texture) == "string" and crest.texture ~= ""
          and (crest.family == "horde" or crest.family == "alliance")) or crest.family == "devil") then
      local values = {}
      for _, token in ipairs(Core.Theme:ListTokens()) do values[token] = Core.Theme:GetFromSet(crest.family, token) end
      Core.Theme:RegisterSet(id, values)
    end
  end
end

function Composition:Create(root)
  if self.frame then return end
  local frame = CreateFrame("Frame", "DevilForever_CompositionFrame", root)
  frame:SetFrameStrata("BACKGROUND")
  frame:SetFrameLevel(0)
  frame:EnableMouse(false)
  frame:EnableKeyboard(false)
  frame:SetAllPoints(root)
  self.frame = frame
  self.top = frame:CreateTexture(nil, "BACKGROUND")
  self.topPieces = {self.top}
  for index = 2, 9 do self.topPieces[index] = frame:CreateTexture(nil, "BACKGROUND") end
  self.deck = frame:CreateTexture(nil, "BACKGROUND")
end

local function known(path)
  return not (C_UIFileAsset and C_UIFileAsset.IsKnownFile) or C_UIFileAsset.IsKnownFile(path)
end

local function anchoredToRoot(item)
  return item.position and item.size and item.position.point == "TOPLEFT" and item.position.relativePoint == "TOPLEFT"
    and item.position.relativeTo == "DevilForever_AppearanceRoot"
end

-- Surface bounds of the unedited layout in root pixels (y grows downwards), or nil.
local function readBounds()
  local preset = Core.Presets:GetActive()
  if not presets[preset] then return end
  local active = Core.Theme:GetSet()
  local family = Composition:GetFamily(active)
  if not family then return end
  for _, key in ipairs(covered) do
    local edit = Core.Edit:GetEdits("appearance." .. key)
    if edit.position or edit.size or edit.color then return end
  end
  local aux, chat, right, status, upper = Core.Edit:Get("appearance.aux"), Core.Edit:Get("appearance.chat1"),
    Core.Edit:Get("appearance.chat3"), Core.Edit:Get("appearance.status"), Core.Edit:Get("appearance.upper")
  for _, item in ipairs({aux, chat, right, status, upper}) do
    if not anchoredToRoot(item) then return end
  end
  local top = -aux.position.y - math.floor(aux.size.height / 4)
  local split = -chat.position.y
  local bottom = -status.position.y + status.size.height
  local width = right.position.x + right.size.width
  if width <= 0 or split <= top or bottom <= split then return end
  local x, y, wide, tall = upper.position.x, -upper.position.y, upper.size.width, upper.size.height
  if x <= 0 or wide <= 4 * tall or tall <= 0 or x + wide >= width
      or y <= top or y + tall >= split then return end
  return {preset = preset, active = active, family = family, top = top, split = split, bottom = bottom,
    statusTop = -status.position.y, width = width, upper = {x = x, y = y, width = wide, height = tall}}
end

-- C. Prepared surfaces -----------------------------------------------------

function Composition:GetPlan()
  local bounds = readBounds()
  if not bounds then return end
  local preset, active, family = bounds.preset, bounds.active, bounds.family
  local top, split, bottom, width = bounds.top, bounds.split, bounds.bottom, bounds.width
  -- Surfaces of the active theme only: devil ships <preset>_deck.tga; every other
  -- theme ships <preset>_deck_reviewed.tga and no _deck.tga (release build rule).
  -- A surface the client does not know leaves the individual shell (no plan).
  local path = "Interface\\AddOns\\DevilForever_Appearance\\Themes\\" .. family .. "\\Composition\\" .. preset
  local crest = DevilForever_ChatCrests and DevilForever_ChatCrests[active]
  if not families[active] then
    if type(crest) ~= "table" or type(crest.composition) ~= "string" then return end
    path = crest.composition .. preset
  end
  -- A devil variant reads the devil surfaces, so it takes the devil deck, lips and slicing.
  local look = family == "devil" and "devil" or active
  local reviewed = look ~= "devil"
  local deck = path .. (reviewed and "_deck_reviewed.tga" or "_deck.tga")
  if not known(path .. "_top.tga") or not known(deck) then return end
  local x, y, wide, tall = bounds.upper.x, bounds.upper.y, bounds.upper.width, bounds.upper.height
  local xs, ys = {0, x, x + wide, width}, {top, y, y + tall, split}
  local lip = lips[look] and lips[look][preset]
  if not lip then return end
  local us = {0, lip[1] / 2048, lip[2] / 2048, 1}
  local vs = {0, lip[3] / 256, lip[4] / 256, 1}
  local pieces = {}
  for row = 1, 3 do
    for column = 1, 3 do
      local u1, u2 = us[column], us[column + 1]
      if families[look] and column == 2 then u1 = 0.5 end
      pieces[#pieces + 1] = {x = xs[column], y = ys[row], width = xs[column + 1] - xs[column],
        height = ys[row + 1] - ys[row], coords = {u1, u2, vs[row], vs[row + 1]}}
    end
  end
  return {top = {x = 0, y = top, width = width, height = split - top, texture = path .. "_top.tga", pieces = pieces},
    deck = {x = 0, y = split, width = width, height = bottom - split, texture = deck},
    reviewed = reviewed, active = active}
end

local function paintSurfaces(self, root, plan)
  for _, key in ipairs({"top", "deck"}) do
    local values, texture = plan[key], self[key]
    for index, piece in ipairs(values.pieces or {values}) do
      local target = key == "top" and self.topPieces[index] or texture
      target:ClearAllPoints()
      target:SetPoint("TOPLEFT", root, "TOPLEFT", piece.x, -piece.y)
      target:SetSize(piece.width, piece.height)
      target:SetTexCoord(unpack(piece.coords or {0, 1, 0, 1}))
      if target:SetTexture(values.texture) == false then return false end
      target:SetVertexColor(1, 1, 1, 1)
      target:Show()
    end
  end
  return true
end

-- D. Part placement --------------------------------------------------------
-- A placement draws the top-left width x height texels of a part's canvas at x, y (root pixels),
-- so every placement keeps one texel per pixel on both axes.

local function place(list, theme, preset, name, x, y, width, height, layer, sublevel)
  local size = partSize(preset, name, theme)
  list[#list + 1] = {part = name, path = partPath(theme, preset, name), x = x, y = y, width = width, height = height,
    coords = {0, width / size.canvasWidth, 0, height / size.canvasHeight}, layer = layer, sublevel = sublevel}
end

-- Repeats a strip part along its axis over length pixels; the last copy is cut, never scaled.
local function tile(list, theme, preset, name, x, y, length, layer, sublevel)
  local size = partSize(preset, name, theme)
  local step = size.tile == "x" and size.width or size.height
  local done = 0
  while done < length do
    local piece = math.min(step, length - done)
    if size.tile == "x" then
      place(list, theme, preset, name, x + done, y, piece, size.height, layer, sublevel)
    else
      place(list, theme, preset, name, x, y + done, size.width, piece, layer, sublevel)
    end
    done = done + piece
  end
end

-- Covers a rectangle with a part repeating on both axes; the last row and column are cut, never scaled.
local function tileArea(list, theme, preset, name, x, y, width, height, layer, sublevel)
  local size = partSize(preset, name, theme)
  local row = 0
  while row < height do
    local tall = math.min(size.height, height - row)
    local column = 0
    while column < width do
      local wide = math.min(size.width, width - column)
      place(list, theme, preset, name, x + column, y + row, wide, tall, layer, sublevel)
      column = column + wide
    end
    row = row + tall
  end
end

local function round(value)
  return math.floor(value + 0.5)
end

-- Deck panels in screen order, or nil when one is missing or anchored elsewhere.
local function readPanels()
  local panels = {}
  for _, key in ipairs({"chat1", "chat2", "action", "minimap", "chat3"}) do
    local item = Core.Edit:Get("appearance." .. key)
    if not anchoredToRoot(item) then return end
    panels[#panels + 1] = {key = key, left = item.position.x, right = item.position.x + item.size.width,
      bottom = -item.position.y + item.size.height}
  end
  table.sort(panels, function(a, b) return a.left < b.left end)
  return panels
end

-- Inner rectangle of an appearance panel (its rectangle one section border in from every side), or nil.
local function paneInner(key, border)
  local item = Core.Edit:Get("appearance." .. key)
  if not anchoredToRoot(item) then return end
  local width, height = item.size.width - 2 * border, item.size.height - 2 * border
  if width <= 0 or height <= 0 then return end
  return {x = item.position.x + border, y = -item.position.y + border, width = width, height = height}
end

-- Ornament list entries (DevilForever_OrnamentsData) lie on the composition frame just over its parts
-- (BACKGROUND strata, under the surround, the bars and the chat windows). Entries with layer ORNAMENT_JOIN
-- (shoulder joins) or ORNAMENT_ABOVE are shown only while the surround is the preset's default box
-- (DevilForever_OrnamentsData.surround, grown by the theme's extra surround thickness); ORNAMENT_ABOVE
-- entries, and joins of a theme with a thicker surround, lie one level over the surround instead.
local ORNAMENT_ABOVE, ORNAMENT_JOIN = "above_surround", "join"
local ORNAMENT_ROOT = "Interface\\AddOns\\DevilForever_Appearance\\"

local loggedErrors = {}
-- Logs an ornament error once per distinct message; the ornaments are left out and the parts stay.
local function logOrnamentError(message)
  message = tostring(message)
  if loggedErrors[message] then return end
  loggedErrors[message] = true
  if type(Core) == "table" and type(Core.Log) == "function" then Core:Log("skip", "Composition", "ornaments: " .. message) end
end

local function positive(value)
  return type(value) == "number" and value > 0
end

-- An entry the code can place: a file, a drawing inside a power-of-two canvas and a numeric offset.
local function validOrnament(entry)
  local offset, canvas = entry.offset, entry.canvas
  return type(entry.file) == "string" and positive(entry.width) and positive(entry.height)
    and type(offset) == "table" and type(offset[1]) == "number" and type(offset[2]) == "number"
    and type(canvas) == "table" and positive(canvas[1]) and positive(canvas[2])
    and entry.width <= canvas[1] and entry.height <= canvas[2]
    and (entry.sublevel == nil or (type(entry.sublevel) == "number" and entry.sublevel >= -8 and entry.sublevel <= 7))
end

-- Root pixel point an ornament anchor names: the screen ends at the deck top, a panel joint at the deck
-- top (dividerN_top) or at the status strip top (dividerN_foot); nil for an unknown anchor.
local function ornamentBase(anchor, bounds, joints)
  if anchor == "end_left" then return 0, bounds.split end
  if anchor == "end_right" then return bounds.width, bounds.split end
  local index, edge = tostring(anchor):match("^divider([1-4])_(%a+)$")
  local x = index and joints[tonumber(index)]
  if not x or (edge ~= "top" and edge ~= "foot") then return end
  return x, edge == "foot" and bounds.statusTop or bounds.split
end

-- Ornament placements of a theme and preset; an invalid entry, an unknown anchor or a file the client does
-- not know is left out. The drawing is the top-left width x height texels of the entry's canvas.
local function ornamentPlacements(theme, preset, bounds, joints)
  local data = DevilForever_OrnamentsData
  local themes = type(data) == "table" and data.themes
  local entries = type(themes) == "table" and type(themes[theme]) == "table" and themes[theme][preset]
  local list = {}
  local thicker = PART_SIZES[preset] and surroundBorder(theme, preset) > PART_SIZES[preset].border
  for _, entry in ipairs(type(entries) == "table" and entries or {}) do
    local x, y
    if type(entry) == "table" and validOrnament(entry) then x, y = ornamentBase(entry.anchor, bounds, joints) end
    local path = x and ORNAMENT_ROOT .. entry.file
    if path and known(path) then
      list[#list + 1] = {path = path, x = math.floor(x + entry.offset[1]), y = math.floor(y + entry.offset[2]),
        width = entry.width, height = entry.height,
        coords = {0, entry.width / entry.canvas[1], 0, entry.height / entry.canvas[2]},
        layer = "OVERLAY", sublevel = entry.sublevel or 0,
        gated = entry.layer == ORNAMENT_ABOVE or entry.layer == ORNAMENT_JOIN,
        above = entry.layer == ORNAMENT_ABOVE or (entry.layer == ORNAMENT_JOIN and thicker)}
    end
  end
  return list
end

-- Whether the surround plan is one ring on the preset's default box (within one pixel), grown outwards
-- by the theme's surround thickness beyond the section border.
local function defaultSurround(plan, theme, preset)
  local data = DevilForever_OrnamentsData
  local box = type(data) == "table" and type(data.surround) == "table" and data.surround[preset]
  if not plan or #plan.groups ~= 1 or type(box) ~= "table" or not PART_SIZES[preset] then return false end
  local grow = surroundBorder(theme, preset) - PART_SIZES[preset].border
  local outer = plan.groups[1].outer
  local want = {box[1] - grow, box[2] - grow, box[3] + grow, box[4] + grow}
  for index, value in ipairs({outer.x1, outer.y1, outer.x2, outer.y2}) do
    if type(want[index]) ~= "number" or math.abs(value - want[index]) > 1 then return false end
  end
  return true
end

-- Whole frame images (DevilForever_WholeFrames, WholeFrames.lua): per theme and preset one image of every part the
-- frame draws except the rivets and the crest, cut into pieces that are each the top-left width x height of a
-- power-of-two canvas. The pieces replace those parts only while today's plan has the bounds and the replaced
-- placements (count, signature) the image was assembled from and the client knows every piece; else the parts stay.
-- An entry may also have ring = {rect = {x1, y1, x2, y2}, pieces = {...}}: a separate image of the bar surround for
-- that outer rectangle, drawn on the surround frame in place of the surround parts on every PaintSurround whose
-- surround is one ring with exactly that rectangle; otherwise (or with malformed ring data) the surround parts stay.
local WHOLE_ROOT = "Interface\\AddOns\\DevilForever_Appearance\\"
local WHOLE_KEPT = {rivet = true, deck_crest = true}

local function wholeSignature(list)
  local count, signature = 0, 0
  for _, placement in ipairs(list) do
    if not WHOLE_KEPT[placement.part] then
      count = count + 1
      for _, value in ipairs({placement.x, placement.y, placement.width, placement.height}) do
        signature = (signature * 31 + value) % 1000000007
      end
    end
  end
  return count, signature
end

-- Placements of a manifest piece list on one draw layer, or nil when a piece is malformed or unknown to the client.
local function wholePieces(pieces, part, layer)
  if type(pieces) ~= "table" or #pieces == 0 then return end
  local list = {}
  for _, piece in ipairs(pieces) do
    local canvas = type(piece) == "table" and piece.canvas
    if type(canvas) ~= "table" or type(piece.file) ~= "string" or not positive(piece.width) or not positive(piece.height)
        or not positive(canvas[1]) or not positive(canvas[2]) or type(piece.x) ~= "number" or type(piece.y) ~= "number"
        or piece.width > canvas[1] or piece.height > canvas[2] or not known(WHOLE_ROOT .. piece.file) then return end
    list[#list + 1] = {part = part, path = WHOLE_ROOT .. piece.file, x = piece.x, y = piece.y, width = piece.width,
      height = piece.height, coords = {0, piece.width / canvas[1], 0, piece.height / canvas[2]}, layer = layer, sublevel = 0}
  end
  return list
end

-- The plan's placement list with the whole frame pieces in place of the parts they hold, and the entry's ring
-- ({rect, placements} or nil when absent or malformed); nil when the whole does not apply.
local function wholePlacements(theme, preset, bounds, list)
  local data = DevilForever_WholeFrames
  local entry = type(data) == "table" and type(data[theme]) == "table" and data[theme][preset]
  if type(entry) ~= "table" or type(entry.pieces) ~= "table" or #entry.pieces == 0 then return end
  if entry.top ~= bounds.top or entry.bottom ~= bounds.bottom or entry.width ~= bounds.width then return end
  local count, signature = wholeSignature(list)
  if entry.count ~= count or entry.signature ~= signature then return end
  local whole = wholePieces(entry.pieces, "whole", "BACKGROUND")
  if not whole then return end
  for _, placement in ipairs(list) do
    if WHOLE_KEPT[placement.part] then whole[#whole + 1] = placement end
  end
  local ring = entry.ring
  local rect = type(ring) == "table" and ring.rect
  if type(rect) ~= "table" then return whole end
  for index = 1, 4 do if type(rect[index]) ~= "number" then return whole end end
  local pieces = wholePieces(ring.pieces, "ring", "ARTWORK")
  if not pieces then return whole end
  return whole, {rect = {rect[1], rect[2], rect[3], rect[4]}, placements = pieces}
end

-- The ring image placements when the surround plan is one ring with exactly the ring's rectangle, else nil.
local function ringPlacements(plan, ring)
  if not plan or not ring or #plan.groups ~= 1 then return end
  local outer, rect = plan.groups[1].outer, ring.rect
  if outer.x1 == rect[1] and outer.y1 == rect[2] and outer.x2 == rect[3] and outer.y2 == rect[4] then
    return ring.placements
  end
end

function Composition:GetPartsPlan()
  local preset, active = Core.Presets:GetActive(), Core.Theme:GetSet()
  local listed = PARTS_SHIPPED[active] and PARTS_SHIPPED[active][preset]
  if type(listed) ~= "table" then return end
  local shipped = {}
  for _, name in ipairs(listed) do shipped[name] = true end
  for _, name in ipairs(REQUIRED_PARTS) do
    if not shipped[name] or not known(partPath(active, preset, name)) then return end
  end
  local bounds = readBounds()
  if not bounds or bounds.preset ~= preset then return end
  local sizes, panels = PART_SIZES[preset], readPanels()
  local top, split, bottom, width = bounds.top, bounds.split, bounds.bottom, bounds.width
  if not panels or split - top ~= sizes.band or bottom - split ~= sizes.deck or width <= 2 * sizes.cap then return end
  local list = {}
  tile(list, active, preset, "band_fill", sizes.cap, top, width - 2 * sizes.cap, "BACKGROUND", 1)
  place(list, active, preset, "band_cap_left", 0, top, sizes.cap, sizes.band, "BACKGROUND", 2)
  place(list, active, preset, "band_cap_right", width - sizes.cap, top, sizes.cap, sizes.band, "BACKGROUND", 2)
  tile(list, active, preset, "deck_fill", sizes.cap, split, width - 2 * sizes.cap, "BACKGROUND", 1)
  place(list, active, preset, "deck_cap_left", 0, split, sizes.cap, sizes.deck, "BACKGROUND", 2)
  place(list, active, preset, "deck_cap_right", width - sizes.cap, split, sizes.cap, sizes.deck, "BACKGROUND", 2)
  local joints = {}
  for index = 1, #panels - 1 do
    local centre = (panels[index].right + panels[index + 1].left) / 2
    joints[#joints + 1] = centre
    place(list, active, preset, "deck_joint", round(centre - sizes.joint / 2), split, sizes.joint, sizes.deck, "BORDER", 0)
  end
  local upperRivetY, lowerRivetY = split + sizes.rivet, bottom - 2 * sizes.rivet
  if active == "orc" then
    upperRivetY = round(split + (sizes.border - sizes.rivet) / 2)
    lowerRivetY = round(panels[1].bottom - (sizes.border + sizes.rivet) / 2)
  end
  local extension = THEME_EXTENSIONS[active]
  for _, centre in ipairs(extension and extension.rivets == false and {} or joints) do
    local x = round(centre - sizes.rivet / 2)
    place(list, active, preset, "rivet", x, upperRivetY, sizes.rivet, sizes.rivet, "ARTWORK", 0)
    place(list, active, preset, "rivet", x, lowerRivetY, sizes.rivet, sizes.rivet, "ARTWORK", 0)
  end
  if shipped.deck_crest and known(partPath(active, preset, "deck_crest")) then
    for _, panel in ipairs(panels) do
      if panel.key == "chat3" then
        place(list, active, preset, "deck_crest", round(panel.right - sizes.border - sizes.crest),
          round(panel.bottom - sizes.border - sizes.crest),
          sizes.crest, sizes.crest, "BORDER", 1)
      end
    end
  end
  for _, backing in ipairs(PANE_BACKINGS) do
    if shipped[backing.part] and known(partPath(active, preset, backing.part)) then
      for _, key in ipairs(backing.panels) do
        local rect = paneInner(key, backingInset(active, key, sizes.border))
        if rect then
          tileArea(list, active, preset, backing.part, rect.x, rect.y, rect.width, rect.height, "BACKGROUND", 0)
        end
      end
    end
  end
  local wholeOk, whole, ring = pcall(wholePlacements, active, preset, bounds, list)
  if wholeOk and whole then list = whole else ring = nil end
  local ok, ornaments = pcall(ornamentPlacements, active, preset, bounds, joints)
  if not ok then logOrnamentError(ornaments) end
  return {theme = active, preset = preset, placements = list, joints = joints, bounds = bounds,
    ornaments = ok and ornaments or {}, ring = ring}
end

-- Rectangle of a frame in root pixels: {x1, y1, x2, y2}, rounded to whole pixels.
local function rootRect(frame, root, crop, parent)
  local left, right, top, bottom = frame:GetLeft(), frame:GetRight(), frame:GetTop(), frame:GetBottom()
  local rootLeft, rootTop = root:GetLeft(), root:GetTop()
  local scale = frame.GetEffectiveScale and frame:GetEffectiveScale()
  if not scale and parent then scale = parent:GetEffectiveScale() end
  local rootScale = root:GetEffectiveScale()
  if not (left and right and top and bottom and rootLeft and rootTop and scale and rootScale)
      or scale <= 0 or rootScale <= 0 then return end
  crop = crop or 0
  local xInset, yInset = (right - left) * crop, (top - bottom) * crop
  local ratio = scale / rootScale
  return {x1 = round((left + xInset) * ratio - rootLeft), y1 = round(rootTop - (top - yInset) * ratio),
    x2 = round((right - xInset) * ratio - rootLeft), y2 = round(rootTop - (bottom + yInset) * ratio)}
end

local function onyxNormal(button, masque)
  local normal = masque and masque.GetNormal and masque:GetNormal(button)
  if not normal or not normal:IsShown() then return end
  -- GetTextureFilePath may answer a file ID (a number); then the path comes from GetTexture.
  local path = normal.GetTextureFilePath and normal:GetTextureFilePath()
  if type(path) ~= "string" then path = normal.GetTexture and normal:GetTexture() end
  if type(path) ~= "string" or path:lower():gsub("/", "\\"):gsub("%.tga$", "")
      ~= "interface\\addons\\masque_onyx\\textures\\base\\frame" then return end
  local u1, v1, u2, v2, u3, v3, u4, v4 = normal:GetTexCoord()
  if u1 ~= 0 or v1 ~= 0 or u2 ~= 0 or v2 ~= 1 or u3 ~= 1 or v3 ~= 0 or u4 ~= 1 or v4 ~= 1 then return end
  return normal
end

-- Onyx's 128-square Normal has eight transparent texels on each side.
local function onyxBarRect(bar, root, masque)
  if not bar.buttons then return end
  local union
  for _, button in pairs(bar.buttons) do
    if button:IsShown() then
      local normal = onyxNormal(button, masque)
      local rect = normal and rootRect(normal, root, 8 / 128, button)
      if not rect then return end
      if not union then
        union = rect
      else
        union.x1, union.y1 = math.min(union.x1, rect.x1), math.min(union.y1, rect.y1)
        union.x2, union.y2 = math.max(union.x2, rect.x2), math.max(union.y2, rect.y2)
      end
    end
  end
  return union
end

local function highestLevel(frame, depth)
  local level = frame:GetFrameLevel() or 0
  if depth > 0 and frame.GetChildren then
    for _, child in ipairs({frame:GetChildren()}) do level = math.max(level, highestLevel(child, depth - 1)) end
  end
  return level
end

local function strataRank(name)
  for index, value in ipairs(STRATA) do if value == name then return index end end
  return 0
end

-- Bars whose surrounds would touch share one surround around their union.
local function mergeRects(rects, margin)
  local groups = {}
  for _, rect in ipairs(rects) do groups[#groups + 1] = {x1 = rect.x1, y1 = rect.y1, x2 = rect.x2, y2 = rect.y2} end
  local merged = true
  while merged do
    merged = false
    for i = 1, #groups do
      for j = i + 1, #groups do
        local a, b = groups[i], groups[j]
        if a.x1 - margin <= b.x2 + margin and b.x1 - margin <= a.x2 + margin
            and a.y1 - margin <= b.y2 + margin and b.y1 - margin <= a.y2 + margin then
          a.x1, a.y1, a.x2, a.y2 = math.min(a.x1, b.x1), math.min(a.y1, b.y1), math.max(a.x2, b.x2), math.max(a.y2, b.y2)
          table.remove(groups, j)
          merged = true
          break
        end
      end
      if merged then break end
    end
  end
  table.sort(groups, function(a, b) return a.x1 < b.x1 or (a.x1 == b.x1 and a.y1 < b.y1) end)
  return groups
end

function Composition:GetSurroundPlan(root, theme, preset)
  local sizes = PART_SIZES[preset]
  if not sizes or not root then return end
  local rects, strata, level = {}, nil, 0
  local masque = LibStub and LibStub("Masque", true)
  for _, name in ipairs(SURROUND_BARS) do
    local bar = _G[name]
    local rect = bar and bar:IsShown() and onyxBarRect(bar, root, masque)
    if not rect and bar and bar:IsShown() then
      rect = rootRect(bar, root)
      if rect then
        rect.x1, rect.y1 = rect.x1 - sizes.gap, rect.y1 - sizes.gap
        rect.x2, rect.y2 = rect.x2 + sizes.gap, rect.y2 + sizes.gap
      end
    end
    if rect and rect.x2 > rect.x1 and rect.y2 > rect.y1 then
      rects[#rects + 1] = rect
      local barStrata = bar:GetFrameStrata()
      if not strata or strataRank(barStrata) > strataRank(strata) then strata = barStrata end
      level = math.max(level, highestLevel(bar, 3))
    end
  end
  if #rects == 0 then return end
  local border = surroundBorder(theme, preset)
  local margin = border
  local groups, list = mergeRects(rects, margin), {}
  for _, group in ipairs(groups) do
    local x1, y1, x2, y2 = group.x1 - margin, group.y1 - margin, group.x2 + margin, group.y2 + margin
    group.outer = {x1 = x1, y1 = y1, x2 = x2, y2 = y2}
    tile(list, theme, preset, "surround_edge_top", x1 + border, y1, x2 - x1 - 2 * border, "ARTWORK", 0)
    tile(list, theme, preset, "surround_edge_bottom", x1 + border, y2 - border, x2 - x1 - 2 * border, "ARTWORK", 0)
    tile(list, theme, preset, "surround_edge_left", x1, y1 + border, y2 - y1 - 2 * border, "ARTWORK", 0)
    tile(list, theme, preset, "surround_edge_right", x2 - border, y1 + border, y2 - y1 - 2 * border, "ARTWORK", 0)
    place(list, theme, preset, "surround_corner_tl", x1, y1, border, border, "ARTWORK", 1)
    place(list, theme, preset, "surround_corner_tr", x2 - border, y1, border, border, "ARTWORK", 1)
    place(list, theme, preset, "surround_corner_bl", x1, y2 - border, border, border, "ARTWORK", 1)
    place(list, theme, preset, "surround_corner_br", x2 - border, y2 - border, border, border, "ARTWORK", 1)
  end
  return {placements = list, groups = groups, bars = rects, strata = strata, level = math.min(level + 1, MAX_LEVEL)}
end

-- E. Part painting ---------------------------------------------------------

local function paintPlacements(pool, frame, root, placements)
  for index, placement in ipairs(placements) do
    local texture = pool[index]
    if not texture then
      texture = frame:CreateTexture(nil, placement.layer, nil, placement.sublevel)
      pool[index] = texture
    end
    texture:SetDrawLayer(placement.layer, placement.sublevel)
    texture:ClearAllPoints()
    texture:SetPoint("TOPLEFT", root, "TOPLEFT", placement.x, -placement.y)
    texture:SetSize(placement.width, placement.height)
    texture:SetTexCoord(unpack(placement.coords))
    if texture:SetTexture(placement.path) == false then return false end
    texture:SetVertexColor(1, 1, 1, 1)
    texture:Show()
  end
  for index = #placements + 1, #pool do pool[index]:Hide() end
  return true
end

local function hideTextures(pool)
  for _, texture in ipairs(pool or {}) do texture:Hide() end
end

-- Ornaments on the composition frame over its parts (gated ones in their own pool there); above-surround
-- ones on their own frame. layerOrnaments shows or hides the gated pool and the frame.
local function paintOrnaments(self, root, ornaments)
  local flat, gated, above = {}, {}, {}
  for _, ornament in ipairs(ornaments or {}) do
    if ornament.above then
      above[#above + 1] = ornament
    elseif ornament.gated then
      gated[#gated + 1] = ornament
    else
      flat[#flat + 1] = ornament
    end
  end
  if #flat > 0 or self.ornamentBelowPool then
    self.ornamentBelowPool = self.ornamentBelowPool or {}
    if not paintPlacements(self.ornamentBelowPool, self.frame, root, flat) then hideTextures(self.ornamentBelowPool) end
  end
  if #gated > 0 or self.ornamentJoinPool then
    self.ornamentJoinPool = self.ornamentJoinPool or {}
    self.ornamentJoins = #gated > 0 and paintPlacements(self.ornamentJoinPool, self.frame, root, gated) and #gated or 0
    hideTextures(self.ornamentJoinPool)
  end
  if #above > 0 and not self.ornamentFrame then
    local frame = CreateFrame("Frame", "DevilForever_CompositionOrnaments", self.frame)
    frame:EnableMouse(false)
    frame:EnableKeyboard(false)
    frame:SetAllPoints(root)
    self.ornamentFrame, self.ornamentPool = frame, {}
  end
  if not self.ornamentFrame then return end
  self.ornamentsAbove = #above > 0 and paintPlacements(self.ornamentPool, self.ornamentFrame, root, above)
  if not self.ornamentsAbove then hideTextures(self.ornamentPool) end
  self.ornamentFrame:Hide()
end

-- Gated ornaments: shown while the surround is the default box, else hidden; above-surround ones one level
-- over the surround.
local function layerOrnaments(self, plan, theme, preset)
  local frame, joins = self.ornamentFrame, self.ornamentJoins or 0
  if not frame and joins == 0 then return end
  local shown = defaultSurround(plan, theme, preset)
  for index = 1, joins do
    if shown then self.ornamentJoinPool[index]:Show() else self.ornamentJoinPool[index]:Hide() end
  end
  if not frame then return end
  if not (self.ornamentsAbove and shown) then frame:Hide(); return end
  frame:SetFrameStrata(plan.strata)
  frame:SetFrameLevel(math.min(plan.level + 1, MAX_LEVEL))
  frame:Show()
end

local function hideParts(self)
  for _, texture in ipairs(self.partPool or {}) do texture:Hide() end
  hideTextures(self.ornamentBelowPool)
  hideTextures(self.ornamentJoinPool)
  self.ornamentJoins = 0
  if self.ornamentFrame then self.ornamentFrame:Hide() end
  if self.surround then self.surround:Hide() end
  self.partsPlan = nil
  self.partsShown = false
end

function Composition:PaintSurround()
  local parts, root = self.partsPlan, self.root
  if not parts or not self.partsShown then return end
  local plan = self:GetSurroundPlan(root, parts.theme, parts.preset)
  if not self.surround then
    local surround = CreateFrame("Frame", "DevilForever_CompositionSurround", self.frame)
    surround:EnableMouse(false)
    surround:EnableKeyboard(false)
    surround:SetAllPoints(root)
    self.surround, self.surroundPool = surround, {}
  end
  self.surroundPlan = plan
  layerOrnaments(self, plan, parts.theme, parts.preset)
  if not plan then self.surround:Hide(); return end
  self.surround:SetFrameStrata(plan.strata)
  self.surround:SetFrameLevel(plan.level)
  local ring = ringPlacements(plan, parts.ring)
  if not (ring and paintPlacements(self.surroundPool, self.surround, root, ring))
      and not paintPlacements(self.surroundPool, self.surround, root, plan.placements) then self.surround:Hide(); return end
  self.surround:Show()
end

local function queueSurround(self)
  if self.surroundPending then return end
  self.surroundPending = true
  C_Timer.After(0, function()
    self.surroundPending = nil
    self:PaintSurround()
  end)
end

-- Re-measures the surround after Dominos lays out, moves, rescales, re-layers, shows or hides bars 1-3.
local function watchDominos(self)
  local addon = _G.Dominos
  if type(addon) == "table" and type(addon.RegisterCallback) == "function" and not self.dominosCallback then
    self.dominosCallback = true
    addon.RegisterCallback(self, "LAYOUT_LOADED", function()
      watchDominos(self)
      self:PaintSurround()
    end)
  end
  if not hooksecurefunc then return end
  self.hookedBars = self.hookedBars or {}
  self.hookedNormals = self.hookedNormals or setmetatable({}, {__mode = "k"})
  local masque = LibStub and LibStub("Masque", true)
  for _, name in ipairs(SURROUND_BARS) do
    local bar = _G[name]
    if type(bar) == "table" and not self.hookedBars[bar] then
      for _, method in ipairs(BAR_METHODS) do
        if type(bar[method]) == "function" then hooksecurefunc(bar, method, function() self:PaintSurround() end) end
      end
      if type(bar.HookScript) == "function" then
        bar:HookScript("OnShow", function() self:PaintSurround() end)
        bar:HookScript("OnHide", function() self:PaintSurround() end)
      end
      self.hookedBars[bar] = true
    end
    for _, button in pairs(bar and bar.buttons or {}) do
      local normal = masque and masque.GetNormal and masque:GetNormal(button)
      if normal and not self.hookedNormals[normal] then
        for _, method in ipairs({"SetPoint", "SetSize", "SetTexture", "SetTexCoord"}) do
          if type(normal[method]) == "function" then
            hooksecurefunc(normal, method, function() queueSurround(self) end)
          end
        end
        self.hookedNormals[normal] = true
      end
    end
  end
end

-- The individual panel fills and edges under the composition.
local function hideCovered(frames)
  for _, key in ipairs(covered) do
    local frame = frames["appearance." .. key]
    frame.fill:Hide()
    if frame.top then frame.top:Hide(); frame.bottom:Hide() end
  end
end

local function paintParts(self, root, frames, plan)
  self.partPool = self.partPool or {}
  self.partsShown = true
  for _, texture in ipairs(self.topPieces) do texture:Hide() end
  self.deck:Hide()
  if self.crest then self.crest:Hide() end
  if not paintPlacements(self.partPool, self.frame, root, plan.placements) then return false end
  local ok, message = pcall(paintOrnaments, self, root, plan.ornaments)
  if not ok then
    logOrnamentError(message)
    hideTextures(self.ornamentBelowPool)
    hideTextures(self.ornamentJoinPool)
    if self.ornamentFrame then self.ornamentFrame:Hide() end
    self.ornamentsAbove, self.ornamentJoins = false, 0
  end
  self.frame:Show()
  self.active, self.reviewed, self.partsPlan, self.root = true, false, plan, root
  hideCovered(frames)
  watchDominos(self)
  self:PaintSurround()
  return true
end

-- F. Apply -----------------------------------------------------------------

function Composition:Apply(root, frames)
  if InCombatLockdown() then return end
  local parts = self:GetPartsPlan()
  if parts and paintParts(self, root, frames, parts) then return end
  if self.partsShown then hideParts(self) end
  local plan = self:GetPlan()
  self.active = false
  self.reviewed = false
  if self.crest then self.crest:Hide() end
  if not plan or not paintSurfaces(self, root, plan) then self.frame:Hide(); return end
  self.frame:Show()
  self.active = true
  self.reviewed = plan.reviewed == true
  hideCovered(frames)
  if self.reviewed then return end
  local crest = plan.active ~= "devil" and DevilForever_ChatCrests and DevilForever_ChatCrests[plan.active]
  if type(crest) ~= "table" or type(crest.texture) ~= "string" or not known(crest.texture) then return end
  local chat = frames["appearance.chat3"]
  self.crest = self.crest or chat:CreateTexture(nil, "ARTWORK")
  self.crest:ClearAllPoints()
  local size = Core.Edit:Get("appearance.chat3").size
  local height = size.height
  local inset = math.ceil(height * 0.145)
  local rightInset = math.ceil(size.width * 0.35)
  self.crest:SetPoint("BOTTOMRIGHT", chat, "BOTTOMRIGHT", -rightInset, inset)
  local side = height * 0.78
  self.crest:SetSize(side, side)
  if self.crest:SetTexture(crest.texture) == false then self.crest:Hide(); return end
  self.crest:SetTexCoord(0, 0.70, 0, 0.70)
  self.crest:SetVertexColor(1, 1, 1, 1)
  self.crest:SetAlpha(0.16)
  self.crest:Show()
end

Composition:RegisterCrestThemes()
