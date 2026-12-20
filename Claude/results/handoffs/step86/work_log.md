# Step 86 — work log (A2 coder)

Task (R396/R397): one placed image per theme x preset holds the whole bottom HUD — frame parts + pane backing +
bar surround ring + shoulders + joins + every ornament + rivets + crest — at the design (ideal Onyx) positions;
Lua draws nothing of those separately while that image applies; spec gate for chat panes / Dominos bars /
minimap; step87 alliance export. HEAD at start = b52df837 (Step 85 = 7f250fbe).

## Files read (judgement basis)

- `Collection/AddOns/DevilForever_Appearance/Composition.lua` whole (read in full in Step 85, same session; whole/ring branch 432-500, GetPartsPlan 502-565, PaintSurround 776-802 re-read at current line numbers by grep)
- `Collection/tools/hud_whole_art.py` 1-666 (whole: 1-60, 60-420 and 415-666)
- `Collection/tests/composition/parts.py` 1-1130 (whole, Step 85 same session)
- `Collection/AddOns/DevilForever_Appearance/WholeFrames.lua` 1-12 + grep (`ring` only in header comment; no ring entries shipped)
- `Collection/AddOns/!DevilForever_Core/Presets/uhd.lua` 299-390 (Dominos fragment: bar 1-3 `x = 445/1429/2413 / effective + shiftX, y = -1724 / effective + shiftY`; bars 4-5 lower in the action panel; pet bar), header lines 1-70 by grep (`screen`, `appearance.minimap`)
- `Collection/tools/build.py` 27-70, 262-303 (runtime_files: every TOC-loaded / art file under the addon folder ships; `retired` only = RETIRED_THEMES)
- grep over Collection (no upstream) for `WholeFrames`, `Whole\\`, `whole` consumers: only Composition.lua, hud_whole_art.py, parts.py

## Impact map (before editing)

| Place | Reads / does | Verdict | Reason |
|---|---|---|---|
| Composition.lua 432-500 whole branch (`WHOLE_KEPT`, `wholeSignature`, `wholePieces`, `wholePlacements`, ring, `ringPlacements`) | whole pieces replace parts except rivets/crest; optional separate ring image | change | whole now replaces every part, rivet, crest and ornament; ring image path obsolete (ring is in the one image) -> removed, no orphan |
| Composition.lua GetPartsPlan 555-565 | whole before ornaments; returns ring | change | ornaments computed first and folded into the signature; whole -> no ornaments, flag `whole` |
| Composition.lua PaintSurround 776-802 | measures bars, paints surround / ring | change | while the whole applies: no live surround, no above-surround frame, no measurement |
| Composition.lua paintOrnaments / layerOrnaments (Step 85) | ornament pools | check-only | whole plan carries no ornaments -> pools hidden by the existing paths |
| Composition.lua surround measurement (onyxBarRect, GetSurroundPlan) | fallback path | check-only | unchanged; used when the whole does not apply |
| Dominos bar placement (Presets/*.lua DominosDB fragment) | puts bars 1-3 at the design box | check-only | gate: ring inner of the image == preset visible button rects; Composition does not move bars (see decisions) |
| WholeFrames.lua + Themes/*/Whole/*/frame_*.tga | generated whole set | change (regenerate) | new content and canvas (may extend above the frame top) |
| hud_whole_art.py build/assemble/check/export/ingest/preview/--with-surround | whole tool | change | one image = design render; ring split removed; spec gate; export/ingest single image |
| tests/composition/parts.py whole tests (`whole_frame_pieces_replace_the_parts_edge_to_edge`, `missing_or_mismatched_whole...`, `ring_image_replaces_the_surround_only_on_its_rectangle`) | whole behaviour | change | kept parts / ring no longer exist |
| parts.py Step 85 side-piece case | fallback path without WholeFrames | check-only | must still pass |
| OrnamentsData.lua, ornaments_data.py, art TGAs (parts, ornaments) | inputs | none | read only |
| Meters, Dominos addon, game folder | — | none | not touched |

## Changes

- `Collection/AddOns/DevilForever_Appearance/Composition.lua`
  - 432-475: whole branch rewritten. Comment states the one-image contract. `WHOLE_KEPT`, `wholePieces`, the ring entry and `ringPlacements` removed. `wholeSignature(lists)` counts and hashes every part placement (rivets, crest included) then every ornament placement. `wholePlacements(theme, preset, bounds, list, ornaments)` returns only the whole pieces (BACKGROUND 0) or nil.
  - 531-537 (GetPartsPlan end): ornaments computed first (pcall failure -> {}), then the whole; a used whole replaces the list and empties the ornaments; plan field `whole` (bool) replaces `ring`.
  - 754-760 (PaintSurround): while `parts.whole`, no measurement: `surroundPlan = nil`, surround frame hidden, above-surround frame hidden through `layerOrnaments(self, nil)`.
  - 774: surround paint without the ring alternative.
- `Collection/tools/hud_whole_art.py` rewritten around one image: `design()` (design render of everything drawn, transparent, canvas rows = drawn extent; frame-parts-only image for the spec gate; ring outer/inner; signature parts+ornaments), `openings()`, `spec_gate()`, `build()` (+ `retire_stale` to Collection/retired/whole, nothing moved this run), `check()` (whole == design within ROUNDING=1, only whole drawn, unchanged with bar 1 moved and no Onyx, rejoin identity, spec gate), `sheets()` (new `--sheets OUT [--presets]`), `export()` (writes whole/frame PNGs + spec.json directly into OUT), `ingest()` (single image; keep-out = openings unchanged, checked before anything is written; render gate), `selftest_ingest()` (tints outside the openings). Removed: `--with-surround`, ring split, `concept`, `ornament_layer`, `ring_inner`, `KEPT_PARTS`, old `assemble/paste/signature(rows)`.
- `Collection/AddOns/DevilForever_Appearance/WholeFrames.lua` + `Themes/<13 themes>/Whole/<fhd|qhd|uhd>/frame_*.tga` regenerated by `--build` (442 pieces; same piece files names/counts as before — every canvas = plan bounds rows, nothing above the frame top; no stale piece, nothing retired).
- `Collection/tests/composition/parts.py`: `load_whole` -> `load_data(lua, whole=True)` (OrnamentsData + WholeFrames); new `whole_only`; `whole_frame_pieces_replace_the_parts_edge_to_edge` -> `whole_image_replaces_every_part_ornament_and_the_surround` (all themes x presets; pieces cover the canvas edge to edge; no part/ornament/surround drawn; same after bar 1 moved 300 px and bars hidden); `missing_or_mismatched_whole_draws_todays_parts_call_for_call` (+ devil2 uhd, + an ornament offset change, both sides load OrnamentsData); `ring_image_replaces_the_surround_only_on_its_rectangle` and its helper `apply_moved` removed (ring feature gone).

## Gates (raw under `D:\Projects\Project_WF\_local_only\rf27\work\step86\`)

| Command (Git Bash, repo root) | Verdict line |
|---|---|
| scratch build+check into trial-root (`trial.py`) before ROUNDING | `whole checks=39 failed=36` — all `render max=1` (8-bit over-compositing order); spec 39/39 pass |
| same with ROUNDING=1 (`check_root.py`) | `whole checks=39 failed=0 spec checks=39 failed=0` |
| `spec_negative.py` (paint into bar1/chat1/minimap, shift ring inner 1 px) | `negative spec gate ok=False problems=4` (all four caught) |
| `python -I Collection/tools/hud_whole_art.py --build` | `pieces=442 data=...WholeFrames.lua` (no piece retired) |
| `python -I Collection/tests/composition/parts.py` | `lupa=2.8 cases=23 passed=23 failed=0` |
| `python -I Collection/tests/composition/run.py` | `lupa=2.8 cases=9 passed=9 failed=0` |
| `python -I Collection/tools/luacheck.py Collection/AddOns/DevilForever_Appearance` | `runtime=Lua 5.1 luajit=False lupa=2.8 checked=9 failed=0` |
| `python -I Collection/tools/hud_whole_art.py --check` | `whole checks=39 failed=0 spec checks=39 failed=0` (whole_check.txt) |
| `python -I Collection/tools/ornaments_data.py --check` | `differing=4 stray joins=0` (same 4 alliance join TGAs as before Step 85; unchanged) |
| build dry-run via `step85/build_wrap.py` | `dry-run folders=30 files=4244 target=...DevilForever-0.1.5.zip` |
| `--selftest-ingest alliance` | `selftest-ingest alliance folder=C:\Users\lksz1\AppData\Local\Temp\whole-selftest-54i426qu failed=0` (and earlier ...-q1l6cbez; OS temp, to clean) |
| negative ingest (bar1 painted in uhd) | rc=1 `FAIL alliance uhd gates ... openings_unchanged=False ... changed bar1=9`; nothing written for uhd |
| `--export alliance D:\...\step87\alliance-input` | 3 x `spec=PASS`; files whole-/frame-<preset>.png + spec.json |
| `--sheets D:\...\step86\sheets` | 52 PNGs (13 themes x qhd,uhd x plain/openings) |

## Spec gate results

All 13 themes x 3 presets pass: ring inner == Dominos bars 1-3 button union of the preset formula; no decoration
pixel inside chat1-3 / minimap (inset by section border) or the bar button rects. Note: the crest of every theme
except devil and devil2 sits inside chat 3 (designed; e.g. uhd [3604,1888,3828,2112], 10886-17618 px).

## Decisions / unverified

- Dominos are not moved by Composition: the preset DominosDB formula already puts the buttons on the design box and the gate proves the painted ring's inner edge equals it; when the whole applies, nothing is measured. A user-moved bar keeps the ring at the design box (no re-pin). Active re-pinning of Dominos frames left as a decision.
- With the whole applied the ring is painted even when Dominos is absent or bars are hidden.
- Ring and above-surround pieces now draw at BACKGROUND under the buttons (before: surround strata over the buttons); the gate shows none of them reaches a button rect.
- Not run in the game client. Sheets not looked at by me (image review is the reader's job).

## Step 86 review fixes

Read: `Collection/tools/hud_whole_art.py` 577-627 (`ingest`), 630-650 (`selftest_ingest`), 497-510 (`KEEP_OUT`), `cut_write`, `retire_stale`, `rejoin`, `write_manifest`, `load_manifest` (same file, written this session).

Impact map:

| Place | Verdict | Reason |
|---|---|---|
| `ingest` size branch (`continue` before pop) | change | a failed preset must leave entry and files untouched (decision: untouched = keep the old entry; the comment "gets no entry" is replaced) |
| `ingest` openings-fail branch (pop of old entry) | change | same rule: no pop, nothing written |
| `ingest` write path | change | pieces are cut into a staging folder (OS temp), re-joined there, and copied into root only after every gate passes; stale pieces retired only then |
| `ingest` gates | change | new ring-band gate: inside ring outer minus inner, every pixel opaque (alpha 255) in today's image must stay alpha 255; reported per side (top/bottom/left/right) |
| `KEEP_OUT` text (spec.json rules) | change | state the ring band rule as checked |
| `selftest_ingest` | change | adds negatives: ring band gap (uhd, one column next to the inner edge cleared) and size mismatch (qhd) into a root that already holds a passing ingest; root files + manifest entry for those presets must be byte-identical before/after |
| `check`, `build`, `export`, Lua, tests | none | ingest-only change |
| step87 `spec.json` already exported | change (re-export) | rules text changes |

Changes (`Collection/tools/hud_whole_art.py`): docstring `--ingest`/`--selftest-ingest` paragraphs; `KEEP_OUT` ring band sentence;
new `ring_band_gaps(d, painted)`; `ingest` rewritten (all pre-write gates size / openings_unchanged / ring_band_opaque first;
pieces cut into an OS-temp staging folder `whole-ingest-*`, re-joined there, copied into root and stale pieces retired only when
every gate passed; a failed preset neither writes nor pops its entry); new `root_state`; `selftest_ingest` adds the two negatives
(uhd: innermost opaque column of the ring's left side cleared; qhd: canvas one row short) with byte-level root comparison.

Gates (raw under `_local_only\rf27\work\step86\`):

| Command | Verdict line |
|---|---|
| `--selftest-ingest alliance` (first try, negative cleared column ix1-1) | `negative uhd ring band gap: failed gates=0 root unchanged=False` — that column is already alpha 0 today (see finding), so the negative was wrong; changed to the innermost opaque column |
| `--selftest-ingest alliance` | rc=0 `PASS ... negative uhd ring band gap: failed gates=1 root unchanged=True` (`ring band gaps left=80`), `PASS ... negative qhd wrong size: failed gates=1 root unchanged=True`, `failed=0 negative failed=0` (selftest3.txt; folder C:\Users\lksz1\AppData\Local\Temp\whole-selftest-e5xsu9cs, also ...-ksebfh1v; plus whole-ingest-* staging folders in OS temp) |
| negative ingest (bar1 painted, uhd) into fresh neg-root3 | rc=1 `FAIL alliance uhd gates size=True openings_unchanged=False ring_band_opaque=True | changed bar1=9`; neg-root3 holds only fhd, qhd |
| `--check` | `whole checks=39 failed=0 spec checks=39 failed=0` (whole_check2.txt) |
| `--export alliance ...\step87\alliance-input` (spec.json rules text) | `export alliance -> D:\Projects\Project_WF\_local_only\rf27\work\step87\alliance-input` |
| luacheck Appearance | `checked=9 failed=0` |

Finding (`ring_margin.py`, ring_margin.txt): today's alliance whole image is transparent (alpha 0) between the painted ring and the
bar openings — 1 px on every side in fhd/qhd, 2 px in uhd; every other theme is opaque right up to the openings (0 px). Not fixed
(art); relevant to the Step 87 brief.
