# work_log — Phase 27 Step 77 work A (bada-a2-writer)

Brief: `Claude/results/handoffs/phase27/brief-77.md:1-21`. Base: work tree HEAD `467031d2`. Everything below is my (work A) reading and choice unless a source is named.

## State to continue from

- Changed files (not committed):
  - `Collection/codex-briefs/appearance-29-theme-decoration.md` (new, whole file mine)
  - this work log (new)
- `git status` also lists `Claude/results/handoffs/phase27/brief-77.md` (untracked) — master's file, present before my work.
- Scratch (not in repo): `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s77.NYDT/` — `old_<theme>.png` (13, old fhd top+deck TGA stretched to 1920 and split in halves), `new13_0..3.png` (quarters of `themes_13.png`), `cmp_l/r/bot.png` (comparison_fhd halves).
- On a review report: open the quoted file:line in the brief file and fix there; same scratch images can be reused.

## Read (files · line ranges)

- Memory norms: `feedback_full_file_read_required.md:1-58`, `feedback_communication_style.md:1-88`; `~/.claude/tools/banned_lexicon.json` (confirmed entries via Python: 수권, 사소차, 정본, 거울, 문면, 문안, 전량, 얕은 병합, 발동).
- Style models: `Collection/codex-briefs/appearance-28-devil-structure.md:1-129`, `appearance-27-hud-parts.md:1-88` (whole).
- Code: `Collection/AddOns/DevilForever_Appearance/Composition.lua:1-598` (whole), `Collection/tools/hud_parts.py:1-269` (whole).
- Codex tools: `References/codex-appearance/28-devil-structure/tools/paint.py:1-647` (whole), `tools/final_runtime.py:1-218` (whole). `tools/preview.py` not read (only referenced as "copy to 29").
- Docs: `28-devil-structure/CLAUDE_REVIEW.md:1-80`, `final-runtime/index.md:1-35`, `28-devil-structure/index.md:1-54`, `artwork/index.md:1-41`, `Claude/results/handoffs/phase27/iter_5/audit_log-73.md:1-177`.
- `Claude/results/REQUEST_LEDGER_phase27.md` rows R250–R252 (grep, lines 108–110) for the exact R252 user words.
- `Collection/codex-briefs/phase27-game-check.md:1-20` and the `## 19` heading line (174) only — to cite section 19; not read whole (not used for judgment).
- `geometry.json`: values via Python only (presets.*.status/ribbon/border/joints/surface_bounds, fhd panels.chat1).
- Images viewed (Read): `themes_13.png` quarters 0 and 2, `comparison_fhd.png` top halves, old fhd art of all 13 themes (`Themes/<t>/Composition/fhd_top.tga` + `fhd_deck_reviewed.tga`, devil `fhd_deck.tga`) converted to PNG in scratch.

## Measurements (mine, commands in this session)

- Horde part alpha runs (x=100 column; deck caps x=0 and x=20; joint row 50) for fhd/qhd/uhd — the row numbers in brief §3 table come from this output (e.g. fhd band_fill 0–114 α0, 114–118 α88, 118–124 α255; deck_fill 0–6 255, 6–186 92, 186–192 255, 192–213 162, 213–214 255; joint opaque cols 1–15 / 1–19 / 3–29; band_cap_left bbox (0,76,48,124) / (0,81,64,144) / (0,111,96,204)).
- Alpha-channel SHA-256 per part over 13 themes: band_fill, deck_fill, deck_cap_left/right, deck_joint, rivet, surround_corner_tl/br, surround_edge_top/bottom/left/right = 1 distinct each in all 3 presets; band_cap_left/right = 13. (surround_corner_tr/bl not measured — the brief says so.)

## Decisions I made (my judgment)

1. Decoration is RGB-only in every part except `band_cap_*`; alpha of the other parts stays pixel-identical to `467031d2`. Reason: the brief's fixed list (border, divider, alpha 92 interior, see-through band, status) is exactly encoded in those alpha masks; this also matches the existing check `paint.py:580-585`. Effect: one-off ornaments can live only in band caps (and inside border strips of deck caps); anything larger goes to a proposal.
2. Status-strip zone of deck parts (bottom 22/24/28 px, α162) left unchanged — status text draws over it and its readability is an open game-check item (CLAUDE_REVIEW.md:71). Tauren zigzag etc. are pointed to the bottom border strip instead.
3. Crests (36 files) excluded from redraw — brief lists crest rules as fixed; `final_runtime.py:146` asserts crest bytes equal the recomputed crop, so unchanged files keep passing.
4. Brief item 5 names `28-devil-structure/tools/final_runtime.py`. That tool checks every part hash against `28/artwork/catalogue_report.json` (`final_runtime.py:91-106`, `:163-164`) and writes into the 28 folder by default, so new art would require rewriting the 28 record. I told Codex to copy the 28 tools into `29-theme-decoration/tools/`, point them at the 29 folder, and run the same checks there; the 28 folder stays untouched.
5. Added the two composition tests (`parts.py`, `run.py`) to the pre-handback checks (they were in briefs 27/28 §4) and an alpha-identity measurement (§5.3) as the measurable form of decision 1.
6. Allowed supersampling-then-reduce (as `paint.py:18` AA=6) under "never stretched"; forbade making qhd/uhd by enlarging fhd.
7. Per-theme "보이는 것" column = what I saw in the stretched fhd old art; "되살릴 것" column = my proposal, marked as such in the brief. Uncertain readings are worded as "보이기도 함" (horde band leather/wood). Undead mist is inside a chat interior → marked out of scope.
8. Suggested Codex may also fix CLAUDE_REVIEW §6 items 1 (wood-grain cut at W−cap) and 2 (bright surround corners), since both are art-only.

## Self-check (gates only)

- Banned words: grep over the brief → only §7 line 97 where they are listed as forbidden (required by brief-77 item 7).
- Cited file:line spots re-opened against the read text: Composition.lua 36-40, 43-51, 52-55, 57-68, 65, 78-91, 93-95, 229-236, 238-252, 293-297, 298-302, 303-311; paint.py 17, 18, 22-45, 99-120, 112, 254-276, 281, 284-285, 300-303, 311-317, 478-483, 580-585; hud_parts.py 41-46, 78-83, 138-160, 167-189, 205-208; final_runtime.py 91-106, 130-154, 163-164, 183; appearance-27 45-46, 50; appearance-28 10, 14-44, 56; 28 index.md 26-30; CLAUDE_REVIEW.md 2절, 6절, 69, 71.
- All 7 brief items covered: goal §1, fixed §2, where §3 (+ proposal), per-theme §4 (13 rows), checks §5, branch §6, rules §7.

## Decision Queue (for master)

1. Brief item 5 wording vs decision 4 above (run a copy of the 28 tools in 29 instead of the 28 tool in place). If master wants the 28 tool run as-is, the brief §5.4 must allow rewriting `28-devil-structure/artwork/catalogue_report.json`.
2. Status-strip zone kept plain (decision 2) — the user might want ornaments there (old tauren/human/dwarf had bands near the bottom). Not asked of the user.
3. Base commit in §6 is written as "the latest work-branch commit carrying this brief" — master knows the hash after committing; could be filled in before submitting in the Codex app.

---

# Fix round 1 (same work A) — review `iter_5/audit_log-77.md` (C1 · M2 · m2), master triage `TRIAGE_phase27.md` 「Step 77」 (lines 144–155)

## State to continue from (fix round 1)

- Only file changed in this round: `Collection/codex-briefs/appearance-29-theme-decoration.md` (161 lines now) + this log. Not committed.
- Minor 1 (`paint.py:580-585` 「3번과 같은 조건」, now §5.5) and minor 2 (`appearance-28:56` cite in §2 행동·미니맵 row) left as they are, per master.
- On a re-check report: open the quoted brief line and fix there.

## Read in this round (files · line ranges)

- `iter_5/audit_log-77.md:1-97` whole · `TRIAGE_phase27.md:144-155` (Step 77 section).
- Brief whole before editing (my own file; lines 1-105 known from writing + Read 38-112 and 112-158 after edits).
- `geometry.json` via Python: `presets.*` screen, aux, upper, ribbon, status, panels (all five, outer/inner), desired_surround_outer/inner, surface_bounds, joints.
- `Collection/AddOns/!DevilForever_Core/Presets/fhd.lua:335-345` (bars 3–5, class, possess) + grep for `[4]`, `[5]`, `["class"]` line numbers (336, 337, 341).
- `Collection/AddOns/DevilForever_ChatSetup/Chattynator.lua:140-190` (panelInner 142-160, stripCentre 163-167, prepared 169-185).
- `28-devil-structure/tools/paint.py` lines 14, 383, 626, 633 · `final_runtime.py` 14, 98, 163 · `preview.py` 16, 537 (sed, to confirm the review's M3 cites before citing them in §5.5).

## Commands (this round)

- Python over `geometry.json`: anchor boxes and forbidden rects per preset (end box width 160/214/320, divider half width 40/53/80, overhang 3×border 18/24/36, corner side 48/64/96 — my chosen limits; points from `surface_bounds`/`ribbon`/`status`/`joints`/`panels`).
- Python replace script for the §4 right column (13 rows) and for §5/§7/§8 text; `sed` one fix (`5절 4번` → `5절 5번` in §3-2 견본 line).
- Banned-word grep → only §7 line 153 (the list itself).
- Example manifest check by hand: tauren `end_left` 140×66 at offset (0, −124) → rect (0, 736, 140, 802): inside box [0,736,160,878), no overlap with surround inner (61, 802, …) since y2 = 802 is exclusive.

## Impact map (fix round 1)

| Changed place | What changed | Connected places | Judgement |
|---|---|---|---|
| §1 bullet 2 (line 14) | two kinds of place: 3-1 frame parts (shows now) · 3-2 ornament layer (needs Claude code) | §0 goal, §2 코드 row, §3-2, §8 | fix (done in §2 코드 row, §8) / §0 check only — still true |
| §2 위 띠 몸통 row (31) | sparse trim allowed, ≥75 % α0 | §3-1 band_fill row, §3-1 bullet, §5.3 | fix (all three changed) |
| §2 상태띠 row (33) | RGB colour-only allowed, α162 kept, low contrast | §3-1 deck_fill row, §4 tauren/human/dwarf, §5.3 | fix (all changed) |
| §2 코드 row (36) | ornament-layer code is Claude's | §8 | fix |
| §3 split into 3-1 / 3-2 (38-110) | new 3-2 ornament layer: file path/format, anchors+boxes table, forbidden rects table, manifest, preview, proposal route kept for anything beyond | §1, §4 (all rows), §5.4/5.5/5.6/5.7, §7 write places, §8 | fix (all) |
| §3-1 band_fill row (47) | body rows fhd 0–114 / 0–132 / 0–188 open with ≥75 % α0 | §2 row, §3-1 bullet (54), §5.3 alpha compare (band_fill only ribbon+strip rows) | fix |
| §3-1 deck_fill row (48) | status rows 192–213 / 224–247 / 304–331 RGB only, lum range ≤ 40 (my default) | §2 상태띠 row, §5.3 | fix |
| §3-1 bullet (54) | alpha-fixed list: band_fill only ribbon+strip rows | §5.3 | fix |
| §4 table (116-130) | header + one-line legend; right column rewritten so each item names 3-1 part RGB or 3-2 anchor within its box/forbidden rects | §3-2 anchor names | check only — names match table rows 67-71 |
| §5 items (139-146) | 3 extended (band-body %, status lum range); new 4 ornament checks; old 4→5 with M3 frozen inputs (geometry.json → 29/geometry.json; catalogue → 29/inputs/catalogue_report_467031d2.json; new list at 29/artwork/catalogue_report.json); 5→6 adds ornament previews + ornaments.json; 6→7 adds anchors/ornament list | §3-2 견본 line (renumbered ref 5절 5번), §8 (5절 3번·4번) | fix (both) |
| §7 (152) | Codex write places listed (Parts overwrite, Ornaments new, 29 folder new) | §5.6 | check only |
| §8 (161) | Claude re-runs 5.3/5.4, then writes ornament-layer code + build list from ornaments.json | §1, §2 코드 row | check only — consistent |
| Records (`CLAUDE_REVIEW.md`, audit/work logs) | — | — | no impact (records) |

## Decisions I made this round (my judgment)

1. Anchor box limits (end 160/214/320 wide from band top to split+3×border; divider ±40/53/80 from ribbon top to split+3×border and from status top−3×border to status top; corner squares 48/64/96 centred on panel outer corners) — chosen so the old ornament sizes the review measured (≈90–160 px wide, ≈50–65 tall above the bars) fit, while staying out of the forbidden rects.
2. Forbidden rects: master's four (chat message areas = chat inner rects, bar-surround inner, minimap inner, status row) + **action inner** (bars 4–5) added by me — marked 「Claude 가 더한 제한」 in the brief.
3. Status text row = the whole status rect (I did not find a narrower text row in data I read).
4. Ornament manifest lives in `References/…/29-theme-decoration/ornaments.json` (not in the AddOn folder), offset = drawing top-left minus anchor point.
5. Catalogue copy goes to `29/inputs/catalogue_report_467031d2.json` (frozen) because the copied `paint.py` writes its own `29/artwork/catalogue_report.json`; copying to that same path would not stay frozen.
6. Status-zone contrast default: luminance max−min ≤ 40 inside the zone.

## Decision Queue (updated)

1. (old 1) resolved by master M3 — tools copied into 29 with frozen inputs.
2. (old 2) resolved by master M2b.
3. (old 3) unchanged — base commit hash in §6.
4. new: the ≥75 % see-through default for the band body and the ≤40 luminance range in the status zone are defaults; the user may change them (master triage M2a).
5. new: dwarf diamond studs aligned under the dividers would need ornaments inside the status row, which is forbidden; brief offers small diamonds in the divider column/bottom border row and a 256-repeat colour pattern in the status zone instead.
6. new: action inner forbidden rect is my addition beyond master's list.

---

# Fix round 2 (same work A) — re-check finding N1 (중간), master decision: keep action-inner forbidden rect, rewrite only the skyborne-horde §4 row

## Change

- `Collection/codex-briefs/appearance-29-theme-decoration.md` §4 `skyborne-horde` row, right column only: plates on the divider2/3 column and the ribbon/top-border rows (fhd y 850–866) and bottom border row (fhd y 1046–1052) via `divider2_top/foot` · `divider3_top/foot`; states plainly that the old gussets inside the action interior (~30×25) cannot be drawn because action inner is a forbidden rect (bars 4–5 · see-through floor). No other line changed.

## Read

- Brief §3-2 anchor table and forbidden rects (lines 63–88) and §4 rows (116–130) again, against the boxes.

## Other §4 rows checked against the boxes (check only — no change)

| Row | Place used | Left after forbidden rects | Fits? |
|---|---|---|---|
| horde | `divider*_top` plates | ribbon/top border rows 850–866 + 14 px column | yes (brief already says 「테마 띠·칸막이 기둥 안」) |
| dwarf | `divider*_foot` | column + bottom border row 1046–1052 | yes (brief already says so) |
| orc | `divider*_top/foot` bevels | same as above | yes — small bevels at the column ends |
| gnome · troll · undead · nightelf · skyborne-horde | `chat1_bl` · `chat3_br` | border column x 0–6 (resp. 1914–1920) + bottom border row 1046–1052 | yes — brief says 「테두리 안」/small |
| tauren · human · dwarf · alliance · devil · horde · orc · gnome · nightelf · troll · undead · skyborne | `end_*` | x < 61 full band height + band above surround y < 802 up to x 160 + chat top border to y 878 | yes (tower 30–45 wide, horn ~140×65, block ~140×60 above bars) |

## Impact map (fix round 2)

| Changed place | Connected places | Judgement |
|---|---|---|
| §4 skyborne-horde row | §3-2 anchor table (rows 69–70), forbidden-rect table (action inner row 82) | check only — anchor names and numbers match; forbidden rect unchanged per master |
| — | other §4 rows | check only (table above) |
| Records | — | no impact |

## State to continue from

- Brief + this log changed, not committed. Minor items unchanged. Decision Queue as in fix round 1.

---

# Fix round 3 (minors) — R258 「경미 해결」, same work A

## Change (one edit pass, brief only + this log, not committed)

`Collection/codex-briefs/appearance-29-theme-decoration.md` (165 lines; `git diff --stat` vs HEAD 927aa575: +13 / −9):
- §2 행동·미니맵 바닥 row: citation split — minimap = `appearance-28:56`, action floor α92 = `CLAUDE_REVIEW.md:69` (Step 77 review minor 2).
- §3-1 surround row: corner brightness now 「이번에 고친다」 (points to the new bullet).
- §3-1 bullet (old 「나뭇결 … 맞춰도 된다」) → 「지난 판의 그림 흠 셋 — 다시 그리면서 고친다」 ① W−cap grain jump (`paint.py:112`, x = 1872/2496/3744) ② surround corner vs edge bevel (`paint.py:327-338` vs `:99-120`) ③ `metal_strip` phase `/(length−1)` duplicate column (source: `audit_log-73.md:81-86`).
- §3-2 anchor table `divider*_top`: visible rows from y 856 / 1182 / 1816; new bullet: surround ring outer rects, drawn above buttons (`Composition.lua:484-485`, `:438`), hides 850–856 / 1174–1182 / 1804–1816 (re-check 2 minor); summary line notes x 55–1865 only 856–866 visible.
- §3-2 manifest: `file` path base = relative to `Collection/AddOns/DevilForever_Appearance/` (re-check 1 minor 3).
- §5.3: per-pixel alpha diff via `git show 467031d2:<path>` (catalogue only tells changed/unchanged) (re-check 1 minor 1); luminance pixel set = part images `deck_fill`/`deck_cap_*` status rows only, not composite (re-check 1 minor 2, horde joint numbers marked 「Step 77 재검수 실측」); new (다) art-minor checks: join column difference ≤ neighbour median × 2 + 8 (rule borrowed from `hud_parts.py:41-43`, my choice), strip first ≠ last column, corner-vs-edge line difference same rule, measured on uhd composite.
- §5.5: `paint.py:580-585` reworded — five parts, theme-vs-theme in the new set; different from §5.3 (vs old version), run both (Step 77 review minor 1). Catalogue copy role reworded (file-changed baseline; pixels via git show).
- §6: base = latest commit of `claude/adoring-hypatia-000557` (927aa575 at edit time, or a later one carrying the brief).

## Read

- `TRIAGE_phase27.md:144-200` (Step 77 section incl. re-check 1/2 notes), `iter_5/audit_log-77-recheck1.md` whole (~45 lines), `audit_log-73.md:81-86` (minors), brief lines 30-33, 46-56, 61-70, 87-108, 118-149 before editing; `Composition.lua:294-302`, `:436-439`, `:480-486` (cited spots); `git log --oneline -3` (HEAD 927aa575).

## Impact map (fix round 3)

| Changed place | Connected places | Judgement |
|---|---|---|
| §3-1 art-minor bullet | §3-1 surround row, §5.3 (다), §5.6 uhd close-ups | fix (surround row, §5.3) / §5.6 check only — already asks uhd corner close-ups |
| §3-2 divider_top visible rows | anchor table row, summary line, §4 rows using `divider*_top` (horde, orc, skyborne-horde) | fix (table, summary) / §4 check only — those rows say 「테마 띠·칸막이 기둥 안」; plates still fit in 856–866 + column |
| §3-2 manifest path base | §3-2 file path line 61, §5.4 manifest check | check only — consistent |
| §5.3 | §5.5 catalogue copy wording, §8 (Claude re-runs 5.3) | fix (§5.5) / §8 check only |
| §5.5 paint.py:580 wording | §5.3 | check only |
| §2 citation | — | — |
| §6 base | Decision Queue 3 | closed |
| Records | — | no impact |

## Gates

- Banned words: only §7 list (line 157).
- Cited lines re-opened: `Composition.lua:296`, `:301`, `:438`, `:484-485`; `audit_log-73.md:81-86`; W−cap values = width − cap (2560−64, 3840−96).

## Decision Queue (updated)

- 3 closed (base commit written).
- New: join/corner check threshold reuses the part seam rule — my choice; Codex may report if a theme's grain makes it too strict.
