# Work log — Phase 38.1 implementation (bada-a2-coder)

## Step 113 — Reader, Judge, Settings, Locale, Main (part), tests first half

### Files read (judgement basis)

| File | Lines |
|---|---|
| `Claude/results/handoffs/phase38/brief.md` | 1-89 (whole) |
| `Claude/plans/2026-12-22-threat-meter-phase38.1-세부계획.md` | 1-15 (whole) |
| `Claude/plans/2026-12-22-threat-meter-plan.md` | 1-262 (whole) |
| `Claude/results/handoffs/phase38/SESSIONS.md` | whole |
| `$TEMP/claude_wfdoc/SecretPredicateAPIDocumentation.lua` | 1-445 (whole) |
| `$TEMP/claude_wfdoc/UnitDocumentation.lua` | 600-640 UnitAffectingCombat, 760-790 UnitCanAttack, 905-935 UnitClass, 1080-1120 UnitDetailedThreatSituation, 1185-1260 UnitExists/UnitGUID, 1310-1335 UnitGroupRolesAssigned, 1925-1950 UnitIsDeadOrGhost, 2405-2430 UnitIsUnit, 2485-2510 UnitName, 3275-3300 UnitThreatSituation; event names by search (PLAYER_TARGET_CHANGED, UNIT_PET, UNIT_THREAT_LIST_UPDATE, UNIT_THREAT_SITUATION_UPDATE) |
| `$TEMP/claude_wfdoc/SimpleRegionAPIDocumentation.lua` | 134-145 SetAlphaFromBoolean |
| `$TEMP/claude_wfdoc/SimpleFrameAPIDocumentation.lua` | 1145-1156 SetAlphaFromBoolean |
| `$TEMP/claude_wfdoc/SimpleStatusBarAPIDocumentation.lua` | 229-240 SetMinMaxValues, 355-365 SetValue |
| Sources (read-only): `ThreatClassic2/core/core.lua` | 795-840 (tank stance / Righteous Fury behaviour) |
| Sources (read-only): `NotMyAggro/Threat.lua` | 1-200 (secret-first reading, tank roles) |
| `Collection/AddOns/ForeverUnitFrames/Elements/ThreatBar.lua` | 45-60, 130-150 (GetShapeshiftFormID ids in use on this client) |
| `Collection/tests/detailslayout/run.py` | 1-497 (whole, harness pattern) |
| `Collection/tests/core/run.py` | 1-30, 771-830 (genregistry case) |
| `Collection/AddOns/DevilForever_DetailsLayout/DevilForever_DetailsLayout.toc`, `Layout.lua` | toc whole, Layout 1-40 (conventions) |
| `Collection/AddOns/Details_TinyThreat/*.toc` | whole |

### Files written

- `Collection/AddOns/DevilForever_ThreatMeter/DevilForever_ThreatMeter.toc` — lists only Locale, Settings, Reader, Judge, Main.
- `.../Locale.lua` — creates the global table; enUS and koKR (title, plugin name, role labels).
- `.../Settings.lua` — spec, Load (repair), Get, Set (fires `TM:OnSettingChanged`).
- `.../Reader.lua` — secret test, kinds r/s/a/e, roster (party/raid/pets), per-row threat, target's target, identity and role, raid schedule, `HolderOf`, `OnList`, player role, player dead.
- `.../Judge.lua` — stages, hysteresis, damage and tank rules, resets, transitions.
- `.../Main.lua` — events, dirty flag, driver (.2 / .5 s), `TM:Reset`, `TM:Pass`, `TM:UpdateDriver`, `TM:OnSettingChanged`.
- `Collection/tests/threatmeter/run.py` — first half (load, threshold, combinations, aggro elsewhere, roles, tank, resets, solo, driver, raid reads, garbage, static).

### Module boundaries for Steps 114-116

- Alert: `TM.Alert:Draw(result)` each pass, `TM.Alert:Reset(reason)` on every reset. `result` = `TM.Judge.out` (fields documented at its top: stage, red/redFlag/redInvert, danger/dangerValue/dangerSecret, redStarted/dangerStarted, role).
- Meter: `TM.Meter:Draw(Reader, result)`, `TM.Meter:IsShown()` (decides whether others are read and whether inactive passes read), `TM.Meter:Reset(reason)` (sample clearing at target change).
- Diag: `TM.Diag:Reset(reason)` hook exists; per-field kinds are on each row (`tankingKind`, `statusKind`, `scaledKind`, `rawKind`, `Reader.situationKind`, value "e" = error).
- Test mode: `TM.testMode` + `TM:UpdateDriver()`; Pass has no test branch yet.
- Reset reasons: target, targetdeath, combat, group, role, option, death, world.

### Commands (deciding line only; raw output in scratch `C:\Users\lksz1\AppData\Local\Temp\claude\s\959111521408\scratchpad\run113.JoTh`)

| Command | Deciding line |
|---|---|
| `python -I Collection/tests/threatmeter/run.py` | exit=0, 12 PASS lines (last: `PASS static: 40 client calls and pcall results checked`) |
| same, mixed-value case | `PASS mixed values: 983 cases` |
| same, garbage case | `PASS garbage: 0.047 KB over 200 raid passes of 41 rows` |
| `python -I Collection/tests/detailslayout/run.py` | exit=0 |
| `python -I Collection/tests/core/run.py` | `lupa=2.8 cases=111 passed=110 failed=1` — `FAIL genregistry_output_matches_file` |
| genregistry build (diagnosis) | `RegistryError: folder DevilForever_ThreatMeter is neither in the manifest collection nor third_party section` |
| mutation check (scratch copies `mut.bQoJ`: m1 compares a secret scaled, m2 treats a secret isTanking as truthy) | m1 `attempt to compare number with userdata`; m2 caught by the oracle assertion only |

### What the fake secret cannot catch

Lua 5.1 lets a userdata pass a truthiness test, `==`/`~=` against a value of another type, `type()`, `rawequal`, `select('#')` and use as a table key without any metamethod. These are covered only indirectly: the issecretvalue log (every secret a stub hands out, except raw % and event units, must be checked before the pass ends), a scan of every table under the addon global and the saved variables (no secret key; no secret value outside `tankingSecret`, `scaledSecret`, `rawSecret`, `nameSecret`, `redFlag`, `dangerSecret`; none at all after a reset), a static scan (client calls only through `pcall`/`ask`/`askNumber`/`type(`; first use of every pcall result is `secret(` or `*Kind(`), and the expected-result oracle (the m2 mutation shows a truthiness misuse is caught there, not by the fake). The fake is not evidence of the client's behaviour.

### Decision queue (my own choices, open for the master)

1. Damage RED from `UnitThreatSituation("player") >= 2` applies whenever it is readable, also with an attackable target on the list. The brief names only "no attackable target or not on our list"; the master plan (line 129) says aggro from a non-target mob always shows RED. I followed the plan.
2. Stance: `GetShapeshiftFormID()` in {5, 8, 18}. The function is not in the local client documents; the ids are the ones the shipped ForeverUnitFrames uses on this client (also used by PitBull4 and WeakAuras). When the function is missing: `GetShapeshiftForm()` index 2 for warriors, 1 for druids (ThreatClassic2 behaviour). `C_UnitAuras.GetPlayerAuraBySpellID` is also not in the local document set; it is called in `pcall`.
3. Member role states: TANK or main tank = tank; HEALER/DAMAGER = non-tank; NONE or no answer = "none"; secret or error = "unknown". "May be a tank" (secret isTanking path) counts tank and unknown, not none. A tank that held and lost: RED unless the holder is a known tank (a NONE or unknown holder shows RED). Never held: RED only for a readable non-tank holder (NONE holder: no RED).
4. Pets: role unknown, never counted as a possible tank, a pet holding after the tank held shows RED. The master plan's source table mentions NKThreat switching the warning off for pets; the brief does not, so I did not.
5. Held targets: readable GUIDs held during this combat are remembered across target changes (tab back to a lost mob shows RED again); cleared by every reset except target change and target death; target death drops that GUID. With a secret GUID the memory lasts until the next target change.
6. Raid slot whose comparison with "player" is secret or refused: left out, `rosterSure = false`; if no slot is the player, the player row goes first.
7. "Five highest" read every raid pass excludes the player and the holder (both read anyway).
8. Raid rows not read in a pass keep their last values (secret draw fields included) until read again; every reset clears them.
9. Passes while warnings are closed (solo, dead, option off, not in group) read nothing unless the meter reports shown.
10. Extra reset reason "world" at PLAYER_ENTERING_WORLD; extra event ADDON_LOADED for the saved variables.
11. Settings: numbers out of range are clamped (wrong types and NaN/inf replaced by the default); strength range .25-2, default 1, my choice; threshold not rounded.
12. Combat state comes from PLAYER_REGEN_DISABLED/ENABLED (and `InCombatLockdown()` at world entry); `UnitAffectingCombat` is not called.
13. A secret status without isTanking gives no RED (SetAlphaFromBoolean needs the boolean).
14. A tank without an attackable target gets no warning.
15. `SetAlphaFromBoolean` documents its alpha arguments as `SingleColorValue` with defaults 255 / 0; whether the scale is 0-1 or 0-255 must be settled in Step 114.
16. Deferred to later steps: `/dfthreat`, no-copy check against the sources, test mode.

### Not verifiable here

- Real client behaviour of secret values, `GetShapeshiftFormID`, `GetPartyAssignment`, `C_UnitAuras.GetPlayerAuraBySpellID` on 1.60.1.
- `core/run.py` `genregistry_output_matches_file` fails because the new folder is not in the manifest; registering it is Phase 38.2 (not mine).
