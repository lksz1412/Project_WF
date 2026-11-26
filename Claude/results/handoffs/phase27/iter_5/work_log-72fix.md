# work_log — Phase 27 Step 72 fix (C1, dispel border on Forever) — work A (bada-a2-coder)

## Step 72 fix

Order: master message (same session as Step 76 work A). The earlier Step 72 A session ended; I continue its work. Everything below is my (work A) reading and choice unless a source is named.

### Read (files · line ranges)

- `iter_5/audit_log-72.md:1-53` · `TRIAGE_phase27.md:1-12`, `:162-170` (Step 72 section) · `brief-72.md:1-37` · `iter_4/work_log-60.md:1356-1453`.
- `PitBull4/Modules/Aura/Forever.lua:1-409` (whole) · `Highlight.lua:1-206` (whole) · `Update.lua:1-1083` (whole).
- `PitBull4/Modules/Aura/Aura.lua:1-90` (`GetAccessibleAuraDataByIndex`), `:131-140` (ClearFrame) · `PitBull4/Main.lua:1805-1840` (`HasRestrictedUnitData`) · `Modules/Aura/load.xml` (Highlight → Update → Forever order) · `Options.lua:351-371` (`@B`, `@D`), `:1245-1253` (`&D`), `:1660-1700` (`!F`, `!G`, `!H`).
- Secret-safe path in this client's addons: `ForeverUnitFrames/Elements/Dispel.lua:1-322` (whole), `ForeverUnitFrames/Raid/CellAuras.lua:1-20`, `ForeverUnitFrames/Elements/AuraContainers.lua` grep (template name `:12`), `Grid2Options/modules/statuses/StatusAuras.lua:15-90`, `Grid2/modules/StatusAuras.lua:90-115`, `Quartz/modules/BuffContainer.lua:700-730`.
- Tests: `tests/pitbull4runtime/run.py:1-955` (whole) · `tests/layoutv2/run.py:85-125`, `:365-440`, `:575-590` · `tests/pitbull4/run.py:30-40`, `:140-180`.
- Docs: `data/feature-map.md:45-49` · `install/설치안내.md:66` · `codex-briefs/phase27-game-check.md:166-172` (§18).
- Tools: `tools/patches.py:47-102` (already read in Step 76).

### Finding (my reading, matches C1)

`Update.lua:871-874`: on Forever `UpdateNativeDebuffs` (`Forever.lua:246-248`) returns true for every layout without a debuff filter, so `get_aura_list` (the only caller of `HighlightFilter` for debuffs, `Update.lua:216-217`) never runs for debuffs and the iterator (`:879-884`) runs only when debuffs are off. `SetHighlight` (`:889`) always gets no result.

### Secret-safe path (evidence)

- `ForeverUnitFrames/Elements/Dispel.lua:7-18`: a `CustomAuraContainerTemplate` container with one group, filter `HARMFUL|RAID` ("harmful auras the player can dispel"), one slot; its button carries textures registered with `AddDispelTypeTexture` (style PreserveAsset, colour curve); "The client shows the button, and with it the ring, only while such a debuff exists, and colours the edges … in combat too. Nothing is read by the addon." Implementation `:159-208`.
- `Grid2Options/modules/statuses/StatusAuras.lua:71` (debuff filters): `["filter;RAID"] = "Dispellable be me"`; `ForeverUnitFrames/Raid/CellAuras.lua:9-10` same meaning.
- PitBull4's own Forever file already uses `AddDispelTypeTexture(border, {style = "PreserveAsset", showAlways = true, customDispelColorMap = color_map})` for aura icon borders (`Forever.lua:105-106`).
- Tier: established from addon code written for this client (three addons agree). The client source itself is not in the repo (`Forever.lua:36-37` says the same). Not seen in game.

### Impact map (before change)

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| `Update.lua` `UpdateAuras` `:845-891` (debuff branch `:870-885`, finish `:887-890`) | ★ callers/callees (code) | full read | fix | the native branch must still feed the highlight: readable iterator out of the restricted state; native ring otherwise |
| `Update.lua` `ClearAuras` `:834-843` | ★ callers (code) | full read | fix | must clear the new native highlight container with the other native containers (called by `ClearFrame` `Aura.lua:131-136`, `Skin.lua:18`) |
| `Forever.lua` native path `:244-346` (`update_native`, `UpdateNativeBuffs` restricted check `:253-254`) | ★ callees (code) | full read | fix | new `UpdateNativeHighlight` / `ClearNativeHighlight`; restricted predicate shared with buffs (same expression); `OnDisable` `:404-409` clears it too |
| `Forever.lua` `style_button` colour map `:99-106` | ★ same value | full read | fix (refactor) | the type colour map is shared by icon borders and the new ring (one builder) |
| `Forever.lua` `settings_changed` / `aura_event_units` `:19-39` | ★ same rule | full read | check only | the ring reuses the same change/refresh rules as the debuff container |
| `Highlight.lua` texture paths `:10-12`, `SetHighlight` `:172-205`, iterator `:85-110`, `HighlightFilter` `:115-153` | ★ callees | full read | fix (export paths only) | the ring uses the same textures by style; `SetHighlight` and the iterator unchanged (iterator = readable debuffs, skips secret entries `:93-100`) |
| `HighlightFilterIterator` reads `frame.unit`; native path uses `frame.best_unit or frame.unit` | ★ producers (input shape) | full read | check only | unchanged upstream behaviour for the readable path |
| `Aura.lua` `GetAccessibleAuraDataByIndex` `:40-61` | ★ callees | full read | check only | returns `nil, true` for secret entries: in the restricted state the iterator finds nothing |
| `Options.lua` `!H` = `!F` & `&D` (`:1680-1686`) | ★ same rule | read | check only | the native ring stands for exactly this filter coloured by type; any other highlight filter stays on the readable path |
| `Presets/{fhd,qhd,uhd}.lua` highlight values, `V2.lua` catch-up | ★ producers (stored config) | Step 72 log + layoutv2 asserts `:105`, `:581-586` | check only | values `{"!H","","",""}`, `{true,false,false,false}`, `border` — the shape the native check accepts; no change |
| `patches/PitBull4.patch` | ★ generated twin | `patches.py` | fix (regenerate) | Update.lua / Forever.lua / Highlight.lua are fork files recorded in the patch |
| `tests/pitbull4runtime/run.py` | ★ locking tests | full read | fix (add case) | no case runs `UpdateAuras` with highlight today; add one running Highlight.lua + Update.lua + Forever.lua |
| `tests/layoutv2/run.py` `aura_bands` `:373-414` (asserts 2 containers after `UpdateNativeBuffs`/`UpdateNativeDebuffs`) | ★ locking tests | read | check only | it calls those two directly, not `UpdateAuras`: the ring container is not made there |
| `tests/pitbull4/run.py` (patch reproduces copy, loaded files) | ★ locking tests | read | check only | run after the patch is regenerated (wrapper: upstream from the main checkout) |
| `tests/firststart`, `tests/core` | locking tests | brief | check only | run |
| check list `phase27-game-check.md` §18 해제 테두리 `:171` | ★ readers (user) | read | fix | say what works out of / in combat |
| `data/feature-map.md:47` | ★ same claim | read | fix | same |
| `install/설치안내.md:66` | ★ same claim | read | fix | same sentence about the border |
| `iter_4/work_log-60.md` Step 72, `audit_log-72.md`, TRIAGE | record | — | no effect (record) | records |
| twin copies of `Forever.lua` elsewhere | ★ twin | grep `UpdateNativeDebuffs` over `Collection` | none | only the fork copy |
| `tests/install/verify_archives.py:188` (reads the install guide) | ★ readers | grep `설치안내` in tests/tools | check only | checks only the one-session lines, not this sentence |

### Changes

- `PitBull4/Modules/Aura/Highlight.lua`: exports the three highlight textures by style (`PitBull4_Aura.highlight_textures`); `SetHighlight` and the iterator unchanged.
- `PitBull4/Modules/Aura/Update.lua`:
  - `UpdateAuras`: keeps the native-debuff result (`native_debuffs`). After the debuff branch, `UpdateNativeHighlight(frame, db, native_debuffs)` (Forever only); when it returns false and debuffs are native with highlight on, `HighlightFilterIterator(frame, db, false)` feeds the readable debuffs to the highlight filters. `SetHighlight` follows as before.
  - `ClearAuras`: also `ClearNativeHighlight`.
- `PitBull4/Modules/Aura/Forever.lua`:
  - `type_color_map()` shared by the icon borders and the ring (`style_button` uses it; same map as before).
  - `restricted_now()` = the expression `UpdateNativeBuffs` used, now shared.
  - Native dispel border: `native_highlight_wanted` (every non-empty highlight filter is `!H` with colour by type), `style_highlight`, `initialize_highlight`, `clear_highlight` (hides once; later readable updates call nothing), `Aura:ClearNativeHighlight`, `Aura:UpdateNativeHighlight`. Container `CustomAuraContainerTemplate`, group `"dispel"` with filter `HARMFUL|RAID`, `maxFrameCount = 1`, 1×1 button without mouse; its texture = the highlight texture of `highlight_style` over the whole frame, ADD, alpha 0.75 (as `SetHighlight`), registered with `AddDispelTypeTexture(style "PreserveAsset", customDispelColorMap = type colours)`. Reconfigured only on settings/unit/level change; `UpdateAllAuras` on a new GUID, an aura event or a wacky unit (same rules as the debuff container). `OnDisable` clears it.
- `patches/PitBull4.patch` regenerated (only the three Aura files' sections changed).
- Test `tests/pitbull4runtime/run.py` case `aura_dispel_border_with_native_debuffs` — loads Highlight.lua + Update.lua + Forever.lua; the `!H` filter function is a stand-in with the Options.lua meaning (Filter.lua not loaded). Checks: readable Magic → border texture in Magic colour, no extra container; Curse / enemy → none; restricted + secret → Lua border deleted once, native container `HARMFUL|RAID` 1 slot enabled/shown on the unit, dispel texture = border texture over the frame, type colours; second restricted update → no reconfiguration; combat end → native hidden, readable border back, later readable updates touch nothing; other filter while restricted → no native, none; highlight off → none; `ClearAuras` hides it. Against HEAD's three files (copied to scratch) the case fails at its first border check (`got None`).
- Docs: check list §18 해제 테두리 split into 전투 밖 / 전투 중 (what draws it, what to look at, filter caveat); its last line 「위 셋」 → 「위 항목」 (five items above now — also Step 72 review minor 1, same lines); `data/feature-map.md:47`; `install/설치안내.md:66`.

### Decisions (mine)

1. Out of combat = readable path (master default): exact PitBull4 behaviour for any configured highlight filter.
2. Restricted state = native ring only for the collection's filter (`!H`, colour by type). The client's `RAID` = "dispellable by me" (evidence above), which is what `!H` (`!F` friend debuff and `&D` my class can dispel) means. No friend check on the ring: the player cannot dispel debuffs on a hostile unit, so the client should show none there (not seen in game).
3. Restricted with other filters = clear, not keep-last: the iterator still runs and skips secret entries (`Aura.lua:44-57`), so only readable debuffs light it; a result kept from before combat could show a debuff that is already gone.
4. Show/Hide/SetUnit of the container while restricted follows the existing native buff path (`UpdateNativeBuffs` creates and enables its container only while restricted). Restyling failures are caught (`pcall`) and retried, as `update_group` does.
5. `showAlways` is not passed for the ring (ForeverUnitFrames `Dispel.lua:166-168` does not pass it for its ring); the icon borders keep it.

### Commands (deciding lines; raw in `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s72f.dGxm/`)

| Command | Deciding line | Raw |
|---|---|---|
| before: `python -X utf8 Collection/tests/{pitbull4runtime,layoutv2,firststart,core}/run.py` | `cases=20 passed=20` · 46 PASS 0 FAIL · `30/30` · `110/110` | `before_*.txt` |
| before: `python -X utf8 Collection/tests/pitbull4/run.py` | rc=1 `cases=6 passed=4 failed=2` (FileNotFoundError: no `Collection/upstream` in this worktree) | `before_pitbull4.txt` |
| before: `python -X utf8 <scratch>/wrap/pitbull4_suite.py <worktree> D:/Projects/Project_WF` (my wrapper: same suite, `UPSTREAM` = main checkout's extracted v4.2.50, read only) | rc=0 `cases=6 passed=6 failed=0` | `before_pitbull4w.txt` |
| after: `python -X utf8 Collection/tests/pitbull4runtime/run.py` | rc=0 `lupa=2.8 cases=21 passed=21 failed=0` | `after_pitbull4runtime.txt` |
| `python -X utf8 <scratch>/wrap/old_check.py` (new case against HEAD's three files) | `old code: FAIL dispellable Magic debuff: border in the Magic colour: … got None` | — |
| after: `python -X utf8 Collection/tests/layoutv2/run.py` | rc=0 · 46 PASS · 0 FAIL | `after_layoutv2.txt` |
| after: `python -X utf8 Collection/tests/firststart/run.py` | rc=0 `cases=30 passed=30 failed=0` | `after_firststart.txt` |
| after: `python -X utf8 Collection/tests/core/run.py` | rc=0 `cases=110 passed=110 failed=0` | `after_core.txt` |
| after: `python -X utf8 <scratch>/wrap/pitbull4_suite.py <worktree> D:/Projects/Project_WF` | rc=0 `cases=6 passed=6 failed=0` (incl. `patch_reproduces_the_copy`) | `after_pitbull4w.txt` |
| `python -X utf8 Collection/tools/luacheck.py Collection/AddOns/PitBull4/Modules/Aura/Forever.lua …/Update.lua …/Highlight.lua` | rc=0 `checked=3 failed=0` | `luacheck.txt` |
| `python -X utf8 <scratch>/wrap/patches_run.py <worktree> D:/Projects/Project_WF verify --package PitBull4` (before regenerate) | rc=1 `body differs from the regenerated diff (run regenerate)` (expected: files already changed) | `patch_verify_before.txt` |
| `… regenerate --package PitBull4` (wrapper: `os.devnull="/dev/null"` per triage; upstream from the main checkout) | rc=0 `wrote Collection/patches/PitBull4.patch (339089 bytes)` · `git diff --stat` 179+/21− | `patch_regen.txt` |
| `… verify --package PitBull4` | rc=0 `OK patched PitBull4 PitBull4 (73 files, …)` · `verify patches=1 unmodified=0 failures=0` | `patch_verify.txt` |
| `python -X utf8 <s76 scratch>/wrap/build_plan.py <worktree> D:/Projects/Project_WF --variant pitbull4 --dry-run --out-dir <scratch>/out` | rc=0 · `patch-verify rc=1 lines=34 fail-lines=5` (all 5 = `WeakAuras*: upstream folder missing`, as in Step 76) · `dry-run folders=30 files=3460` | `build_pitbull4.txt` |
| same with `--variant fuf` | rc=0 · same 5 WeakAuras lines · `dry-run folders=32 files=3404` · no `out` folder written | `build_fuf.txt` |

### Post-edit check (call chain)

- `UpdateAuras` callers unchanged (`UpdateFrame`, timed filters, weapon enchants). `UpdateNativeHighlight` is reached only from it. Non-Forever clients have no such method (`Forever.lua:6` returns early), so behaviour there is unchanged.
- `layoutv2` `aura_bands` calls `UpdateNativeBuffs`/`UpdateNativeDebuffs` directly → still 2 containers (suite passes).
- Not run in game: the client drawing `HARMFUL|RAID` through `AddDispelTypeTexture` on PitBull4 frames is unverified → check list §18 전투 중.

### State to continue from

- Changed (not committed): `Collection/AddOns/PitBull4/Modules/Aura/{Forever,Update,Highlight}.lua`, `Collection/patches/PitBull4.patch`, `Collection/tests/pitbull4runtime/run.py`, `Collection/codex-briefs/phase27-game-check.md` (§18), `Collection/data/feature-map.md`, `Collection/install/설치안내.md`, this log (new).
- Open: none from the order. On a review report: open the quoted file:line, fix in place, regenerate the patch with the wrapper, rerun the table above.

### Decision Queue

1. The in-combat border needs a game check (§18 전투 중). Its basis is other addons' code for this client, not the client source.
2. Users who change PitBull4 highlight filters away from the collection default get no border while aura data is secret (decision 3). A wider native mapping (e.g. `!G` → `HARMFUL|DISPELLABLE`, a custom colour without type) is possible but outside this order.
3. Build and patch runs here depend on the main checkout's extracted upstream (read only) and still miss the MuscaAuras extract (5 WeakAuras lines) — same as Step 76 DQ1.

## Fix round 2 (re-check M1: ring set up at the wrong time)

Order: master message (TRIAGE_phase27.md 「Step 72 re-check 1」 `:172-174`, read). No compaction.

### Read

- `TRIAGE_phase27.md:172-174`.
- `D:/Projects/Project_WF/_local_only/claude-phase27/Collection/upstream/Forever_Unit_Frames-0.65.2/ForeverUnitFrames/Elements/Dispel.lua`: `diff -q` against `Collection/AddOns/ForeverUnitFrames/Elements/Dispel.lua` = same file; that copy was read whole (1-322) in round 1 and its in-combat behaviour re-read for this round: `:20-22`, `:174-186` (`apply` = anchors via `pcall`, frame level, `SetShown` — out of combat), `:188-208` (`build` out of combat), `:219-236` (`ensure`: in combat `later(frame)` = after combat), `:240-248` (`Style`: in combat `later`), `:251-267` (`Update`, runs in combat: `GetUnit`, `SetUnit` when the unit changed, else `UpdateAllAuras` for non-`UNIT_AURA` events; no Show/Hide, no SetEnabled), `:304-320` (test mode and `PLAYER_REGEN_ENABLED`: `apply` the stale ones after combat).
- `Forever.lua:355-474` (my round-1 code, re-read before editing).

### What Dispel.lua does in combat (basis for this round)

Only `container:GetUnit()`, `container:SetUnit(unit)` and `container:UpdateAllAuras()`. Building, anchors, frame level, texture/colour setup and showing/hiding happen out of combat; a refused anchor change marks the ring stale and is redone after combat. The container stays shown; the client shows its button only while a dispellable debuff exists.

### Impact map

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| `Forever.lua` ring section `:357-474` (`UpdateNativeHighlight`, `clear_highlight`, `style_highlight`, `initialize_highlight`) | ★ callees (code) | full re-read | fix | build/configure/show/hide only while not restricted; in the restricted state only `SetUnit`/`UpdateAllAuras`; stale mark instead of forced reconfigure (`:471`); `pcall` around every configure call |
| `Forever.lua` header comment of the section `:357-367` | ★ same claim | read | fix | it says the ring is used only while secret; now the ring is the border for the default filter in and out of combat |
| `Update.lua` `UpdateAuras` `:891-897` (iterator when the ring returns false) | ★ callers | read | check only | contract unchanged: true = ring draws, false = readable path |
| `Update.lua` `ClearAuras` `:841-843` | ★ callers | read | check only | `ClearNativeHighlight` now only marks stale while restricted |
| `Forever.lua` `OnEnable` combat watch `:376-385` + `ForeverRestrictionChanged` `:388-390` (UpdateAll after combat / restriction end) | ★ producers (when updates arrive) | read | check only | the after-combat retry rides on these existing UpdateAll calls |
| `Forever.lua` `OnDisable` | ★ callers | read | check only | uses `ClearNativeHighlight` |
| `tests/pitbull4runtime/run.py` case `aura_dispel_border_with_native_debuffs` | ★ locking tests | read | fix | out of combat the default filter now shows the ring, not the Lua border; add a stub that refuses ring setup calls while restricted, unit/GUID change while active, settings change in combat retried after, first update in combat |
| `tests/layoutv2/run.py` `aura_bands` | ★ locking tests | read | check only | does not call `UpdateAuras` |
| `patches/PitBull4.patch` | ★ generated twin | — | fix (regenerate) | Forever.lua changes |
| check list §18 해제 테두리 two items | ★ readers (user) | read | fix | out of combat the default filter is also drawn by the client now; say what each filter does in/out of combat |
| `install/설치안내.md:66` | ★ same claim | read | fix | must not state the in-combat border as fact (not seen in game, §18) |
| `data/feature-map.md:47` | ★ same claim | read | fix | same |
| round-1 sections of this log | record | — | no effect (record) | kept as written |
| `Update.lua` comment above the ring call (`:891-893`) | ★ same claim | read while editing | fix (comment) | said "while unit aura data is secret"; now "for the dispellable-by-me filter" |

### Changes

- `Forever.lua` ring section (rewritten):
  - The ring is the border for the default filter (`!H` + colour by type) in and out of combat; the Lua border is not drawn then (`UpdateNativeHighlight` returns true). Other filters: ring hidden, readable path.
  - Out of the restricted state only: create (`pcall`), `configure_highlight` (group `HARMFUL|RAID`, buttons' texture + colour map, anchors, frame level, `SetUnit`, `Show`, `SetEnabled(true)`, `UpdateAllAuras`) under one `pcall`; any refusal (or a button that refused its style) → container hidden, readable path, tried again on the next update. Hide (`clear_highlight`) also only out of the restricted state.
  - In the restricted state (`follow_unit`): only `SetUnit` when the unit changed, else `UpdateAllAuras` on a new GUID / aura event / wacky unit (both `pcall`) — the calls ForeverUnitFrames `Dispel.lua:251-267` makes in combat. A settings/level/db change, a clear, or the filter switched off only mark the ring stale; the update after combat (existing combat watch / `ForeverRestrictionChanged` UpdateAll) applies it. No ring is made while restricted (first update in combat → no border until combat ends).
  - The forced reconfigure on every restricted update (round-1 `:471`, `applied_version = nil` after a refused restyle) is gone.
- `Update.lua`: comment only (see map).
- `patches/PitBull4.patch` regenerated.
- Test case `aura_dispel_border_with_native_debuffs` rewritten: stubs refuse (count + error) the ring's `AddAuraGroup`, anchors, frame level, Show/Hide/SetEnabled and its buttons' and textures' style calls while restricted (`SetUnit`/`UpdateAllAuras` allowed). Checks: readable path with a non-default filter (Magic colour, Curse/enemy none, secret none, no ring); default filter → ring made and styled out of combat, no Lua border; combat → 0 refused, no SetPoint, ring keeps drawing; new GUID in combat → refresh only; new unit in combat → `SetUnit` only; style change in combat → not tried, applied after combat; `ClearAuras` in combat waits, out of combat hides; out-of-combat filter change → ring hidden + readable border, back → ring; highlight off → none; first update in combat → no ring, 0 refused, made after combat.
- Docs: check list §18 해제 테두리 (전투 밖: default filter drawn by the client, first checked in game in this version; 전투 중: prepared ring toggled by the client, unit/refresh only, first-combat-after-login case, other filters out of combat only); `install/설치안내.md:66` and `data/feature-map.md:47` say the in-combat behaviour is not yet seen in game (§18).

### Decisions (mine)

1. The ring also draws out of combat for the default filter (instead of the Lua border): Dispel.lua shows/hides its container only out of combat, so a Lua-out / ring-in switch would need Show/Hide in combat, which the evidence does not show. One source for the border avoids that switch.
2. When the filter is turned off or changed during combat, the ring keeps drawing until combat ends (no hide in combat).

### Commands (raw in `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s72f.dGxm/`, files `r2_*`)

| Command | Deciding line |
|---|---|
| `python -X utf8 Collection/tools/luacheck.py Collection/AddOns/PitBull4/Modules/Aura/Forever.lua …/Update.lua …/Highlight.lua` | rc=0 `checked=3 failed=0` |
| `python -X utf8 <scratch>/wrap/patches_run.py <worktree> D:/Projects/Project_WF regenerate --package PitBull4` | rc=0 `wrote Collection/patches/PitBull4.patch (340813 bytes)` |
| `… verify --package PitBull4` | rc=0 `OK patched PitBull4 PitBull4 (73 files, …)` · `failures=0` |
| `python -X utf8 Collection/tests/pitbull4runtime/run.py` | rc=0 `lupa=2.8 cases=21 passed=21 failed=0` |
| `python -X utf8 <scratch>/wrap/pitbull4_suite.py <worktree> D:/Projects/Project_WF` | rc=0 `cases=6 passed=6 failed=0` |
| `python -X utf8 Collection/tests/layoutv2/run.py` | rc=0 · 46 PASS · 0 FAIL |
| `python -X utf8 <s76 scratch>/wrap/build_plan.py <worktree> D:/Projects/Project_WF --variant pitbull4 --dry-run --out-dir <scratch>/out` | rc=0 · `patch-verify rc=1 lines=34 fail-lines=5` (5 = `WeakAuras*: upstream folder missing`) · `dry-run folders=30 files=3460` |
| same `--variant fuf` | rc=0 · same 5 · `dry-run folders=32 files=3404` · no `out` folder |
| `git status --short` | my files: the three Aura Lua files, `PitBull4.patch`, `pitbull4runtime/run.py`, check list, feature map, install guide, this log; also listed and not mine: the Phase 27 plan file, `REQUEST_LEDGER_phase27.md`, `TRIAGE_phase27.md` (master) |

Scratch helpers used for the test edit: `<scratch>/wrap/edit_test.py`, `<scratch>/wrap/case.py.txt`.

### Decision Queue (round 2)

1. Game check §18 decides whether the client toggles the prepared ring in combat as ForeverUnitFrames describes (basis = that addon's comments, tier estimate).
2. After login straight into combat there is no border until the first out-of-combat update (ring cannot be made in combat).

## Install 21:2x (work-branch HEAD 30060196 into the game, installed 21:38 +0900)

Order: master message (same work A). Game closed (`tasklist` no Wow.exe; the installer checks again before backup and before copying). The game was not launched.

### Read

- `Claude/results/Step 69 — Grid2 75%·Details 위아래 쌓기·글씨.md:1-32` (install addendum `:31-32`: stage `claude-p27-stage-cbfab55b`, backup `claude-p27-backup-fe55b18b`, 30 folders / 2797 files) · `iter_1/work_log-52.md` (grep: staging method `:40`, dry-run line `:69`) · the Step 51 helper `stage_build.py` (whole, in the earlier session's scratch `…/712c5ac97757b4a3/…/s51.XsBX/stage_build.py`) · `receipt.json` of `claude-p27-stage-cbfab55b` (Python: keys, `source_chain`, `environment_adjustments`, `files[0]`, folders) · `Collection/tools/install_local.ps1:1-223` (whole) · `Collection/tools/extract.py:1-40` + grep of its imports and of `toclib.py` imports.

### Upstream

`extract.py` reads only local ZIPs (`References/forever-addons`, `References/addon-sources`; SHA256 checked against SOURCE.txt; imports argparse, hashlib, json, os, re, stat, sys, zipfile, toclib → os, re; no network module) and all 40 `source_zip` paths of `manifest.json` exist here, including `References/forever-addons/MuscaAuras/Musca-Auras-v1.21.0.zip`. So I ran it in this worktree.

### Commands (deciding lines; raw in `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s72f.dGxm/`, files `i_*`)

| Command | Deciding line |
|---|---|
| `python -I Collection/tools/extract.py` | rc=0 · `packages=40 start=13 comparison=27 … errors=0` · `Collection/upstream` now holds 40 packages incl. `MuscaAuras-1.21.0` |
| `git status` after it | ` M Collection/manifest.json`, ` M Collection/manifest.md` — bytes equal to HEAD (`git show HEAD:<f> | sha256sum` = `sha256sum <f>`: `00a45b15…`, `077f5238…`; `git diff` empty). The flag comes from `core.autocrlf=true` with LF files (`git ls-files --eol`: `i/lf w/lf`); content unchanged |
| `python -X utf8 <scratch>/wrap/stage_build.py <worktree> D:/Projects/Project_WF/_local_only` (copy of the Step 51 helper; only change: "clean" = `git diff --name-only HEAD -- Collection` + untracked files empty, because status flags the two LF manifests above) | rc=0 · `stage=…\claude-p27-stage-b216c2e3 commit=30060196 clean=True version=0.1.5 variant=pitbull4 folders=30 files=3457 bytes=405177691 excluded=104 verified=True` (`check_sources` = patches.verify passed inside, WeakAuras included) |
| folder set vs the 18:31 stage | same 30 folders; no Hekili folder |
| `python -X utf8 <scratch>/wrap/inventory.py <stage>/receipt.json <scratch>/i_inv_before.json` (read only) | `folders=38` · outside the package: `!BugGrabber` 4, `BugSack` 34, `Details_Compare2` 6, `Details_DataStorage` 7, `Details_EncounterDetails` 26, `Details_RaidCheck` 24, `Details_Streamer` 21, `Details_Vanguard` 22 entries · `AddOns.BeforeDevilForever015-3434ca83` 1452 entries |
| `pwsh -NoProfile -File <worktree>\Collection\tools\install_local.ps1 -StagedAddOns D:\Projects\Project_WF\_local_only\claude-p27-stage-b216c2e3\AddOns -BackupRoot D:\Projects\Project_WF\_local_only\claude-p27-backup-a9d11069 -DryRun` | rc=0 · `staged 30 folders, 3457 files, commit 30060196…, variant pitbull4, version 0.1.5` · left alone `!BugGrabber, BugSack, Details_Compare2, Details_DataStorage, Details_EncounterDetails, Details_RaidCheck, Details_Streamer, Details_Vanguard` · backup plan AddOns 3374 entries / 2919 files, WTF 117 / 109 · 30 mirror steps · robocopy /L: Newer 2797 + New File 660 = 3457, `*EXTRA` 0 · backup folder not created |
| same without `-DryRun` | rc=0 · `backup inventories equal the game folders` · `installed 30 folders, 3457 files; installation.json in D:\Projects\Project_WF\_local_only\claude-p27-backup-a9d11069` |
| `python -X utf8 <scratch>/wrap/post_check.py <stage> <backup> <scratch>/i_inv_before.json` (read only) | `receipt == stage: True 3457` · `game package folders == stage: True 3457` · `backup AddOns == pre-install inventory: True 3374` · `folder list unchanged: True 38` · untouched `!BugGrabber`, `BugSack`, six `Details_*` extras: True each · `untouched AddOns.BeforeDevilForever015-3434ca83: True` · `installation.json: 30060196 pitbull4 3457 2919` (time `2026-11-26T21:38:38+09:00`) |

The installer itself also checked: staged tree = receipt (every size + sha256), backup inventories = game folders, each installed package folder = staged folder.

### Notes (mine)

- Stage and backup are in `D:/Projects/Project_WF/_local_only/` (git-ignored), not in the session scratch: `install_local.ps1:125-133` accepts only `…\_local_only\claude-p27-stage-<8 hex>\AddOns` and `…\_local_only\claude-p27-backup-<8 hex>`. Old stage and backup folders were left in place.
- WTF was backed up and not written. Hekili was not involved (not in the folder set; nothing touched).
- Restore (game closed): `robocopy "D:\Projects\Project_WF\_local_only\claude-p27-backup-a9d11069\AddOns" "C:\Program Files (x86)\World of Warcraft\_forever_\Interface\AddOns" /MIR /COPY:DAT` and the same for `WTF` (from `install_local.ps1:15-21`).

### Decision Queue (install)

1. `Collection/manifest.json` / `manifest.md` show as modified in `git status` after `extract.py` with equal bytes (autocrlf flag only); nothing to commit, but a commit by `git add -A` would stage line-ending conversions — leave them out.
2. The check list §0 install line still names the older stage; updating it is outside this order.
