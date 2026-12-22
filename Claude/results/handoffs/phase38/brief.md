# Brief — DevilForever_ThreatMeter

New addon `Collection/AddOns/DevilForever_ThreatMeter/` for WoW Forever (Interface 16001, Lua 5.1, modern widget API) plus `Collection/tests/threatmeter/run.py`. All code is written new. The four addons under `D:/Projects/Project_WF/_local_only/ThreatSources-20261222/Sources/` may be opened to learn behaviour; no code, art or text is carried over from them. That folder is read-only.

## Files

`DevilForever_ThreatMeter.toc` (Interface 16001; Dependencies: Details; SavedVariables: DevilForever_ThreatMeterDB), `Locale.lua` (koKR and enUS), `Settings.lua`, `Reader.lua`, `Judge.lua`, `Alert.lua`, `Meter.lua`, `Options.lua`, `Diag.lua`, `Main.lua` (events and driver). Global: `DevilForever_ThreatMeter` only, plus the Details plugin global. Comments: only what the current code needs (contract, formula, branch meaning), no history, no step numbers.

## Input contract

`secret(v)` = `issecretvalue and issecretvalue(v)`. It is the first operation on every value below, before nil tests by truthiness, comparison, arithmetic, concatenation, `tostring`, table indexing or boolean tests. Every client call that may refuse a token is wrapped in `pcall`.

| Value | Readable | Secret | Absent (nil, no return, error) |
|---|---|---|---|
| `UnitDetailedThreatSituation(u, "target")` isTanking | holder decision | only `SetAlphaFromBoolean` | not on the threat list |
| status | 2-3 = holder, 1 = above holder but not holder | ignored | ignored |
| scaled % (100 = pulls aggro) | sort, stage, bar, text | only `StatusBar:SetValue` / `SetFormattedText` | row without a bar |
| raw % | not used | not used | not used |
| raw threat | shown as value / 100, sort tie, gap, per-second rate | only `SetFormattedText`, no division, so the value column stays empty | empty |
| `UnitThreatSituation("player")` without a mob | >= 2 means aggro from some mob | ignored | ignored |
| `UnitName`, `UnitClass`, `UnitGroupRolesAssigned` | name, class colour, role | name only to `SetText`; class = neutral colour; role = unknown | neutral |
| `UnitIsUnit("targettarget", u)` | second holder source | ignored | ignored |
| `UnitExists`, `UnitCanAttack`, `UnitIsDeadOrGhost`, `UnitAffectingCombat` | used | treated as unknown: skip the row or keep reading, never a branch on the value | false |

Values are independent: a readable scaled % can come with a secret isTanking and the reverse. A secret value never enters a saved variable, a table key or a cache compared later.

## Stages

Group only (`IsInGroup()`), player in combat and alive, warnings on. Outside that: no warning, everything hidden.

Player role: option override; else assigned TANK/HEALER/DAMAGER; else tank by Defensive Stance (form id 18 or stance check that works for warriors; verify in the sources and the client docs), Bear Form / Dire Bear Form, or Righteous Fury (25780, only when `C_Secrets.ShouldSpellAuraBeSecret` is not true, last value remembered during combat); else damage.

Damage / healer, attackable target:
- holder (isTanking true, or status 2-3): RED.
- scaled readable: DANGER at >= threshold (default 80), off below threshold - 2.
- no attackable target, or target not on our list: RED when `UnitThreatSituation("player")` is readable and >= 2.
- scaled secret: drawn by the client (below).

Tank:
- readable holder and highest other member's readable scaled >= threshold: DANGER, same release rule, intensity from that value.
- was holder of this same target (GUID readable, or no target change since) and now is not: RED, until regained, target change, or another known tank (assigned TANK, or main tank) holds it. When it cannot be told whether the holder is a tank, RED shows.
- never holder of this target: no RED (pulls by others are not a loss) unless it is readable that a non-tank member holds it.
- isTanking secret: RED layer uses `SetAlphaFromBoolean(isTanking, 0, 1)` only if no other group member is, or may be, a tank; otherwise nothing. DANGER from readable values only.

Reset at: target change, target death, combat end, group left, role change, option off, player death. No layer may keep a former alpha or value.

## Drawing

Frame on UIParent, full screen, strata BACKGROUND so bars, chat, Details and unit frames stay on top and readable; the test caption alone sits in its own HIGH frame; no mouse, no keyboard, never protected. Two layers, DANGER (orange 1, .55, 0) and RED (1, .08, .05). Each: a faint full-screen tint (default alpha .10 and .13) and four edge bands. Edge thickness is a share of screen height: DANGER base 1.2 %, growing to 4 % at 100; RED 7 %, with a pale static-coloured line (1, .9, .85) .5 % thick along the inner border of the four RED bands, so RED differs from DANGER without colour. DANGER parts:
- tint and base bands: `StatusBar` with min threshold - .1, max threshold;
- growing bands: `StatusBar` with min threshold, max 100, filling inward from each edge (orientation / reverse fill set once).
The same path serves readable and secret values; readable values additionally obey the release rule by feeding max(value, threshold) while latched and 0 when off. Partial fill inside the .1 is accepted.
RED for a secret holder flag: wrapper frame `SetAlphaFromBoolean`; DANGER wrapper gets the inverse so orange is not under red. Pulse is an AnimationGroup on an inner frame, never on the frame whose alpha is client-driven; strong for 2 s after RED starts, then faint and slow. For a secret flag the start is unknown: use the faint pulse only. A readable RED uses plain SetAlpha / Show.
Strength option scales alphas; tint can be turned off. Sound: optional, default off, readable transitions only, once per transition, 3 s minimum.
Test mode: safe, DANGER 80 -> 99, 2 s each, then RED 5 s (2 s strong, 3 s faint), repeating until switched off; ends at combat start; works solo; also fills the meter with sample rows. A small caption says it is a test.

## Meter

Details RAID plugin: `Details:NewPluginObject("DevilForever_ThreatMeterPlugin")`, `Details:InstallPlugin("RAID", localized name, icon, plugin, "DETAILS_PLUGIN_DEVIL_THREAT", minVersion, author, version, defaults)`. Read `Collection/AddOns/Details/core/plugins.lua`, `core/plugins_raid.lua` and how `Collection/AddOns/Details_TinyThreat/Details_TinyThreat.lua` handles SHOW, HIDE, sizes, stretch and options. Both files are read-only. `OpenOptionsPanel` opens our panel.
Own StatusBar rows under the plugin frame; height, font, size, outline, texture and spacing from the instance's `row_info` and refreshed on the same Details events. Rows = floor(height / (row height + 1)).
Order: holder first; then readable scaled descending, raw threat, then roster order; members without data are left out. If any member's scaled is secret, no sorting: known holder first, then roster order. Player always visible: takes the last row when cut off. The line under the player ("to aggro: gap, about N s") only when the player is not the holder, both values are readable and at least 4 rows fit; hide it before hiding a member that is above the threshold.
- gap = raw * (100 / scaled - 1), shown / 100; needs scaled > 0.
- time = (100 - scaled) / slope, slope from the player's readable scaled samples of the last 5 s, at least 2 s of samples, slope >= .5 per second, shown up to 99 s; samples cleared at target change, on a secret or absent sample, and when scaled falls by more than 5.
- threat per second (option, default off) from raw over 5 s, same clearing; difference to the holder (option, default off).
Class colour bars, own row with a visible 1-pixel border, tank/holder mark that is not colour only. Pets of the party (and of the player in a raid) follow with a pet mark.

## Updates

Events mark dirty: UNIT_THREAT_LIST_UPDATE, UNIT_THREAT_SITUATION_UPDATE, PLAYER_TARGET_CHANGED, GROUP_ROSTER_UPDATE, PLAYER_REGEN_DISABLED/ENABLED, UNIT_PET, PLAYER_ROLES_ASSIGNED, UPDATE_SHAPESHIFT_FORM, PLAYER_DEAD, PLAYER_ENTERING_WORLD. A driver that runs only in combat or test mode redraws at most every .2 s and at least every .5 s; target change redraws at once. Event unit tokens can be secret: do not compare or index them.
In a raid: player, current holder and the five highest are read every pass, the others eight per pass in turn. With the plugin window hidden, a damage dealer reads only the player; a tank still reads the others.
No garbage per pass beyond reused tables.

## Settings and diagnostics

`DevilForever_ThreatMeterDB = {schema = 1, settings = {...}, diag = {...}}`; wrong types are replaced by defaults, unknown keys kept. Options panel in Korean (enUS otherwise), opened from the Details plugin gear and `/dfthreat`: warnings, threshold (60-95), strength, tint, sound, role (auto / tank / damage), per second, difference, test button.
Diag: every 2 s in combat, per context `solo|party|raid / instance type / boss|elite|normal`, counts of readable / secret / absent / error for each of isTanking, status, scaled, raw threat (player and first other member) and UnitThreatSituation; whether `SetValue` and `SetAlphaFromBoolean` accepted a secret (ok / error text, itself checked for secret). Nothing else is saved: no names, GUIDs or numbers from threat calls. Client version and build once.

## Tests — `Collection/tests/threatmeter/run.py`

lupa Lua 5.1 like `tests/detailslayout/run.py`. The fake secret must fail on comparison, arithmetic, concatenation, length, call, index and use as a key where Lua 5.1 allows it (userdata or table with metamethods), and boolean tests of it must be caught through a checking `issecretvalue` log or by static scan, since plain truthiness cannot fail; say in the work log what the fake cannot catch. Drive real events through the real files.
Cases: 0, 77.9, 78, 79.9, 79.99, 80, 99.9, 100; hysteresis; every readable/secret/absent combination of the five returns; every reset; roles; other tank holding; solo; 1/5/40 members with pets; own row pinned; hidden window still warns; time estimate clearing; no-copy check against the four sources (no 6 consecutive identical non-trivial lines).

## Not yours

`DevilForever_DetailsLayout`, `install.json`, `extract.py`, manifests, Registry, Details, Details_TinyThreat, the game folder, plans, ledgers, commits. They follow in Phase 38.2.

## Work log

`Claude/results/handoffs/phase38/iter_1/work_log.md`, one section per step: files read with line ranges, decisions, commands with the deciding output line only, open questions under "Decision queue".
