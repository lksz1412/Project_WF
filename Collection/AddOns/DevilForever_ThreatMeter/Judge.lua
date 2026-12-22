
local TM = DevilForever_ThreatMeter
local Reader = TM.Reader
local Judge = {}
TM.Judge = Judge

local READABLE = Reader.READABLE
local HolderOf, OnList = Reader.HolderOf, Reader.OnList
-- DANGER stays on until the value falls below threshold - RELEASE.
local RELEASE = 2

-- Result of the last pass, reused.
--  stage: "off" (warnings closed), "safe", "danger", "red", "client" (only the client can draw it)
--  red: "none", "plain" or "secret"; redFlag = the secret isTanking flag for SetAlphaFromBoolean;
--    redInvert = true when RED shows while that flag is false (tank losing aggro)
--  danger: "none", "plain" or "secret"; dangerValue = number fed to the bars (plain: the value
--    while latched, at least the threshold, else 0); dangerSecret = the secret scaled value
--  redStarted, dangerStarted: readable transitions of this pass (sound and the strong pulse)
local out = {
  stage = "off", red = "none", danger = "none", dangerValue = 0,
  redFlag = nil, redInvert = false, dangerSecret = nil,
  redStarted = false, dangerStarted = false, role = "damage",
}
Judge.out = out

-- Memory across passes; only readable values.
local state = {
  latched = false,      -- DANGER hysteresis
  wasHolder = false,    -- the player held the current target since the last target change
  held = {},            -- readable target GUIDs the player held during this combat
  lastPlainRed = false, lastPlainDanger = false,
  corpse = false,       -- the current target was seen dead and the reset for it is done
}
Judge.state = state

local function clearOut()
  out.stage, out.red, out.danger, out.dangerValue = "off", "none", "none", 0
  out.redFlag, out.redInvert, out.dangerSecret = nil, false, nil
  out.redStarted, out.dangerStarted = false, false
end

-- reasons "target" and "targetdeath" keep the GUIDs held in this combat; every other reason
-- forgets them.
function Judge:Reset(reason)
  state.latched, state.wasHolder = false, false
  state.lastPlainRed, state.lastPlainDanger = false, false
  if reason ~= "target" and reason ~= "targetdeath" then
    for guid in pairs(state.held) do state.held[guid] = nil end
  end
  if reason ~= "targetdeath" then state.corpse = false end
  clearOut()
end

-- Hysteresis on a readable value: on at >= threshold, off below threshold - RELEASE.
local function latch(value, threshold)
  if value >= threshold then
    state.latched = true
  elseif value < threshold - RELEASE then
    state.latched = false
  end
  if state.latched then
    out.danger = "plain"
    out.dangerValue = value > threshold and value or threshold
  end
end

-- First other row that readably holds the target, or nil.
local function otherHolder(rows, count, player)
  for i = 1, count do
    local row = rows[i]
    if row ~= player and row.active and HolderOf(row) == true then return row end
  end
  return nil
end

-- Highest readable scaled among the other rows on the list, or nil.
local function highestOther(rows, count, player)
  local best
  for i = 1, count do
    local row = rows[i]
    if row ~= player and row.active and row.scaledKind == READABLE then
      local value = row.scaled
      if not best or value > best then best = value end
    end
  end
  return best
end

-- Some other group member is, or may be, a tank (pets are not counted).
local function otherTankPossible(rows, count, player)
  for i = 1, count do
    local row = rows[i]
    if row ~= player and not row.isPet and row.active and (row.role == "tank" or row.role == "unknown") then
      return true
    end
  end
  return false
end

local function judgeDamage(reader, player, threshold, attackable)
  if attackable and OnList(player) then
    local holder = HolderOf(player)
    if holder == true then
      out.red = "plain"
    elseif holder == "secret" then
      out.red, out.redFlag, out.redInvert = "secret", player.tankingSecret, false
    end
    local kind = player.scaledKind
    if kind == READABLE then
      latch(player.scaled, threshold)
    else
      state.latched = false
      if kind == Reader.SECRET then out.danger, out.dangerSecret = "secret", player.scaledSecret end
    end
  else
    state.latched = false
  end
  -- Aggro from any mob, the target or another one.
  if reader.situationKind == READABLE and reader.situation >= 2 then
    out.red, out.redFlag, out.redInvert = "plain", nil, false
  end
end

local function judgeTank(reader, player, threshold, attackable)
  local rows, count = reader.rows, reader.count
  local holder = nil
  if attackable then holder = HolderOf(player) end
  local guid = reader.target.guid
  if holder == true then
    state.wasHolder = true
    if guid then state.held[guid] = true end
    local chaser = highestOther(rows, count, player)
    if chaser then latch(chaser, threshold) else state.latched = false end
    return
  end
  state.latched = false
  if holder == false then
    local other = otherHolder(rows, count, player)
    if state.wasHolder or (guid and state.held[guid]) then
      if other and other.role == "tank" then
        state.wasHolder = false
        if guid then state.held[guid] = nil end
      else
        out.red = "plain"
      end
    elseif other and other.role == "nontank" then
      out.red = "plain"
    end
  elseif holder == "secret" then
    if not otherTankPossible(rows, count, player) then
      out.red, out.redFlag, out.redInvert = "secret", player.tankingSecret, true
    end
  end
end

-- ctx: active (group, combat, alive, warnings on), role ("tank", "healer", "damage"), threshold.
-- A role change is a reset done by the caller before the pass.
function Judge:Evaluate(reader, ctx)
  local role = ctx.role
  clearOut()
  out.role = role
  if not ctx.active then
    state.lastPlainRed, state.lastPlainDanger = false, false
    return out
  end
  local target = reader.target
  -- A dead target closes only the target-based rules (aggro from another mob still counts) and
  -- resets once per corpse.
  local dead = target.exists ~= false and target.dead == true
  if dead and not state.corpse then
    -- The reset empties the read values; the player's mob-free threat state of this pass stays.
    local situationKind, situation = reader.situationKind, reader.situation
    if target.guid then state.held[target.guid] = nil end
    if TM.Reset then TM:Reset("targetdeath") else self:Reset("targetdeath") end
    reader.situationKind, reader.situation = situationKind, situation
    state.corpse = true
    out.role = role
  elseif not dead then
    state.corpse = false
  end
  local attackable = not dead and target.exists ~= false and target.attackable ~= false
  local player = reader.player
  if role == "tank" then
    judgeTank(reader, player, ctx.threshold, attackable)
  else
    judgeDamage(reader, player, ctx.threshold, attackable)
  end
  if out.red == "plain" then
    out.danger, out.dangerValue, out.dangerSecret = "none", 0, nil
    out.stage = "red"
  elseif out.danger == "plain" and out.red == "none" then
    out.stage = "danger"
  elseif out.red == "secret" or out.danger ~= "none" then
    out.stage = "client"
  else
    out.stage = "safe"
  end
  local plainRed = out.red == "plain"
  local plainDanger = out.danger == "plain" and not plainRed
  out.redStarted = plainRed and not state.lastPlainRed
  out.dangerStarted = plainDanger and not state.lastPlainDanger
  state.lastPlainRed, state.lastPlainDanger = plainRed, plainDanger
  return out
end
