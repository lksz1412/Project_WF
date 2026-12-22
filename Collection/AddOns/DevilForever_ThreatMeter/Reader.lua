
local TM = DevilForever_ThreatMeter
local Reader = {}
TM.Reader = Reader

local pcall, type, min = pcall, type, math.min
local HUGE = math.huge

-- Value kinds of one read: readable, secret, absent (nil or no return), error (the call failed).
local READABLE, SECRET, ABSENT, ERROR = "r", "s", "a", "e"
Reader.READABLE, Reader.SECRET, Reader.ABSENT, Reader.ERROR = READABLE, SECRET, ABSENT, ERROR
-- Answer of a yes/no call whose value is secret: the caller keeps reading, never branches on it.
local UNKNOWN = "unknown"
Reader.UNKNOWN = UNKNOWN

-- First operation on every value a client call returns.
local function secret(v)
  local check = issecretvalue
  return check ~= nil and check(v) == true
end
TM.IsSecret = secret

local function numberKind(v)
  if secret(v) then return SECRET end
  if type(v) == "number" and v == v and v > -HUGE and v < HUGE then return READABLE end
  return ABSENT
end

local function booleanKind(v)
  if secret(v) then return SECRET end
  if type(v) == "boolean" then return READABLE end
  return ABSENT
end

Reader.NumberKind, Reader.BooleanKind = numberKind, booleanKind

-- Yes/no client call: true or false, UNKNOWN when the answer is secret; an error, a missing
-- function or no answer is false.
local function ask(fn, a, b)
  local ok, v = pcall(fn, a, b)
  if not ok then return false end
  if secret(v) then return UNKNOWN end
  if type(v) == "boolean" then return v end
  if type(v) == "number" then return v ~= 0 end
  return false
end
Reader.Ask = ask

-- Readable number from a call without arguments, or nil.
local function askNumber(fn)
  local ok, v = pcall(fn)
  if not ok or secret(v) then return nil end
  if type(v) == "number" then return v end
  return nil
end

local MOB = "target"
local TOP_COUNT, TURN_COUNT = 5, 8
local MAX_RAID = 40

local PARTY, PARTYPET, RAID = {}, {}, {}
for i = 1, 4 do PARTY[i], PARTYPET[i] = "party" .. i, "partypet" .. i end
for i = 1, MAX_RAID do RAID[i] = "raid" .. i end

-- One row per unit of the roster. Value fields hold readable values only; the *Secret fields hold
-- a secret only for the client draw calls of this pass and are never compared.
local function clearValues(row)
  row.tankingKind, row.tanking, row.tankingSecret = ABSENT, nil, nil
  row.statusKind, row.status = ABSENT, nil
  row.scaledKind, row.scaled, row.scaledSecret = ABSENT, nil, nil
  row.rawKind, row.raw, row.rawSecret = ABSENT, nil, nil
  row.ttKind, row.tt = ABSENT, nil
  row.readPass = 0
end

local function clearIdentity(row)
  row.name, row.nameSecret, row.nameKind, row.class = nil, nil, ABSENT, nil
  row.role, row.assigned = "unknown", nil
end

Reader.rows = {}
Reader.count = 0
Reader.pass = 0
Reader.stale = true
Reader.inGroup, Reader.inRaid, Reader.rosterSure = false, false, true
-- Target answers: true, false or UNKNOWN; guid only when readable.
Reader.target = {exists = false, attackable = false, dead = false, guid = nil}
Reader.situationKind, Reader.situation = ABSENT, nil
Reader.holderIndex = nil

local pool = {}
local slots = {}
local top = {}

local function place(n, unit, isPlayer, isPet)
  local row = pool[n]
  if not row then
    row = {}
    pool[n] = row
  end
  row.unit, row.isPlayer, row.isPet, row.order, row.active = unit, isPlayer, isPet, n, false
  clearValues(row)
  clearIdentity(row)
  Reader.rows[n] = row
  if isPlayer then Reader.player = row end
  return row
end

-- Roster order: party = player, pet, party1, partypet1, ...; raid = raid order with the player at
-- its own slot and the player's pet after it. A raid slot that cannot be told apart from the
-- player is left out and marks the roster unsure.
function Reader:BuildRoster()
  self.stale = false
  -- Changes whenever the tokens may name other players; samples kept per row restart.
  self.rosterVersion = (self.rosterVersion or 0) + 1
  local inGroup = ask(IsInGroup) == true
  local inRaid = inGroup and ask(IsInRaid) == true
  local size = inGroup and askNumber(GetNumGroupMembers) or 0
  local n, sure = 0, true
  if inRaid then
    local count, mine = min(size, MAX_RAID), nil
    for i = 1, count do
      local me = false
      if not mine then me = ask(UnitIsUnit, RAID[i], "player") end
      slots[i] = me
      if me == true then mine = i end
    end
    if not mine then
      n = n + 1; place(n, "player", true, false)
      n = n + 1; place(n, "pet", false, true)
    end
    for i = 1, count do
      local me = slots[i]
      if me == true then
        n = n + 1; place(n, "player", true, false)
        n = n + 1; place(n, "pet", false, true)
      elseif me == false then
        n = n + 1; place(n, RAID[i], false, false)
      else
        sure = false
      end
    end
  else
    n = n + 1; place(n, "player", true, false)
    n = n + 1; place(n, "pet", false, true)
    if inGroup then
      for i = 1, min(size - 1, 4) do
        n = n + 1; place(n, PARTY[i], false, false)
        n = n + 1; place(n, PARTYPET[i], false, true)
      end
    end
  end
  local rows = self.rows
  for i = n + 1, #rows do rows[i] = nil end
  self.count, self.inGroup, self.inRaid, self.rosterSure = n, inGroup, inRaid, sure
  self.holderIndex = nil
end

function Reader:Invalidate() self.stale = true end

-- Forget every threat value (target change and every other reset).
function Reader:ClearValues()
  local rows = self.rows
  for i = 1, self.count do clearValues(rows[i]) end
  self.situationKind, self.situation = ABSENT, nil
  self.holderIndex = nil
end

local function readThreat(row)
  local ok, tanking, status, scaled, _, raw = pcall(UnitDetailedThreatSituation, row.unit, MOB)
  clearValues(row)
  if not ok then
    row.tankingKind, row.statusKind, row.scaledKind, row.rawKind = ERROR, ERROR, ERROR, ERROR
    return
  end
  local kind = booleanKind(tanking)
  row.tankingKind = kind
  if kind == READABLE then row.tanking = tanking elseif kind == SECRET then row.tankingSecret = tanking end
  kind = numberKind(status)
  row.statusKind = kind
  if kind == READABLE then row.status = status end
  kind = numberKind(scaled)
  row.scaledKind = kind
  if kind == READABLE then row.scaled = scaled elseif kind == SECRET then row.scaledSecret = scaled end
  kind = numberKind(raw)
  row.rawKind = kind
  if kind == READABLE then row.raw = raw elseif kind == SECRET then row.rawSecret = raw end
end

local function readTargetOfTarget(row)
  local ok, same = pcall(UnitIsUnit, "targettarget", row.unit)
  if not ok then
    row.ttKind = ERROR
    return
  end
  local kind = booleanKind(same)
  row.ttKind = kind
  if kind == READABLE then row.tt = same end
end

-- role: "tank" (assigned TANK or main tank), "nontank" (HEALER or DAMAGER), "none" (no role
-- assigned), "unknown" (secret or unreadable). Pets are "unknown".
local function readIdentity(row)
  local unit = row.unit
  clearIdentity(row)
  local ok, name = pcall(UnitName, unit)
  if ok then
    if secret(name) then row.nameKind, row.nameSecret = SECRET, name
    elseif type(name) == "string" then row.nameKind, row.name = READABLE, name end
  end
  local okClass, _, classFile = pcall(UnitClass, unit)
  if okClass and not secret(classFile) and type(classFile) == "string" then row.class = classFile end
  if row.isPet then return end
  local okRole, assigned = pcall(UnitGroupRolesAssigned, unit)
  if okRole and not secret(assigned) then
    if assigned == "TANK" then row.role = "tank"
    elseif assigned == "HEALER" or assigned == "DAMAGER" then row.role = "nontank"
    else row.role = "none" end
    if type(assigned) == "string" then row.assigned = assigned end
  end
  if Reader.inRaid and row.role ~= "tank" then
    local main = ask(GetPartyAssignment, "MAINTANK", unit)
    if main == true then row.role = "tank" elseif main == UNKNOWN then row.role = "unknown" end
  end
end

local function readRow(row, pass)
  if not row.isPlayer then
    local exists = ask(UnitExists, row.unit)
    if exists == false then
      clearValues(row)
      clearIdentity(row)
      row.active = false
      return
    end
  end
  row.active = true
  readThreat(row)
  readTargetOfTarget(row)
  readIdentity(row)
  row.readPass = pass
end

-- true / false when a readable source says so, "secret" when only the secret isTanking flag is
-- there, nil when nothing is known. Holder = isTanking true or status 2-3; the target's target
-- counts only when neither isTanking nor status is readable.
function Reader.HolderOf(row)
  if row.tankingKind == READABLE and row.tanking then return true end
  if row.statusKind == READABLE and row.status >= 2 then return true end
  if row.tankingKind == READABLE or row.statusKind == READABLE then return false end
  if row.ttKind == READABLE and row.tt then return true end
  if row.tankingKind == SECRET then return "secret" end
  return nil
end

-- On the target's threat list: any of isTanking, status, scaled came back.
function Reader.OnList(row)
  local a, b, c = row.tankingKind, row.statusKind, row.scaledKind
  return a == READABLE or a == SECRET or b == READABLE or b == SECRET or c == READABLE or c == SECRET
end

local function readTarget(target)
  target.exists = ask(UnitExists, MOB)
  target.attackable = ask(UnitCanAttack, "player", MOB)
  target.dead = ask(UnitIsDeadOrGhost, MOB)
  target.guid = nil
  local ok, guid = pcall(UnitGUID, MOB)
  if ok and not secret(guid) and type(guid) == "string" and guid ~= "" then target.guid = guid end
end

-- Indices of up to TOP_COUNT rows other than the player and the holder with the highest readable
-- scaled value of earlier passes.
local function pickTop(rows, count, player, holder)
  local n = 0
  for i = 1, count do
    local row = rows[i]
    if row ~= player and i ~= holder and row.scaledKind == READABLE then
      local value = row.scaled
      if n < TOP_COUNT or value > rows[top[n]].scaled then
        local j = n + 1
        if n < TOP_COUNT then n = n + 1 else j = n end
        while j > 1 and rows[top[j - 1]].scaled < value do
          top[j] = top[j - 1]
          j = j - 1
        end
        top[j] = i
      end
    end
  end
  return n
end

-- One pass. needOthers false: only the player's row is read and the other rows are emptied.
-- Party: every row. Raid: player, last holder and the five highest, then eight more in turn.
function Reader:Read(needOthers)
  if self.stale then self:BuildRoster() end
  local pass = self.pass + 1
  self.pass = pass
  readTarget(self.target)
  local ok, situation = pcall(UnitThreatSituation, "player")
  if not ok then
    self.situationKind, self.situation = ERROR, nil
  else
    local kind = numberKind(situation)
    self.situationKind = kind
    if kind == READABLE then self.situation = situation else self.situation = nil end
  end
  local rows, count, player = self.rows, self.count, self.player
  readRow(player, pass)
  if not needOthers then
    for i = 1, count do
      local row = rows[i]
      if row ~= player and row.readPass ~= 0 then clearValues(row) end
    end
    self.holderIndex = nil
    return
  end
  if not self.inRaid then
    for i = 1, count do
      local row = rows[i]
      if row ~= player then readRow(row, pass) end
    end
  else
    local holder = self.holderIndex
    if holder and rows[holder] and rows[holder].readPass ~= pass then readRow(rows[holder], pass) end
    for k = 1, pickTop(rows, count, player, holder) do
      local row = rows[top[k]]
      if row.readPass ~= pass then readRow(row, pass) end
    end
    local cursor, done, steps = self.cursor or 0, 0, 0
    while done < TURN_COUNT and steps < count do
      cursor = cursor % count + 1
      steps = steps + 1
      local row = rows[cursor]
      if row.readPass ~= pass then
        readRow(row, pass)
        done = done + 1
      end
    end
    self.cursor = cursor
  end
  self.holderIndex = nil
  for i = 1, count do
    if Reader.HolderOf(rows[i]) == true then
      self.holderIndex = i
      break
    end
  end
end

-- Player role: "tank", "healer" or "damage". Setting "tank"/"damage" wins; then the assigned
-- role; then Defensive Stance, Bear Form, Dire Bear Form or Righteous Fury; else damage.
local TANK_FORMS = {[5] = true, [8] = true, [18] = true}
local RIGHTEOUS_FURY = 25780
local righteousFury = false

local function playerClass()
  local ok, _, classFile = pcall(UnitClass, "player")
  if ok and not secret(classFile) and type(classFile) == "string" then return classFile end
  return nil
end

-- Righteous Fury is read only while its aura is not secret; otherwise the last answer stays.
local function readRighteousFury()
  local secrets = C_Secrets
  if type(secrets) == "table" then
    local hidden = ask(secrets.ShouldSpellAuraBeSecret, RIGHTEOUS_FURY)
    if hidden == true or hidden == UNKNOWN then return righteousFury end
  end
  local auras = C_UnitAuras
  if type(auras) ~= "table" then return righteousFury end
  local ok, aura = pcall(auras.GetPlayerAuraBySpellID, RIGHTEOUS_FURY)
  if not ok or secret(aura) then return righteousFury end
  righteousFury = aura ~= nil
  return righteousFury
end

local function tankForm(class)
  if type(GetShapeshiftFormID) == "function" then
    local form = askNumber(GetShapeshiftFormID)
    return form ~= nil and TANK_FORMS[form] == true
  end
  local index = askNumber(GetShapeshiftForm)
  if class == "WARRIOR" then return index == 2 end
  if class == "DRUID" then return index == 1 end
  return false
end

-- In combat a tank role that came from a stance, form or Righteous Fury lasts STANCE_GRACE seconds
-- after it is left, so stance dancing is no role change; out of combat the form counts at once.
-- The grace belongs to one fight: ForgetStance at combat end and world entry.
local STANCE_GRACE = 10
local derivedTankAt = nil

function Reader:ForgetStance()
  derivedTankAt = nil
end

local function derivedRole(class, now, inCombat)
  local tank = ((class == "WARRIOR" or class == "DRUID") and tankForm(class))
    or (class == "PALADIN" and readRighteousFury())
  if tank then
    derivedTankAt = now
    return "tank"
  end
  if inCombat and derivedTankAt and now and now - derivedTankAt <= STANCE_GRACE then return "tank" end
  derivedTankAt = nil
  return "damage"
end

-- now and inCombat are optional; without them the form counts at once.
function Reader:PlayerRole(setting, now, inCombat)
  if setting == "tank" then return "tank" end
  if setting == "damage" then return "damage" end
  local ok, assigned = pcall(UnitGroupRolesAssigned, "player")
  if ok and not secret(assigned) then
    if assigned == "TANK" then return "tank" end
    if assigned == "HEALER" then return "healer" end
    if assigned == "DAMAGER" then return "damage" end
  end
  return derivedRole(playerClass(), now, inCombat == true)
end

-- Player dead: true only when readable; a secret answer keeps the warnings running.
function Reader:PlayerDead()
  return ask(UnitIsDeadOrGhost, "player") == true
end
