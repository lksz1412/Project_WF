-- Layout.lua : Code to size and position the aura frames.

local PitBull4 = _G.PitBull4

local PitBull4_Aura = PitBull4:GetModule("Aura")

function PitBull4_Aura:GetAuraIconSizes(cfg, width, spacing)
	local function fit(size)
		size = math.max(1, size)
		if cfg.size_to_fit and width and width > 0 and size + spacing > 0 then
			local count = math.floor(width / (size + spacing))
			if count > 0 then return size * width / ((size + spacing) * count) end
		end
		return size
	end
	return fit(cfg.my_size), fit(cfg.size)
end

-- Dispatch table to actually have things grow in the right order.
local set_direction_point = {
	left_up = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, -x + o_x, y + o_y)
	end,
	left_down = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, -x + o_x, -y + o_y)
	end,
	right_up = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, x + o_x, y + o_y)
	end,
	right_down = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, x + o_x, -y + o_y)
	end,
	up_left = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, -y + o_x, x + o_y)
	end,
	up_right = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, y + o_x, x + o_y)
	end,
	down_left = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, -y + o_x, -x + o_y)
	end,
	down_right = function(ctrl, pnt, frame, anchor, x, y, o_x, o_y)
		ctrl:SetPoint(pnt, frame, anchor, y + o_x, -x + o_y)
	end,
}

local get_control_point = {
	TOPLEFT_TOP        = 'BOTTOMLEFT',
	TOPRIGHT_TOP       = 'BOTTOMRIGHT',
	TOPLEFT_LEFT       = 'TOPRIGHT',
	TOPRIGHT_RIGHT     = 'TOPLEFT',
	BOTTOMLEFT_BOTTOM  = 'TOPLEFT',
	BOTTOMRIGHT_BOTTOM = 'TOPRIGHT',
	BOTTOMLEFT_LEFT    = 'BOTTOMRIGHT',
	BOTTOMRIGHT_RIGHT  = 'BOTTOMLEFT',
}

local grow_vert_first = {
	down_right = true,
	down_left  = true,
	up_right   = true,
	up_left    = true,
}

local first_row_behind_anchor = {
	left_down = {
		BOTTOMLEFT = true,
		BOTTOMRIGHT = true,
	},
	right_down = {
		BOTTOMLEFT = true,
		BOTTOMRIGHT = true,
	},
	left_up = {
		TOPLEFT = true,
		TOPRIGHT = true,
	},
	right_up = {
		TOPLEFT = true,
		TOPRIGHT = true,
	},
	up_left = {
		TOPLEFT = true,
		BOTTOMLEFT = true,
	},
	down_left = {
		TOPLEFT = true,
		BOTTOMLEFT = true,
	},
	up_right = {
		TOPRIGHT = true,
		BOTTOMRIGHT = true,
	},
	down_right = {
		TOPRIGHT = true,
		BOTTOMRIGHT = true,
	},
}

local first_col_behind_anchor = {
	left_down = {
		TOPLEFT = true,
		BOTTOMLEFT = true,
	},
	right_down = {
		TOPRIGHT = true,
		BOTTOMRIGHT = true,
	},
	left_up = {
		TOPLEFT = true,
		BOTTOMLEFT = true,
	},
	right_up = {
		TOPRIGHT = true,
		BOTTOMRIGHT = true,
	},
	up_left = {
		TOPRIGHT = true,
		TOPLEFT = true,
	},
	down_left = {
		BOTTOMRIGHT = true,
		BOTTOMLEFT = true,
	},
	up_right = {
		TOPRIGHT = true,
		TOPLEFT = true,
	},
	down_right = {
		BOTTOMRIGHT = true,
		BOTTOMLEFT = true,
	},
}

-- Lookup tables to allow frames that are configured to mirror horizontally
-- or vertically to position Auras with these configurations.
local horizontal_mirrored_growth = setmetatable({}, {__index = function(self, key)
  local value = key:gsub("left", "temp"):gsub("right", "left"):gsub("temp", "right")
  self[key] = value
  return value
end})

local vertical_mirrored_growth = setmetatable({}, {__index = function(self, key)
  local value = key:gsub("down", "temp"):gsub("up", "down"):gsub("temp", "up")
  self[key] = value
  return value
end})

local horizontal_mirrored_point = setmetatable({}, {__index = function(self, key)
  local value = key:gsub("LEFT", "temp"):gsub("RIGHT", "LEFT"):gsub("temp", "RIGHT")
  self[key] = value
  return value
end})

local vertical_mirrored_point = setmetatable({}, {__index = function(self, key)
  local value = key:gsub("BOTTOM", "temp"):gsub("TOP", "BOTTOM"):gsub("temp", "TOP")
  self[key] = value
  return value
end})


local function layout_auras(frame, db, is_buff)
	local list, cfg
	if is_buff then
		list = frame.aura_buffs
		cfg = db.layout.buff
	else
		list = frame.aura_debuffs
		cfg = db.layout.debuff
	end
	if not list then return 0 end
	local class_db = frame.classification_db

	-- Grab our config vars to avoid repeated table lookups
	local offset_x, offset_y = cfg.offset_x, cfg.offset_y
	local other_size = cfg.size
	local my_size = cfg.my_size
	local anchor = cfg.anchor
	local side = cfg.side
	local growth = cfg.growth
	local width, width_type = cfg.width, cfg.width_type
	local row_spacing, col_spacing = cfg.row_spacing, cfg.col_spacing
	local new_row_size = cfg.new_row_size
	local sorted = cfg.sort

	-- Deal with mirror options
	if class_db then
		if class_db.horizontal_mirror then
			anchor = horizontal_mirrored_point[anchor]
			side = horizontal_mirrored_point[side]
			growth = horizontal_mirrored_growth[growth]
			offset_x = -offset_x
		end
		if class_db.vertical_mirror then
			anchor = vertical_mirrored_point[anchor]
			side = vertical_mirrored_point[side]
			growth = vertical_mirrored_growth[growth]
			offset_y = -offset_y
		end
	end

	-- Find the anchor point on the control
	local point = get_control_point[anchor..'_'..side]

	-- Our current position to place the control
	local x, y = 0, 0
	local extent = 0

	-- Current height of the row
	local row = 0
	-- Previous width/height on this row
	local prev_width
	local prev_height

	-- Variables for tracking sub-rows.  Subrows let
	-- smaller icons stack up next to larger icons
	-- for a normal fit.
	local sub_row_origin_x -- the x position we started at
	-- local sub_row_origin_y -- the y position we started at
	local origin_row_end -- the y position we can't grow past

	-- Determine when to increase the y position
	local use_new_row_height = first_row_behind_anchor[growth][point]

	-- Determine if the anchor requires us to offset the row start
	local use_alt_row_start = first_col_behind_anchor[growth][point]

	-- Offset from the zero point that we use to allow differing
	-- sized auras to align
	local row_start = 0

	-- Get function to set the point for the auras
	local set_point = set_direction_point[growth]

	-- Convert the percent based width to a fixed width
	if width_type == 'percent' then
		local side_width
		if grow_vert_first[growth] then
			side_width = frame:GetHeight()
		else
			side_width = frame:GetWidth()
		end
		width = side_width * cfg.width_percent
		width_type = 'fixed'
	end

	-- Swap row and col spacing if we're growing up or down first.
	if grow_vert_first[growth] then
		row_spacing, col_spacing = col_spacing, row_spacing
	end

	my_size, other_size = PitBull4_Aura:GetAuraIconSizes(cfg, width, col_spacing)

	-- Allow reversal of the load order
	local start_list, end_list, step
	if cfg.reverse then
		start_list = #list
		end_list = 1
		step = -1
	else
		start_list = 1
		end_list = #list
		step = 1
	end

	for i = start_list, end_list, step do
		local control = list[i]
		local display = true

		local size = control.is_mine and my_size or other_size

		-- Calculate the width and height of this aura
		local new_width = size + col_spacing
		local new_height = size + row_spacing

		-- Calculate if we need to go to start a new row
		-- row_start + width - x is the room left
		-- new_width is how much room we need
		-- We don't test for less than because they are
		-- floats and there is likely to be a certain amount
		-- of error when we do arithemtic on a float
		if (row_start + width - x - new_width) < -.0000001 then
			if x ~= row_start then
				-- Jump to the next column
				if use_new_row_height then
					y = y + new_height
				else
					y = y + row
				end
				x = sub_row_origin_x or row_start
				row = new_height
			else
				-- We were already on the first
				-- aura of the row.  So don't display
				-- anything for this aura.
				display = false
			end
		end

		-- Handle size changes
		if prev_width and new_width ~= prev_width then
			-- configured to start a new row on size change
			if new_row_size and x ~= row_start then
				-- Not already at the start of a row so start a new one
			  if use_new_row_height then
				  y = y + new_height
			  else
				  y = y + row
			  end
			  row = new_height
				if use_alt_row_start then
					row_start = row_start + (new_width - prev_width)
				end
				x = row_start
			else
				-- Handle making the auras align properly when
				-- a size change happens and the anchor would
				-- normally leave a gap.
				if use_alt_row_start then
					local offset = new_width - prev_width
					row_start = row_start + offset
					x = x + offset
				end

				-- When moving from a shorter aura to a taller one sometimes we
				-- need to shift the y up to leave room when the anchors are ahead
				-- of the auras.
				if new_height > prev_height and use_new_row_height and x~= row_start then
					y = y + (new_height - prev_height)
				end

				-- Start sub row processing
				if sorted and x ~= row_start then
					if row < new_height then
						row = new_height
					end
					sub_row_origin_x = x
					-- sub_row_origin_y = y
					if use_new_row_height then
						origin_row_end = y
						y = y - (row - new_height)
					else
						origin_row_end = row + y
					end
					row = new_height
				end
			end
		end


		if origin_row_end then
			-- Subrow Processing - Look for the end
			local sub_row_end
			if use_new_row_height then
				sub_row_end = y
			else
				sub_row_end = y + new_height
			end
			if origin_row_end - sub_row_end < -.0000001 then
				-- Subrow no longer fits so resume normal layout
				x = row_start
				if use_new_row_height then
					y = origin_row_end + new_height
				else
					y = origin_row_end
				end
				sub_row_origin_x = nil
				-- sub_row_origin_y = nil
				origin_row_end = nil
			end
		end

		if display then
			extent = math.max(extent, y + size)
			control:SetWidth(size)
			control:SetHeight(size)

			control:ClearAllPoints()
			set_point(control, point, frame, anchor, x, y, offset_x, offset_y)

			control:Show()

			-- spacing for the next aura
			x = x + new_width

			-- Save the last width
			prev_width = new_width
			prev_height = new_height

			-- Set the row height
			if row < new_height then
				row = new_height
			end
		else
			control:Hide()
		end
	end
	return extent
end

local managed_layouts = setmetatable({}, {__mode = "k"})
local watched_owners = setmetatable({}, {__mode = "k"})
local owner_visibility = setmetatable({}, {__mode = "k"})
local geometry_keys = {"size", "my_size", "row_spacing", "col_spacing", "offset_y"}

local function managed_rules()
  local profile = PitBull4.db and PitBull4.db.profile
  return profile and profile.dfGeometry and profile.dfAuraGeometry
end

function PitBull4_Aura:RefreshManagedAuraDependents(owner)
  local rules = managed_rules()
  if type(rules) ~= "table" or not self:IsEnabled() then return end
  local rule = rules[owner.classification]
  if type(rule) ~= "table" or not rule.above then return end
  local name = owner.classification and ("PitBull4_Frames_" .. owner.classification)
  local shown = owner:IsShown()
  if owner_visibility[owner] == shown then return end
  owner_visibility[owner] = shown
  for label, rule in pairs(rules) do
    if rule.avoid_frame == name then
      local frame = _G["PitBull4_Frames_" .. label]
      if frame and frame:IsShown() then self:UpdateAuras(frame); self:LayoutAuras(frame) end
    end
  end
end

local function watch_owner(owner)
  if watched_owners[owner] then return end
  watched_owners[owner] = true
  owner:HookScript("OnShow", function() PitBull4_Aura:RefreshManagedAuraDependents(owner) end)
  owner:HookScript("OnHide", function() PitBull4_Aura:RefreshManagedAuraDependents(owner) end)
end

-- Only preset-tagged classifications use the companion avoidance geometry.
function PitBull4_Aura:GetManagedLayoutDB(frame, db)
  local rules = managed_rules()
  local rule = type(rules) == "table" and rules[frame.classification]
  if type(rule) ~= "table" then return db end
  local owner = rule.avoid_frame and _G[rule.avoid_frame]
  if owner then watch_owner(owner) end
  local shown = owner and owner:IsShown() or false
  if not rule.above and not shown then return db end
  local width = rule.width
  if type(width) ~= "number" or width <= 0 then return db end
  local cache = managed_layouts[frame]
  local weapons = db.enabled_weapons and frame.unit == "player" or false
  -- rule.order "by_reaction": a friendly unit has its buffs nearest the frame, any other unit its debuffs
  -- (UnitIsFriend; an unreadable answer keeps the frame's last one). The nearest ("inner") block shows own
  -- auras large and others' at their size; the other ("outer") block shows all its auras large.
  local by_reaction = rule.order == "by_reaction"
  local friendly = false
  if by_reaction then
    -- the unit the native containers and their icon borders use (Forever.lua)
    local unit = frame.best_unit or frame.unit
    local value = unit and PitBull4.Utils.SafeBoolean(UnitIsFriend("player", unit), nil)
    if frame.force_show and (not unit or not UnitExists(unit)) then value = true end
    if value == nil then value = frame.aura_friendly == true end
    frame.aura_friendly = value
    friendly = value
  end
  -- shown aura counts (Update.lua, readable state): {buff = {own, others}, debuff = {own, others}, key}
  local counts = by_reaction and type(frame.aura_counts) == "table" and frame.aura_counts or nil
  local counts_key = counts and counts.key or false
  local same = cache and cache.db == db and cache.rule == rule and cache.shown == shown
    and cache.width == frame:GetWidth() and cache.max_buffs == db.max_buffs and cache.max_debuffs == db.max_debuffs
    and cache.weapons == weapons and cache.friendly == friendly and cache.counts == counts_key
  for _, kind in ipairs({"buff", "debuff"}) do
    local cfg = db.layout[kind]
    if not cache or cache[kind] ~= cfg then same = false
    elseif same then
      for _, key in ipairs(geometry_keys) do if cache.source[kind][key] ~= cfg[key] then same = false; break end end
    end
  end
  if same then return cache.adjusted end
  local adjusted = setmetatable({layout = {}}, {__index = db})
  local ratio = shown and (rule.size_ratio or 1) or 1
  local source = {buff = {}, debuff = {}}
  local function config(kind)
    local original = db.layout[kind]
    for _, key in ipairs(geometry_keys) do source[kind][key] = original[key] end
    local cfg = setmetatable({anchor = "TOPLEFT", side = "TOP", growth = "right_up", width_type = "fixed",
      width = width, size_to_fit = false, offset_x = rule.side == "right" and frame:GetWidth() - width or 0,
      size = math.max(1, math.floor(original.size * ratio)), my_size = math.max(1, math.floor(original.my_size * ratio))},
      {__index = original})
    if by_reaction then
      -- large_size / small_size / inner let the native containers keep one fixed-size group per size and
      -- switch between them (Forever.lua update_native)
      cfg.large_size, cfg.small_size, cfg.inner = cfg.my_size, cfg.size, (kind == "buff") == friendly
      if not cfg.inner then cfg.size = cfg.my_size end
    end
    adjusted.layout[kind] = cfg
    return cfg
  end
  local buff, debuff = config("buff"), config("debuff")
  -- rule.order "debuffs_first" (or "by_reaction" on a unit that is not friendly): the debuff block right above
  -- the frame and the buff block above it, starting at the lower of the two layout offsets; otherwise the buff
  -- block first, at its own offset ("by_reaction": the lower offset too).
  local first, second, first_max = buff, debuff, db.max_buffs
  local first_offset = db.layout.buff.offset_y
  if by_reaction then first_offset = math.min(db.layout.buff.offset_y, db.layout.debuff.offset_y) end
  if rule.order == "debuffs_first" or (by_reaction and not friendly) then
    first, second, first_max = debuff, buff, db.max_debuffs
    first_offset = math.min(db.layout.buff.offset_y, db.layout.debuff.offset_y)
  end
  first.offset_y = math.max(2, first_offset, rule.top_margin or 0)
  local function rows_height(count, size)
    local columns = math.max(1, math.floor(width / (size + first.col_spacing)))
    return math.ceil(count / columns) * (size + first.row_spacing)
  end
  -- own and others' auras share one flow (Forever.lua update_group) unless own auras start a new row
  -- (new_row_size with a different own size); the second block starts right above what the first can fill
  local first_rows
  local shown_counts = counts and counts[first == buff and "buff" or "debuff"]
  if shown_counts then
    -- the rows the first block uses now (weapon icons counted as own buffs)
    if first.new_row_size and first.my_size ~= first.size then
      first_rows = rows_height(shown_counts[1], first.my_size) + rows_height(shown_counts[2], first.size)
    else
      first_rows = rows_height(shown_counts[1] + shown_counts[2], math.max(first.my_size, first.size))
    end
  else
    if first.new_row_size and first.my_size ~= first.size then
      first_rows = rows_height(first_max, first.my_size) + rows_height(first_max, first.size)
    else
      first_rows = rows_height(2 * first_max, math.max(first.my_size, first.size))
    end
    -- the player's weapon enchants (Update.lua) take one row of own-size icons before the buffs
    if first == buff and weapons then
      first_rows = first_rows + first.my_size + first.row_spacing
    end
  end
  -- while both blocks are native, the second container hangs from the first (Forever.lua update_native)
  if by_reaction then second.stack_gap = math.max(2, first.row_spacing) end
  second.offset_y = first.offset_y + first_rows + math.max(2, first.row_spacing)
  managed_layouts[frame] = {db = db, rule = rule, shown = shown, width = frame:GetWidth(),
    max_buffs = db.max_buffs, max_debuffs = db.max_debuffs, buff = db.layout.buff, debuff = db.layout.debuff,
    weapons = weapons, friendly = friendly, counts = counts_key, source = source, adjusted = adjusted}
  return adjusted
end

-- Whether the frame's managed rule places its blocks by the auras actually shown (Update.lua counts them).
function PitBull4_Aura:StacksByShownAuras(frame)
  local rules = managed_rules()
  local rule = type(rules) == "table" and rules[frame.classification]
  return type(rule) == "table" and rule.order == "by_reaction"
end

function PitBull4_Aura:LayoutAuras(frame)
	local db = self:GetManagedLayoutDB(frame, self:GetLayoutDB(frame))

	if frame.force_show and self:StacksByShownAuras(frame) then
		local first_buff = db.layout.buff.inner
		local first = first_buff and "buff" or "debuff"
		local second = first_buff and "debuff" or "buff"
		local height = layout_auras(frame, db, first_buff)
		local preview = setmetatable({layout = {buff = db.layout.buff, debuff = db.layout.debuff}}, {__index = db})
		-- The readable sample controls include weapon icons and the configured fill entries.
		preview.layout[second] = setmetatable({offset_y = db.layout[first].offset_y + height
			+ math.max(2, db.layout[first].row_spacing)}, {__index = db.layout[second]})
		layout_auras(frame, preview, not first_buff)
	else
		layout_auras(frame, db, true)
		layout_auras(frame, db, false)
	end

	local group = frame.masque_group
	if group then
		group:ReSkin()
	end
end
