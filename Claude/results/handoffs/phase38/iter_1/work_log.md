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

## Step 114 — Alert, test mode, their tests

### Files read (judgement basis)

| File | Lines |
|---|---|
| Brief "Drawing" section (already read whole in Step 113, same session) and the master's Step 114 message | — |
| `$TEMP/claude_wfdoc/SimpleStatusBarAPIDocumentation.lua` | 206-380 (setters list), 219-227 SetFillStyle, 242-250 SetOrientation, 262-270 SetReverseFill, 282-294 SetStatusBarColor |
| `$TEMP/claude_wfdoc/SimpleFrameAPIDocumentation.lua` | 1134-1156 SetAlpha / SetAlphaFromBoolean; name search for CreateTexture, CreateFontString, EnableKeyboard, SetFrameStrata, SetFrameLevel, SetIgnoreParentAlpha, SetShown |
| `$TEMP/claude_wfdoc/SimpleTextureBaseAPIDocumentation.lua`, `SimpleRegionAPIDocumentation.lua` | name search SetColorTexture (403), SetVertexColor (191), SetAlpha (123) |
| Own Step 113 files `Main.lua` 1-70 before editing | |

### Files written

- `Collection/AddOns/DevilForever_ThreatMeter/Alert.lua` (new): root on UIParent (HIGH, mouse and keyboard off). DANGER and RED layers, each a wrapper (plain alpha or SetAlphaFromBoolean) with an inner frame holding the parts and the pulse. DANGER: StatusBar tint plus base bands over [threshold-.1, threshold], growing bands over [threshold, 100] filling inward. RED: textures (tint plus 7% bands), strong pulse 2 s then faint, faint only for a secret flag. Strength and tint settings, sound (off by default, readable transitions, 3 s gap), test caption. `Draw(result)`, `Reset()`, `SetTestCaption(on)`.
- `DevilForever_ThreatMeter.toc`: `Alert.lua` before `Main.lua`.
- `Locale.lua`: TEST_CAPTION and sample row names (enUS and koKR).
- `Main.lua`: `TM.Test` (sample rows in Reader shape: rows, count, player, holderIndex), the test pass branch, `TM:SetTestMode(on)` (refused in combat, ends at PLAYER_REGEN_DISABLED), reset reason "test".
- `Collection/tests/threatmeter/run.py`: widget stub (secret accepted only by SetValue and SetAlphaFromBoolean; `SV(x)` = secret with a hidden value the stub client can draw) and nine Alert/test-mode checks.

### Commands (deciding line only; raw output in scratch `C:\Users\lksz1\AppData\Local\Temp\claude\s\959111521408\scratchpad\run114.H5av`)

| Command | Deciding line |
|---|---|
| `python -I Collection/tests/threatmeter/run.py` | exit=0, 21 PASS lines (Step 113's 12 plus 9 new) |
| same, edges | `PASS edges: ... (24 cases)` |
| same, frames | `PASS no frames, textures or animation groups created per pass (24 made once)` |
| `python -I Collection/tests/detailslayout/run.py` | exit=0 |
| mutations (scratch `mut114.*`): pulse on the wrapper / bars not emptied on hide / orange not inverted under a secret RED | caught by `check_alert_pulse`+flag+leftovers / flag+leftovers / flag |

### Decision queue (my own choices)

1. Test mode DANGER rises from the threshold setting to 99 (80 to 99 at the default threshold), so the bars always fill from empty.
2. Alphas at strength 1: DANGER bands .45, RED bands .6 (tints .10 and .13 from the brief). Pulse: strong alpha 1 to .3 over .25 s, faint 1 to .7 over 1.2 s, both bouncing.
3. Sounds: kit 8959 for RED, 12889 for DANGER, channel Master. Test mode follows the sound setting too.
4. Bands of the same layer overlap at the screen corners (corners slightly brighter).
5. Band thickness = share × `UIParent:GetHeight()`, rechecked on every draw, so a UI scale change takes effect at the next pass.
6. Caption sits 120 UI units below the screen top.
7. Going from a secret flag back to a readable state uses a plain `SetAlpha`. I assume this replaces the alpha the client drove (the documents tag both with `SecretArgumentsAddAspect`).

### Not verifiable here

- `EnableMouse`, `CreateAnimationGroup` / Alpha animations, `SetPoint` / `SetAllPoints` / `SetWidth` / `SetHeight` are not in the local document set; the stub follows their usual behaviour.
- Whether the client's StatusBar draws a secret value inside the narrow [threshold-.1, threshold] range as the stub does, and the real look at 3840x2160 (Step 119 test mode on screen).
