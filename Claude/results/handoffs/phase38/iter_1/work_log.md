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

## Step 115 — Meter (Details RAID plugin), tests

### Files read (judgement basis)

| File | Lines |
|---|---|
| `Collection/AddOns/Details/core/plugins_raid.lua` | 1-646 (whole) |
| `Collection/AddOns/Details/core/plugins.lua` | 1-896 (whole) |
| `Collection/AddOns/Details_TinyThreat/Details_TinyThreat.lua` | 1-1023 (whole) |
| `Collection/AddOns/Details/functions/events.lua` | 1-140, 140-260, 255-409 (whole across reads) |
| `Collection/AddOns/Details/classes/class_error.lua` | 1-28 (whole) |
| `Collection/AddOns/Details/classes/class_instance.lua` | 88-105 InstanceCall, 1160-1170 GetInstance, 1196-1199 GetId, 1430-1440 IsAtiva, 2680-2700 GetSize, 3541-3546 ChangeIcon |
| `Collection/AddOns/Details/classes/include_instance.lua` | 272-360 (row_info defaults) |
| `Collection/AddOns/Details/boot.lua` | 25 (realversion), 860-872 (`__index`) |
| `Collection/AddOns/Details/frames/window_options2_sections.lua` | 2318-2335 (how the gear calls OpenOptionsPanel) |
| `Collection/AddOns/Details/core/parser.lua` | 7640-7650 (IsInCombat) |
| search: senders of DETAILS_INSTANCE_* and DETAILS_OPTIONS_MODIFIED in `frames/window_main.lua`, `functions/events.lua` | |

### Files written

- `Collection/AddOns/DevilForever_ThreatMeter/Meter.lua` (new). It creates the plugin with `Details:NewPluginObject("DevilForever_ThreatMeterPlugin")` at load and installs it at PLAYER_LOGIN (the ADDON_LOADED call that NewPluginObject makes) through `Details:InstallPlugin("RAID", ...)`. An error table, a taken name or a raised error is reported once and nothing more is registered. Then it registers SIZECHANGED, ENDRESIZE, STARTSTRETCH, ENDSTRETCH and OPTIONS_MODIFIED. Only `OnEvent`, `OnDetailsEvent` and `OpenOptionsPanel` are set on the plugin object.
  - Layout uses the instance size and `row_info` (height, font through LibSharedMedia with the `*_file` fallback, size, outline, texture, `space.between`). Rows = floor(height / (row height + spacing)).
  - Rows are our own StatusBars with mark, name, value, percent, per-second and difference texts and a 1-pixel border. Columns are measured with a probe font string.
  - Order: holder first, then readable scaled, then raw, then roster order. With any secret scaled there is no sort. The player is pinned to the last member row.
  - The "to aggro" line follows the brief's rules. Time and per-second samples per row are kept in fixed rings of 40.
  - `IsShown()` = plugin frame visible. `Draw(source, result)`, `Reset()`, `Layout()`.
- `.toc`: `Meter.lua` before `Main.lua`.
- `Locale.lua`: TO_AGGRO, TO_AGGRO_TIME, PLUGIN_DESCRIPTION, INSTALL_ERROR (enUS, koKR).
- `Reader.lua`: one line, `rosterVersion` incremented in BuildRoster.
- `Main.lua`: test pass sets the sample player's raw and bumps its `readPass`.
- `Collection/tests/threatmeter/run.py`:
  - Details stack: stub tables plus the real `class_error.lua`, `functions/events.lua`, `core/plugins.lua`, `core/plugins_raid.lua` (whole files) and five `class_instance.lua` functions.
  - Widget stub extended: OnShow/OnHide, parent visibility, fonts, formatted text with secret arguments, string width 0.55 em per byte.
  - Client-style `xpcall` with arguments; ten meter checks.

### Impact map of the two small edits outside Meter.lua

| Place | Change | Effect |
|---|---|---|
| `Reader:BuildRoster` | new field `rosterVersion` | read only by `Meter` addSample (samples restart when tokens may name other players); no other reader of Reader fields changes |
| `Main.lua` testPass | player sample `raw` follows the test value, `readPass` + 1 per pass | Meter samples in test mode; Alert and the test-mode checks unchanged (check_test_mode passes) |

### Commands (deciding line only; raw output in scratch `C:\Users\lksz1\AppData\Local\Temp\claude\s\959111521408\scratchpad\run115.fTxy`)

| Command | Deciding line |
|---|---|
| `python -I Collection/tests/threatmeter/run.py` | exit=0, 31 PASS lines |
| same, sizes | `PASS sizes: 403x200 30/22 -> 6 rows, 269x126 21/15 -> 5, 202x92 16/11 -> 5 ... (16 cases)` |
| same, meter garbage | `PASS meter garbage: 0.000 KB over 400 shown-window raid passes after the sample rings filled` |
| `python -I Collection/tests/detailslayout/run.py` | exit=0 |
| garbage bisection (scratch `gc115.*`) | 99 KB came only from addSample filling the 40-slot rings for 41 rows (one time); 0 KB at steady state |
| mutations (scratch `mut115.*`): no pinning / sort inverted / pct not cleared on reuse | caught by members+stale / members+secret+stale / stale |

### Decision queue (my own choices)

1. Row count and placement use `row_info.space.between` (default 1, which equals the brief's "+ 1").
2. Marks, not colour only: holder = `Interface\GroupFrame\UI-Group-MainTankIcon`, other tank = LFG role icon (tank coords), pet = `Interface\Icons\Ability_Hunter_Pet_Wolf`. Plugin icon `Ability_Warrior_DefensiveStance`, min Details version 1, author "DevilForever", default saved table `{}`.
3. The player row is always listed (even without data). The line also shows when nobody holds the target (e.g. alone with the window shown).
4. Time estimate: slope = (newest - oldest scaled) / span over the samples of the last 5 s (endpoint slope, not a regression), rounded to the nearest second. A sample needs both scaled and raw readable; a raw decrease also clears.
5. Per-second and difference are per row. Column fit: when the name would drop below 4 × font size, the difference column goes first, then per second, then the value column. With both extras on at the three standard sizes the difference column is hidden.
6. Numbers: raw / 100 with `%.3g` and k / M.
7. End of stretch restores strata HIGH (the strata NewPluginObject gives), not MEDIUM as Tiny Threat does.
8. The "to aggro" line takes one of the window's rows.
9. A failed install prints one chat line (`print`).

### Not verifiable here

- Real glyph widths: the no-overlap check uses the stub's 0.55 em per byte model, so truncation on the real client must be checked on screen.
- The three mark texture paths on 1.60.1.
- Details functions not loaded (EnableRaidMode, the fader, window snapping): the test uses `RaidTables:switch` directly.

## Step 116 — Meter fixes, Options, Diag, locales, slash, no-copy check

### Files read (judgement basis)

| File | Lines |
|---|---|
| Master's Step 116 message (three Meter defects, Options/Diag contract) | — |
| Own `Meter.lua` 40-180 (short, newText, newRow, fitColumns, configureRow) before editing | |
| `$TEMP/claude_wfdoc/SimpleFrameAPIDocumentation.lua` | 245-258 EnableKeyboard (`IsProtectedFunction = true`), 1420-1440 SetPropagateKeyboardInput (`HasRestrictions`); name search for RegisterForDrag 1054, SetClampedToScreen 1207, SetMovable 1405, StartMoving 1548 |
| `$TEMP/claude_wfdoc/SimpleFontStringAPIDocumentation.lua` | name search SetShadowColor 620, SetShadowOffset 633 |
| `!DevilForever_Core/Presets.lua` 436, `Profiles.lua` 121 | GetAddOnMetadata lookup pattern used in this collection |

### Fixes (master's list) and one more defect I found

| Defect | Fix |
|---|---|
| `short()` printed `1e+03` from 999.5 | unit chosen where three significant digits round up: k from 999.5, M from 999,500, G from 999.5 M; under .005 → 0 |
| White text on light class bars | every row text gets a black shadow (1, -1); the outline still comes from `row_info.textL_outline` via SetFont |
| "to aggro" line confined to the name column | `placeName(row, wide)`: the line spans the row minus padding; a member paint restores the name column; Layout resets it |
| (mine) `Alert.lua` called `EnableKeyboard(false)`, which the client documents as a protected function; Alert builds its frames lazily during combat | call removed (frames do not take keyboard input by default); the test stub now raises on any EnableKeyboard call |

Impact map:

| Place | Effect | Check |
|---|---|---|
| `short` users: value column, per-second, difference, line gap | all four texts | check_meter_fixes over the 7 numbers in each |
| `newText` | name, value, pct, perSecond, difference of every row | shadow on every text, outline both ways |
| `placeName` | configureRow, paint, paintLine | line width = row width - 2 pad; member restores x and width |
| Alert `quiet` | root, two wrappers, two inners, nine bars | all alert checks pass with the raising stub |

### Files written

- `Collection/AddOns/DevilForever_ThreatMeter/Options.lua` (new):
  - Panel `DevilForever_ThreatMeterOptions` (named so UISpecialFrames closes it with Escape), DIALOG strata, movable, clamped.
  - Controls: warnings checkbox; threshold slider 60-95 step 1; strength slider .25-2 step .05 (shown as %); tint, sound, per-second and difference checkboxes; role auto / tank / damage as three exclusive boxes; test start/stop button; reset to defaults; close button.
  - Changes apply at once through `Settings:Set`. In combat the test button is disabled and a line gives the reason; the panel refreshes on PLAYER_REGEN_DISABLED/ENABLED.
  - `Options:Open()`, `Options:Toggle()`, `/dfthreat` (toggles).
- `Collection/AddOns/DevilForever_ThreatMeter/Diag.lua` (new):
  - `diag = {current = set, previous = set}`; set = `{addon, build, contexts, display}`. A new addon version or client build moves current to previous (one kept) and starts a new set. Damaged contexts and counts are repaired.
  - Context key `solo|party|raid` / instance type (none, party, raid, pvp, arena, scenario, other, unknown) / boss (worldboss or level -1), elite (elite, rareelite), normal, unknown.
  - Fields: player and first other member isTanking / status / scaled / raw, and UnitThreatSituation; counts readable / secret / absent / error, plus samples.
  - Sample every 2 s in combat from the pass, with its own three calls (player, first other member, situation). No second raid read, and a hidden meter makes no difference.
  - Display checks once per session on hidden widgets made at load: SetValue with a secret scaled value, SetAlphaFromBoolean with a secret isTanking. The result is "ok", "secret" when the error text is secret, or the error text cut to 120 characters. The widgets are emptied afterwards.
- `Locale.lua`: options and test strings (28 keys in both locales).
- `.toc`: Options.lua, Diag.lua before Main.lua.
- `Reader.lua`: exports `NumberKind`, `BooleanKind` (used by Diag).
- `Main.lua`: Diag:Load at ADDON_LOADED, Diag:Tick in combat passes after the roster build, meter relayout when per-second or difference changes.
- `Meter.lua`: the three fixes above. `Alert.lua`: EnableKeyboard removed.
- `Collection/tests/threatmeter/run.py`: options, saved settings, locales, diag, saved-table privacy, meter fixes, no-copy check. Stub additions: CheckButton/Slider/Button behaviour, `Click`, UISpecialFrames + CloseSpecialWindows, GetBuildInfo, C_AddOns.GetAddOnMetadata, GetInstanceInfo, UnitClassification, UnitLevel, raising EnableKeyboard. The three read-count tests stub out Diag.Tick so its calls are not counted there.

### Commands (deciding line only; raw output in scratch `C:\Users\lksz1\AppData\Local\Temp\claude\s\959111521408\scratchpad\run116.t9eW`)

| Command | Deciding line |
|---|---|
| `python -I Collection/tests/threatmeter/run.py` | exit=0, 38 PASS lines |
| same, no copy | `PASS no copy: 9 own files against 182 source Lua files, no 6 consecutive identical non-trivial lines` |
| same, locales | `PASS locales: koKR and enUS have the same 28 keys` |
| same, static | `PASS static: 54 client calls and pcall results checked` |
| `python -I Collection/tests/detailslayout/run.py` | exit=0 |
| no-copy matcher self-test (NotMyAggro `Threat.lua` against itself) | `self hits 591` (the matcher finds copies) |

### Decision queue (my own choices)

1. New globals beyond the brief's two:
   - the panel name `DevilForever_ThreatMeterOptions`, needed for Escape through UISpecialFrames (`SetPropagateKeyboardInput` has restrictions and `EnableKeyboard` is protected);
   - `SLASH_DFTHREAT1` (with `SlashCmdList.DFTHREAT`), which is how the client registers a slash command.
2. `/dfthreat` toggles the panel; it takes no sub-commands.
3. Strength slider .25-2 in steps of .05, shown as percent; threshold in steps of 1.
4. Panel controls are built without client templates for sliders (own Slider with thumb texture). Check boxes, buttons and the close button use `UICheckButtonTemplate`, `UIPanelButtonTemplate` and `UIPanelCloseButton`.
5. Diag counts the first other non-pet member of the roster; solo contexts have no "other" fields.
6. Diag context mob kind from `UnitClassification("target")` and `UnitLevel("target") == -1`.
7. A display error text is saved only as "secret" or its first 120 characters.
8. Saved-table privacy scan: names, GUID and threat numbers (scaled, raw and raw / 100) are absent. Status values 0-3 are not part of that scan because they collide with small counts.

### Not verifiable here

- The templates and textures on 1.60.1, the panel's look, and Escape handling by the real client.
- `GetInstanceInfo`, `UnitClassification`, `UnitLevel` and `GetBuildInfo` return shapes on this client (the stub follows the usual order).
- Whether the real client accepts a secret in `SetValue` and `SetAlphaFromBoolean` from a hidden widget. This is exactly what Diag records in play (Step 120).
