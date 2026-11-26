# work_log — Phase 27 Step 76 work A (bada-a2-coder)

Brief: `Claude/results/handoffs/phase27/brief-76.md`. Base for review: merge commit `893b1999` (Codex `9313a13a`, Codex base `ff6d38d5`). Everything below is my (work A) reading and choice unless a source is named.

## State to continue from

- Changed files (not committed):
  - `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` (new)
  - `Collection/codex-briefs/phase27-game-check.md` (new section 19 appended at the end, lines 174–182)
  - this work log (new)
- Code: no change (no defect found — section "Code reading" below).
- `git status --short` also lists `Claude/results/handoffs/phase27/SESSIONS.md` (modified) and `brief-76.md` (untracked): not mine (master's files, present before my work).
- Open: none from the brief. On a review report: open the quoted file:line and fix in the same files.

## Read (files · line ranges)

- Memory norms: `feedback_change_impact_analysis.md:1-66`, `feedback_post_edit_runtime_verification.md:1-47`, `feedback_full_file_read_required.md:1-58`.
- Brief `brief-76.md:1-32`.
- `iter_5/audit_log-73.md:1-177` · `TRIAGE_phase27.md:1-132` (Step 73 section 121–132 for this work).
- Codex docs: `28-devil-structure/index.md:1-54`, `artwork/index.md:1-41`, `final-runtime/index.md:1-35`.
- `Composition.lua:1-598` (whole; equal to `893b1999`, `git diff --quiet 893b1999` = same).
- `git diff ff6d38d5..893b1999 -- Composition.lua run.py` (whole); `git diff --stat/--numstat ff6d38d5..9313a13a` (Codex-only changes: Composition.lua 94+/14−, parts.py 208+/6−, run.py 1+).
- `phase27-game-check.md:1-172` (whole, before appending).
- `DevilForever_StatusStrip/StatusStrip.lua:260-339` (frame creation 296–301) + grep of the whole file for `CreateTexture|SetBackdrop|SetFrameStrata|background` (only `:297 SetFrameStrata("LOW")`); `DevilForever_Skin_StatusStrip/Skin.lua:1-159` (whole).
- Cited lines checked in source: `tools/paint.py:275-306` (deck_base `:281`, band_fill strip `:303`), `:613-616`, `:633-636` (`runtime_registered: False`); `tools/final_runtime.py:165-190` (`:173` assert, `:183` constant gap list); `tests/composition/parts.py:1-345` (harness, `:212` pad model), `:690-862` (Onyx/hook cases); `run.py:8-15`.
- For the code reading: `Masque/Core/Regions/Normal.lua:1-266` (whole), `Masque_Onyx/Skins.lua:80-110`, `Dominos/Dominos.lua:150-180`, grep of `Dominos` for `LAYOUT_LOADED`/Masque (`plugins/buttonThemer.lua:59-92`), `DevilForever_Appearance/Appearance.lua:165` (Apply caller).
- Build: `Collection/tools/build.py:325-380` (main, `--dry-run`), grep of flags in `build.py`, `hud_parts.py:241-246`, `luacheck.py:77-80`; `patches.py:47-102` (units/REPO).

## Code reading (brief item 3) — `Composition.lua` at `893b1999`

| Question | Reading (file:line) | Run | Verdict |
|---|---|---|---|
| Callers of `rootRect` match the new signature | Only two callers: `:350` `rootRect(normal, root, 8 / 128, button)` and `:410` `rootRect(bar, root)` (crop nil → 0 at `:324`, parent nil → scale from frame). `Chattynator.lua:121` has its own local `rootRect(key)` (unrelated). | grep over `Collection`, `References` | match |
| Callers of `GetSurroundPlan` | Only `PaintSurround` `:473` (theme/preset from `partsPlan`); return shape `{placements, groups, bars, strata, level}` `:438` read at `:481-485`; tests read `surroundPlan.groups`. | grep | match |
| Callers of `PaintSurround` | `:494` (timer), `:505` (LAYOUT_LOADED), `:516`, `:519-520` (bar hooks), `:558` (paintParts); returns early without `partsPlan`/`partsShown` `:472`. | grep | match |
| `readPanels` change | Only caller `GetPartsPlan` `:282`; new fields `key`, `bottom` used only at `:305-307`. | — | match |
| Hooks once per region | Bars: `hookedBars[bar]` `:514`/`:522`. Normals: weak-key `hookedNormals[normal]` `:510`/`:526`/`:532`; `watchDominos` runs on every `paintParts` `:557` and on LAYOUT_LOADED `:504`, the guards skip already hooked objects. A new Normal region (Masque `Skin_Normal` makes `Normal_Custom` once per button, `Normal.lua:187-188`) is hooked on the next `watchDominos`; Dominos fires LAYOUT_LOADED after `ButtonThemer:Reskin()` (`Dominos.lua:175-177`). | probe: `extra hooks after 3 Apply + LAYOUT_LOADED = 0`; `hooks on replaced region after Apply = 4` | no duplicates |
| Repaint storm | `queueSurround` `:489-496` sets `surroundPending`, one `C_Timer.After(0)` per frame. | `parts.py` `PASS normal_reskin_batch_schedules_one_surround_paint` (144 changes → 1 timer, 1 paint) | ok |
| Combat | `Apply` returns in combat `:565`. A queued/hooked paint in combat touches only the composition's own `DevilForever_CompositionSurround` frame (made out of combat via `paintParts`, child of the composition frame) and its textures; Dominos frames are only read (`GetLeft`, `GetFrameStrata`, `GetChildren`). Bar hooks already did this before Codex (Step 59). | probe: `combat paint calls=501 on other objects=0` | no protected frame touched |
| Masque absent / not Onyx | `masque = LibStub and LibStub("Masque", true)` `:405`; `onyxNormal` returns nil without Masque, hidden Normal, other path, other TexCoord `:332-339`; `onyxBarRect` returns nil if any shown button fails `:351` → frame + gap fallback `:409-415`; no Normal hooks without Masque `:525`. | `parts.py` `PASS unknown_cropped_or_mixed_normals_keep_compatible_frame_bounds`; probe: `masque absent outer.x1=52 frame.x1-8=52 normals hooked=0` | fallback ok |
| margin | `:424` margin = border; fallback rect already has +gap → outer and merge distance equal to the old `gap+border` on the frame rect (Step 73 B reached the same). | `parts.py` 17/17 | ok |

Result: no real defect that I can show with file:line and a test → no code change (brief: "if none, change no code"). Observation only (not a defect): a Normal region that Masque creates after the last `watchDominos` call is not hooked until the next Apply/LAYOUT_LOADED; bar method hooks still repaint. Load order in the game is not known offline → Decision Queue 2.

Probe script (scratch, read only): `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s76.4yjX/probe/hooks_probe.py`.

## Impact map

No code change, so no code impact map. Map for the two document changes:

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| Codex docs `index.md`, `artwork/index.md`, `final-runtime/index.md` (same values: 6/8/12, 0 px, 3 px, "시험 런타임") | ★ same value/term | full read + the Step 73 report quotes | check only | Codex's files; brief says do not edit — the new note lists the stale lines |
| `artwork/*_report.json`, `catalogue_report.json` `runtime_registered` | record | Step 73 report, `paint.py:615`, `:635` | no effect (record) | written at that time |
| `Composition.lua` lines cited in the note | ★ the code the sentences describe | full read; tests run | check only | cites checked against the file; behaviour checked by `parts.py` |
| `phase27-game-check.md` §10, §12, §14, §17 (tab row on the band, border 6/8/12) | ★ same value/term | full read | check only | §14/§17 speak of the side/bottom border 6/8/12 (still true); §19 states the top band 12/16/24 separately; earlier sections are earlier checks, left as written |
| readers of the check list / note (parsers, tools) | ★ readers | grep `phase27-game-check` / `CLAUDE_REVIEW` in `Collection/tools`, tests | none | plain documents, no tool reads them |
| producer of inputs | ★ producers | — | none (documents) | — |
| twin copies | ★ twin | none found (no other copy of the check list) | none | — |
| tests locking these texts | ★ locking tests | none (documents) | none | — |
| code callers | ★ callers/callees | none (code not changed) | none | — |

## Gates (brief item 4)

Scratch for raw output: `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s76.4yjX/`.

| Command | Deciding line | Raw |
|---|---|---|
| `python -X utf8 Collection/tests/composition/parts.py` | rc=0 · `lupa=2.8 cases=17 passed=17 failed=0` | `parts.txt` |
| `python -X utf8 Collection/tests/composition/run.py` | rc=0 · `lupa=2.8 cases=8 passed=8 failed=0` | `run.txt` |
| `python -X utf8 Collection/tools/hud_parts.py --check` (usage: `--check [ROOT]`, default the Appearance folder) | rc=0 · `part files=660 problems=0 shipped table compared=True` | `hud.txt` |
| `python -X utf8 Collection/tools/luacheck.py Collection/AddOns/DevilForever_Appearance` (usage: `paths…`) | rc=0 · `runtime=Lua 5.1 luajit=False lupa=2.8 checked=7 failed=0` | `luacheck.txt` |
| `python -X utf8 Collection/tools/build.py --dry-run --out-dir <scratch>/out` | rc=1 · `ERROR upstream folder missing, run extract.py: Collection\upstream\Chattynator-237\Chattynator` (this worktree has no `Collection/upstream`) | `build.txt` |
| `python -X utf8 <scratch>/wrap/build_plan.py <worktree> D:/Projects/Project_WF --dry-run --out-dir <scratch>/out` (my wrapper: `os.devnull="/dev/null"` per triage; extracted upstream read only from the main checkout; patch verification printed, plan continues) | rc=0 · `patch-verify rc=1 lines=34 fail-lines=5` (all 5 = `FAIL WeakAuras*: upstream folder missing, run extract.py` — MuscaAuras-1.21.0 extract is not on this PC) · `excluded files=104` · `dry-run folders=30 files=3460 target=<scratch>/out\DevilForever-0.1.5.zip`; no `out` folder written | `build4.txt` |
| `git status --short` (end) | ` M Claude/results/handoffs/phase27/SESSIONS.md` (not mine) · ` M Collection/codex-briefs/phase27-game-check.md` · `?? Claude/results/handoffs/phase27/brief-76.md` (not mine) · `?? References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` · `?? Claude/results/handoffs/phase27/iter_5/work_log-76.md` | — |

Build gate is partial: the plan runs, the patch check passes for every unit except the five WeakAuras folders whose upstream extract is missing. I did not run `extract.py` (it downloads; outside the brief).

## Decision Queue

1. Build dry-run on this PC needs the upstream extracts: this worktree has none, the main checkout lacks `Collection/upstream/MuscaAuras-1.21.0`. A full patch check needs `extract.py` (download) — master decides.
2. Normal regions created by Masque after the last `watchDominos` are hooked only at the next Apply/LAYOUT_LOADED (observation, not shown as a defect; game load order unknown). If the game check §19 (c) shows a stale surround after a Masque skin change, the fix place is `Composition.lua:524-534`.
3. `final-runtime/index.md` / `artwork/index.md` stay stale by brief (Codex files untouched); if the user wants them corrected, Codex or a later brief.
