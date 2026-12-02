# Tauren native fitting implementation

Ownership: tools/tauren_pilot.py, tauren-pilot/, Themes/tauren/Parts and Ornaments only. No commits or deletion. Parent owns artwork, shared manifest and final documentation.

## Inputs and recovery reading
- Parent task/messages: Tauren dedicated rf27 scope; post and half-log supplied; painted two band sets and diamond preserved; broad RIGHT end with X binding/bone pin.
- User AGENTS instructions supplied in chat: complete. No root AGENTS.md in rf27.
- tools/orc_pilot.py 1–265; 28-devil-structure/tools/final_runtime.py 1–218; Collection/tools/hud_parts.py 1–286; tools/tauren_preview.py 1–66.
- Collection/codex-briefs/appearance-29-theme-decoration.md 1–165 (including separate 46–112 window after output truncation).
- geometry.json: presets screen/border/part_sizes/surface_bounds/ribbon/status/joints/panels/desired_surround_outer/aux; DB fields extracted.
- change-control and file-reading SKILL.md complete; impact analysis, ownership, comments, runtime verification, full-file reading policies complete; git-safety complete including second 35–48 recovery window.
- Both supplied PNGs visually inspected directly, source alpha bounds measured.

## Change list and impact map (before implementation)
| Place | Type / search | Impact | Reason |
|---|---|---|---|
| tools/tauren_pilot.py | New entry, search tauren_pilot/tauren-pilot/ornaments.json across 29 | Together | Dedicated Tauren generator, no existing caller |
| tauren-pilot/* | Generated manifest, checks, native PNGs | Together | Parent preview consumes joins, parent merges manifest |
| Themes/tauren/Parts/* | Runtime consumer final_runtime.render -> hud_parts.read_tga | Together | Fixed alpha, same dimensions and names; RGB material from Tauren sources |
| Themes/tauren/Ornaments/* | Manifest consumer future renderer | Together | Native end fittings; QHD/UHD inner join explicitly proposal only |
| artwork/tauren-post.png and tauren-half-log.png | Producer parent ImageGen; actual RGBA/bounds checked | Check only | Preserve originals, technical crop/resize/sampling only |
| geometry.json and Composition.lua PART_SIZES/PART_SHAPES | Same values, input contract via hud_parts.spec(load_parts()) | Check only | Width14/18/26, border6/8/12, original layout unchanged |
| 28 tools/final_runtime.py, Collection/tools/hud_parts.py | Callees runtime/render/read_tga/tga_bytes/spec; full source read | Check only | Actual Lua Apply chain reused without editing frozen helpers |
| tools/tauren_preview.py | Caller/output consumer, full source read | Check only | Parent merges shared manifest; reads named proposal joins |
| Collection/tests/composition/{parts,run}.py | Existing locked runtime tests | Check only | Run existing entry points; no test edits |
| tools/orc_pilot.py, shared ornaments.json | Twin generator/schema search | Check only | Other worker ownership; own manifest contains tauren only |
| Other twelve themes, Lua, 28 outputs | Scope and historical records | No impact | No writes |

## Execution
Pending. Raw logs go to a new Python tempfile directory per run; verdict lines retained here.

### Run 1
- Command: `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py`; rc=0.
- PASS native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_diff=0 crest_diff=0 TGA_roundtrip_diff=0. Body clear FHD .992521, QHD .943813, UHD .896478; status luma max17.202 all presets.
- Raw generator output: scratch tauren-pilot-5syrssik/run.log.
- Command: `python -X utf8 Collection/tools/hud_parts.py --check`; rc=1. `part files=660 problems=12 shipped table compared=True`. All12 are Tauren surround repeat-axis lighting 25.2 >24. Raw output scratch tauren-check-ogf827nq/hud_parts.log.
- Visually inspected fhd-light.png and uhd-proposal-light.png: post color bands/diamond visible; half-log on rail and outer face. Repeating wood brightness requires reduction. Scope of fix: wood_surfaces only, consumed by same borders/surround/status; source unchanged. Also make rivet sample proportional to alpha-cropped source so parent can replace artwork dimensions.

### Run2 and final source replacement
- Run2 command generator then hud_parts --check; both rc=0. `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-final-hiro5shq/{build,parts}.log.
- Parent replaced both source PNGs during this interval, so run2 is intermediate only. Latest post/half-log visually inspected in full after replacement: carved bovine head, triangular red/teal bands twice, horn/rope/bone horizontal socket.
- Final source sampling fix: status pattern selects the strongest source color variation across columns, independent of hardcoded palette/absolute image dimensions. Add exact final source SHA256/canvas/alpha_bbox to checks and measure protected rendered RGBA diffs against same-material/no-ornament Lua render. Impact confined to own generator and outputs.

### Final source run
- Commands: `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py`; `python -X utf8 Collection/tools/hud_parts.py --check`; `python -X utf8 Collection/tests/composition/parts.py`; `python -X utf8 Collection/tests/composition/run.py`. All rc=0.
- Verdicts: native presets3 light/dark6 protected_overlap0 fixed_alpha_diff0 crest_diff0 TGA_roundtrip_diff0; FHD body_clear=.993033/status19.316; QHD .937215/18.615; UHD .884937/19.615. `part files=660 problems=0 shipped table compared=True`. `lupa=2.8 cases=18 passed=18 failed=0`; `lupa=2.8 cases=8 passed=8 failed=0`. Raw scratch tauren-latest-874xh_pa/{build,parts,composition-parts,composition-run}.log.
- Actual latest QHD proposal/light and FHD supported/dark visually inspected. Both painted band sets and carved head retained at native post width.
- Parent pinpointed bone pin source range x=.91–.95/y=.43–.52; corrected rivet RGB crop to this new source location. Impact: rivet RGB only and native renders; circle alpha unchanged. Final targeted rerun follows; prior Lua layout tests remain valid because no Lua/layout or alpha changed.

## Added upper wing ornaments (parent follow-up)
Parent requested render-only omission of all Tauren rivets (upper/lower), retained fixed-spec rivet TGA; new divider1_top…4_top red-wing artwork. Source supplied by parent as artwork/tauren-wings.png.

| Place | Type / search | Impact | Reason |
|---|---|---|---|
| tauren_pilot.py run() / native previews | Caller uses runtime.render placement list | Together | Filter rivet only in proposal rendering, product Lua untouched |
| divider1_top…4_top TGA ×3 + tauren-only manifest | New optional layers / existing anchor schema | Together | Wing head below outer.y2, body below split+b limited to native post width |
| artwork/tauren-wings.png | Upstream parent generation, RGBA source | Check only | No fake art; wait for source before run |
| Geometry divider anchors, outer, chat inner, end boxes | Same values/input | Check only | New ornaments tested against all protected rectangles |
| Parent shared manifest/tauren_preview.py | Consumer and twin overlay path | Check only | Parent owns merge and render-only rivet filter parity |
| fixed rivet.tga / Lua | Product caller and fixed alpha contract | No further change | Existing texture retained; optional Lua rivet omission is parent handoff |
| Existing tests/hud_parts | Locked tests and callees | Check only | New ornaments outside Parts; actual generator and format checker validate |

## Final native delivery (latest cyan wing source)
- Final image basis: parent replaced tauren-wings.png after the red-wing intermediate. Directly inspected the latest cyan inset wings, red upturned ends and pale carved head; final source SHA256 recorded in checks.json (not the red-wing intermediate).
- Final command: `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py`; rc=0. `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_diff=0 crest_diff=0 TGA_roundtrip_diff=0`. Raw scratch tauren-cyan-wings-ve6n70gc/build.log.
- Final command: `python -X utf8 Collection/tools/hud_parts.py --check`; rc=0. `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-cyan-wings-ve6n70gc/parts.log.
- Package parity/actual anchor-box gate: Python inline reads all manifest TGAs through hud_parts.read_tga, checks canvas/padding/absolute alpha bounds against each declared anchor box and manifest/disk exact parity. rc=0.
PASS ornaments=18 manifest_disk_parity=True format_canvas_padding=0 anchor_box_violations=0
fhd rail_seam_max=7.042 limit=10.583 wing_width=58 offset=[-29, -4]
qhd rail_seam_max=2.359 limit=12.281 wing_width=70 offset=[-35, -4]
uhd rail_seam_max=9.125 limit=11.542 wing_width=94 offset=[-47, -4]
Raw scratch C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{460a4e50-5a51-4401-a240-e3fbaadad3e6}\Temp\tauren-cyan-package-0oe3sz5g\package.log
- Native side-contact measured opaque rows at alpha>=230: FHD15, QHD47, UHD95 per side; full outer-to-rail gap plus bearing row5, min alpha252/251/251. Protected render RGBA changed pixels0 in all8 protected rectangles ×3 presets; fixed alpha0 and crest bytes0.
- Body clear fractions .993033/.937215/.884937; status max luma spreads19.316/18.615/19.615.
- Product edits48 existing Parts TGAs (16×3); crest TGAs preserved. New18 Ornaments TGAs (end pair+4 upper dividers per preset), native light/dark PNGs and tauren-only manifest/checks.
- QHD/UHD supported end width214/320 and inner joins15/113 are separate proposal PNGs. FHD width55 is fully supported. Full connection previews use *-proposal-light/dark.png for QHD/UHD.
- All previews are actual Lua Apply layout simulations reading product TGA, with optional ornaments composited afterward. The run() preview excludes all rivet placements; product Lua still draws stock rivets until parent implements theme-specific omission. Existing 18+8 Lua tests passed before this render-only wing addition; no layout/Lua changed afterward.
- Own self-check: changed generator fully read, output FHD/light and UHD/proposal/light directly inspected after latest cyan source. No new artwork generated; only source technical crop/fit/sample. No delete, commit, edits to other workers or other12 themes.
- Recovery read range correction: hud_parts.py1–269, tauren_preview.py1–64; tauren_pilot.py final1–346.
- Next: parent shared manifest/preview merge, independent review and game verification. Game filtering/text readability unverified here. No user decision requested.

## Follow-up: remove bovine face from vertical post only
- Parent: replace upright face above first painted band with same-width grain sampled from central long bare wood; preserve both painted bands exactly, wings/corners/rails, source PNG unchanged.
- Impact: new post_without_face() only feeds frame_parts deck_joint upright; POST remains original for wood_surfaces/status palette. Other parts/ornaments and source image are check-only. Baseline SHA256 of all69 Tauren product TGAs saved as face-removal-before.json before edit; only3 deck_joint files may change.
- Latest cyan wing basis from preceding run preserved; no additional image generation.

## Follow-up: align upper wing face width with post
- Direct source inspection with technical_face_guide.png: main upright forehead walls are around alpha-crop x=.38/.62; the broader .36/.635 envelope includes bevel transitions onto the teal panels. This boundary selection is the implementer’s visual judgment. Source alpha32 crop=(46,155,2127,596), size2081×441.
- Impact: fit_wing_face() only changes native wing center horizontally; target14/18/26px. Outer wing geometry/height/endpoints and pixels outside x=.30–.70 remain exactly unchanged. Scope of final TGA differences compared with pre-face-removal snapshot:3 deck_joint +12 divider_top only. Two painted upright bands/other parts/ends/source PNG remain unchanged.
- Before/after widths are saved in checks.json wing_face_fit; outer wing unchanged is asserted on actual pixels.

### Final incremental verification
- To preserve both colored bands at exact native pixels, after faceless source resizing the native lower region from23.5% of upright height is copied verbatim from the original upright. Asserted byte equality for that complete lower region; no source PNG edit.
- Commands generator and hud_parts --check both rc=0. `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_diff=0 crest_diff=0 TGA_roundtrip_diff=0`; `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-delivery-final-m8mjyb8k/{build,parts}.log.
- Actual product-byte comparison against face-removal-before.json: changed only ['Ornaments/qhd/divider1_top.tga', 'Ornaments/qhd/divider2_top.tga', 'Ornaments/qhd/divider3_top.tga', 'Ornaments/qhd/divider4_top.tga', 'Ornaments/uhd/divider1_top.tga', 'Ornaments/uhd/divider2_top.tga', 'Ornaments/uhd/divider3_top.tga', 'Ornaments/uhd/divider4_top.tga', 'Parts/fhd/deck_joint.tga', 'Parts/qhd/deck_joint.tga', 'Parts/uhd/deck_joint.tga']. All other Parts/Ornaments byte-identical.
- Actual face width/full-wing width measurements: [('fhd', {'face_before_px': 14, 'face_after_px': 14, 'total_width_before_px': 58, 'total_width_after_px': 58, 'face_source_fraction': [0.38, 0.62], 'height_unchanged': True, 'outer_wings_rgba_diff': 0}), ('qhd', {'face_before_px': 17, 'face_after_px': 18, 'total_width_before_px': 70, 'total_width_after_px': 70, 'face_source_fraction': [0.38, 0.62], 'height_unchanged': True, 'outer_wings_rgba_diff': 0}), ('uhd', {'face_before_px': 23, 'face_after_px': 26, 'total_width_before_px': 94, 'total_width_after_px': 94, 'face_source_fraction': [0.38, 0.62], 'height_unchanged': True, 'outer_wings_rgba_diff': 0})]
- FHD original forehead width was already14px; QHD17→18, UHD23→26. Total wing widths58/70/94 unchanged; vertical dimensions and both outer wing ends unchanged.
- Remaining: master independent review and product Lua/manifest integration; no commits by this worker.

- Final self-check: tauren_pilot.py current 392 lines; full base1–346 plus all subsequent changed function/caller windows read in full (post_without_face/frame_parts/fit_wing_face/divider_wings/run/checks). work_log.md fully reread through final incremental verification. Final FHD/QHD/UHD light images directly viewed: vertical post faces removed, two painted bands retained, upper face aligned; native light/dark simulation files final.

## Follow-up: extend all four posts through the status band
- Recovery read: current tauren_pilot.py1–392 and this complete work_log.md; parent local task and user AGENTS rules reread. Existing runtime/hud_parts contracts retained.
- Before-state folder: joint-extension-before-z9_wry6e (native light/dark composites,3 original deck_joint TGA files,69 product SHA256 values).

| Place | Type / link | Impact | Reason |
|---|---|---|---|
| frame_parts deck_joint branch | Same border/status/native-width values; generator output | Together | Continue native wood RGB from lower-rail start, fade in status band, preserve final row |
| Parts/{fhd,qhd,uhd}/deck_joint.tga | Runtime read_tga/render consumer | Together | Only14/18/26 opaque columns may change below existing upright; fixed alpha unchanged |
| run()/new --joint-only execution | Caller frame_parts and render; existing optional TGA/manifest inputs | Together | Local rerun reads other product art and existing ornaments without writing them |
| Source POST/wood_surfaces/status patterns | Upstream input / shared palette | Check only | Preserve two bands/source/status background exactly |
| Other Parts/Ornaments/Lua/geometry | Twin output/runtime placement contract | Check only | Baseline hashes and native before/after verify no collateral changes |
| hud_parts checker/existing Lua tests | Locked tests | Check only | Execute format gate and native actual Lua renders; layout is unchanged |

## Scope addition: Orc and Tauren opaque status bands
- Parent explicitly superseded status alpha preservation: both themes now alpha255 across status strip actual deck_fill/deck_cap_left/right rows. Chat alpha92 and every other alpha pixel preserved; joint alpha keeps native opaque mask.
- Recovery read: tools/orc_pilot.py complete1–265; current tauren_pilot.py1–392 and full work_log; current git HEAD 1a018ee9.
- Before-state folder opaque-status-before-pqou9jz5 stores both themes relevant original TGA bytes and all product SHA256 values. Previous step was committed by parent; local status clean before this edit.

| Place | Type / link | Impact | Reason |
|---|---|---|---|
| tools/{orc,tauren}_pilot.py frame_parts and alpha gates | Same status start/end values / TGA producer | Together | Explicitly allow alpha255 only on drawn status rows of3 parts |
| Both themes deck_fill/deck_cap_left/right ×3 | Lua tiled renderer consumer | Together | Full screen status opacity255, RGB unchanged |
| Tauren deck_joint ×3 | Native four-post consumer | Together | Wood RGB continuation only native14/18/26 columns, lower finish retained |
| New local-update execution option | Calling run→frame_parts; manifest/TGA/PNG inputs | Together | Read other current products/ornaments without rewriting them |
| Existing manifests/proposal PNGs/source artwork | Upstream producers and twin metadata | Check only | Existing layout/art retained; current output schema unchanged |
| Existing fixed-alpha checks/checks.json consumers | Locked gate and reported contract | Together | Count changed pixels outside status permission; separately assert status alpha255 |
| Other product parts, Lua, geometry, chat alpha92 | Scope and downstream layout | Check only | Byte/pixel before-after gate proves no unrelated edits |

- Parent follow-up preferred the regular generator. The proposed local-update mode was NOT added. Both regular generators run unchanged entry points; pre/post hashes must show no other product differences. Orc rerun includes the parent-specified same --game-capture file.
- Tauren continuation samples native bottom wood in reverse from the existing foot, matches its first-row RGB exactly, levels each row to that initial brightness and fades smoothly to60% through the status strip. Existing final bottom row remains unchanged.

### Opaque status and post extension — final verification
- Commands (regular generators, no new mode):
  - `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py` → rc0. `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0`.
  - `python -X utf8 References/codex-appearance/29-theme-decoration/tools/orc_pilot.py --game-capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp` → rc0. `PASS orc native presets=3 status_alpha=255 fixed_alpha_outside_status_diff=0 protected_overlap=0`.
  - `python -X utf8 Collection/tools/hud_parts.py --check` → rc0. `part files=660 problems=0 shipped table compared=True`.
- Raw outputs: scratch opaque-status-verdict-jgz0buln/{tauren,orc,parts}.log. The first combined runner yielded without a captured session handle; an attempted diagnostic CIM query was denied and an initial replacement wrapper had a SyntaxError. Corrected collector above returned all actual rc/verdicts; no generator failure was hidden.
- Pixel/runtime gate: Python inline uses current actual Lua Apply and runtime.render. All3 status fill/cap TGA RGBs are byte-identical to prior state; every actual drawn status alpha255, alpha elsewhere byte-identical (therefore chat92 preserved). Both themes ×3 native light/dark status strips have RGB diff0 across the entire screen width.
- Product byte gate: exactly21 changed TGAs = Orc9 deck_fill/deck_cap_left/right + Tauren9 same + Tauren3 deck_joint. Every other product TGA (including both themes all ornaments) byte-identical to opaque-status-before-pqou9jz5 snapshot.
- Tauren joint gate: unchanged alpha, unchanged earlier rows/two painted bands, native changed columns14/18/26 only; first extension row RGB exactly equals preceding wood row, final bottom finish row unchanged. Actual Lua renderer with before/current joint reader substitution: four posts per resolution changed378/558/1014 pixels each (FHD/QHD/UHD); rendered diff outside extension rectangles0.
- Verdict: `PASS product_changes=21 other_TGA_changes=0 status_alpha255=6 status_background_RGB_diff=0 posts_rendered=12 joint_alpha_diff=0 outside_extension_render_diff=0`. Raw scratch status-opacity-gate-xf59yr1r/gate.log; persistent numbers in status-opacity-checks.json.
- Visually checked status-extension-uhd-1x.png (four native before/after crops), final Orc FHD/light and Tauren FHD/light. Continuous darker wood now crosses the lower rail to the status bottom. Updated both themes native light/dark and Orc scene PNGs.
- Final changed diff read in full: orc_pilot.py status-alpha branch/gate/record/print; tauren_pilot.py post_extension, frame_parts, alpha gate/record/print; current comments adjusted to match alpha255. Previous full source reads remain the base coverage. Work log read in full before this appended verification. No Lua/geometry/source images/other themes changed, no commit.
- Handoff: parent index.md/tauren.md refresh and independent review; status-alpha exception supersedes previous alpha162 rule only for these two themes’ actual status rows.

## User correction: cancel the entire post extension
- Parent relayed the user’s correction: return the previously correct structure; only status alpha162→255, no RGB or other changes. This supersedes all preceding post-extension instructions/results.
- Removed this worker’s post_extension function, its frame_parts call and lower-joint branch. The existing native post/rails/status RGB logic is restored; status-alpha255 remains for both themes. No other worker’s edits reverted.
- Verification baseline is explicitly commit1a018ee9, not the extended intermediate snapshot. Must compare both themes all product TGAs directly against git bytes: status rows alpha255 only, all RGB0 and alpha elsewhere0; Tauren deck_joint3 byte-identical. Historical extension comparison PNGs are intermediate records and not the current preview.

### Restored status-only delivery — authoritative latest result
- Removed post_extension/function/call/branch; regular Tauren generator rerun rc0. `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0`.
- `python -X utf8 Collection/tools/hud_parts.py --check` rc0; `part files=660 problems=0 shipped table compared=True`. Raw scratch status-only-restored-ov8hy274/{tauren,parts}.log.
- Direct git-byte and decoded RGBA comparison with1a018ee9: PASS baseline=1a018ee9 TGA_compared=126 changed_status_TGA=18 RGB_diff=0 other_alpha_diff=0 tauren_joint_byte_identical=3 status_alpha255=6 composite_background_diff=0. Raw scratch status-only-baseline-gate-g3zte6xh/gate.log.
- Both themes only9 status TGAs changed each; all126 product TGAs compared, RGB0 everywhere, alpha0 outside actual permitted status rows. Tauren deck_joint3 files exact original bytes. Both themes all3 status strips equal on native light/dark backgrounds.
- Current status-opacity-checks.json replaced the obsolete extension report and now explicitly says post_extension_cancelled=true. Current native previews refreshed; historical status-extension-* before/after sheets are cancelled intermediate records, do not use them as final.
- Changed generator diff rechecked after removal: only status alpha override, matching permitted-alpha gate/report and accurate low-contrast comments remain versus1a018ee9; no extension logic. No commit, no Lua/source/geometry/other theme edits.

## Current-run draft archive
- Parent explicitly requested moving only this run's untracked discarded extension sheets and before folders outside29. Verified5 source paths resolve beneath29, no tracked files in them; archive target resolves beneath the named tauren-status-drafts root. Moved without deletion, verified every file SHA256 before/after.
- Archive: D:\Projects\Project_WF\_local_only\tauren-status-drafts\status-only-106508608976441ea2a89a1963cc7411
- Entries: joint-extension-before-z9_wry6e (10files), opaque-status-before-pqou9jz5 (25files), status-extension-fhd/qhd/uhd-1x.png (3files). Final exact status-opacity-checks.json retained in tauren-pilot; historical tracked material left in place.
- PASS archived_items=5 archived_files=38 hashes_match=True deleted_files=0. Current final previews show restored joints; final source diff and appended status-only verdict reread after cancellation.

## Follow-up: stronger Tauren painted status colors only
- Parent task: Orc approved, unchanged. Tauren status hue is too dull; recover source red-clay/teal chroma while luminance span<=40 and alpha255. Keep posts/lower rail/geometry and everything outside status exactly aca43980. One candidate only, additional analysis images outside worktree.
- Recovery reading: current tauren_pilot.py complete1–400 (1–220 +221–end), work_log previously fully read plus all subsequent appended records and last55 lines; parent task/constraints. Git worktree was clean. Geometry fields actual status/drawn sizes reused without edits.
- Scratch visual comparison folder: D:\Projects\Project_WF\_local_only\tauren-status-drafts\tauren-status-color-z4g6qop7 (before native PNGs from aca43980, no source images edited).

| Place | Type / link | Impact | Reason |
|---|---|---|---|
| wood_surfaces() status tone conversion | Same raw painted sample, sole color producer | Together | Separate target luminance40–74 from source chroma up to0.9, preserve gamut |
| Tauren deck_fill/deck_cap_left/right status rows | RGB consumer; fixed alpha255 | Together | Native colored pattern restored; no layout or alpha changes |
| Tauren deck_joint status visible mask | Same status RGB consumer | Together | Only visible status RGB; alpha/native post above status unchanged |
| Tauren other parts/ornaments + source art | Twin outputs/upstream input | Check only | Exact byte comparison with aca43980 proves no changes |
| Orc products and generator/Lua | Scope boundary | Check only | Do not run or modify; compare hashes against aca43980 |
| checks.json/status report/native PNGs | Validator + downstream preview consumer | Together | Existing generator gates and final luma/alpha/outside-status measurements |
| hud_parts check + Lua renderer | Existing locked gates | Check only | Run actual generator/format check and native light/dark opacity comparison |

### Painted status-color candidate — actual results
- Parent clarified alpha0 RGB inside drawn status rows needs no historical-commit dependency/exception. Existing color route retained; no packing/control-flow changes were added. Canvas padding and all alpha remain unchanged.
- Code change only wood_surfaces status conversion: source luminance mapped40–74, source chroma up to0.9 with per-pixel gamut limit; original pattern/sample/phase unchanged. Rim return unchanged.
- `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py` rc0: `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0`. Measured max status luma FHD34.495/QHD34.549/UHD34.588.
- `python -X utf8 Collection/tools/hud_parts.py --check` rc0: `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-status-color-run-ctgwrgy5/{tauren,parts}.log.
- Actual baseline git/RGBA/native-render gate: PASS baseline=aca43980 TGA_compared=126 changed_Tauren_status_TGA=12 alpha_diff=0 outside_status_RGBA_diff=0 Orc_byte_identical=57 native_outside_status_RGB_diff=0 status_light_dark_RGB_diff=0. Raw scratch tauren-status-color-gate-m8jhisas/gate.log. Persistent exact metrics status-color-checks.json.
- Product change scope:12 Tauren status RGB parts = deck_fill,deck_cap_left,deck_cap_right,deck_joint ×3. Same alpha255; no post/painted upright bands/lower horizontal rail, ornaments, source or Orc changes.
- Native FHD/light and UHD/proposal/light directly viewed: red-clay and teal triangular pattern visible at1:1; one candidate retained. Extra before image copies only outside worktree in tauren-status-color-z4g6qop7.
- Latest authoritative color report is status-color-checks.json; previous status-opacity-checks.json remains the historical pre-color baseline report.

## User color correction: match the worn upright band palette
- The preceding broad chroma-restoration candidate was judged too strong and is intermediate only. Parent now requires direct actual lower-post red/teal pixel samples, brightness reduction only, and a quieter bright border. Preserve all prior alpha/layout/Orc/outside-status constraints.
- Direct native lower-band pixel pool inspection: FHD red(139,57,30), teal(94,129,111), edge(202,152,97); QHD red(133,57,32), teal(90,127,107), edge(199,153,101); UHD red(131,52,28), teal(89,128,109), edge(209,160,103). Each is an actual pixel nearest its material pool median, not an invented palette or a global saturation setting. Native pool source is original post resized identically to the product upright; exact coordinates/HSV saved in final palette report.
- Same impact map as preceding task. Only wood_surfaces status conversion changes again: material-specific sampled RGB anchors, red/teal preserve source hue/saturation and reduce brightness; border is darkened separately. No alpha/geometry/control-path/source change.
- Strong intermediate native previews copied outside worktree under tauren-status-color-z4g6qop7/strong-intermediate-*.png before replacement.

### Continuous source-color correction
- Parent actual enlarged inspection found hard hue-class edges and an excessively dark cream outline in the preceding material-mask candidate. That candidate is discarded/intermediate; native copies archived outside worktree as hard-class-intermediate-*.png.
- Removed hard hue classes and all material-mask recoloring. Following parent’s concise candidate: preserve original raw RGB proportions, map luminance continuously36–68 and blend only8% neutral gray at the same luminance. Source anti-aliasing and cream-brighter-than-pigment order stay continuous.
- Prior comparison collector completed product gates but then failed an Orc-source raw git-bytes comparison because LF blob bytes were compared with CRLF worktree text. Actual Orc57 TGA bytes were identical. No source change was made to Orc; final source check uses git diff normalization.

## Latest correction: repeat one complete lower-post motif continuously
- Parent directed source alpha-trim x≈.207–.793/y≈.748–.861: one teal apex, red-clay sides, upper/lower cream bands. Original automatic wide selection and mirrored status tile removed.
- Parent explicitly permits deck_joint status rows alpha0 so the already opaque deck_fill/caps show continuously; every pixel outside status keeps its alpha. This is the sole new alpha exception and supersedes the previous all-alpha-preserved check for joint status rows only.
- Impact: wood_surfaces crop/atlas/status width; frame_parts status samples use status_strip.width independently of rim.width; deck_joint status alpha0; alpha gate explicitly validates0 for joint and255 for fill/caps. Other source/geometry/Orc/parts unchanged.
- Repeat source cells at high resolution in one direction, scale the whole atlas uniformly to width256 once, crop/pad at most a cream edge row to native status height. Source edge feather only2.5% at V-valley boundary. Preserve natural unit aspect instead of forcing a16/32px unit.
- The previous continuous-color candidate is also intermediate for pattern selection; latest full-width output will be validated against an uninterrupted repetition of the native256 tile.

### Final one-motif delivery — latest authoritative result
- Exact alpha-trim source299×2112; selected cell(62,1580,237,1818),175×238. Directly viewed source-single-cell.png: one teal triangle, red-clay sides, upper/lower cream rails. No mirrored duplication or wide irregular automatic sample.
- Native256 atlas uses16/15/12 identical same-direction source cells. Actual pitch16/17.066667/21.333333 px; uniformly scaled source heights22/23/29, with only a cream edge row padded/cropped to native22/24/28. Rim64 and status256 are indexed independently.
- `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py` rc0; `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0`. Max luminance spreads32.363/32.363/32.036.
- `python -X utf8 Collection/tools/hud_parts.py --check` rc0; `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-one-motif-run-eaxmts9z/{tauren,parts}.log.
- Final git/TGA/actual Lua FULL WIDTH gate: PASS one_motif_source=175x238 TGA_compared=126 changed_Tauren_status_TGA=12 outside_status_RGBA_diff=0 Orc_byte_identical=57 FULL_WIDTH_tile_RGB_diff=0 black_white_background_RGB_diff=0. Raw scratch tauren-single-motif-gate-l761zjuc/gate.log; exact values in status-color-checks.json. Joint status alpha exception308/432/728 pixels; only that status overlay clears, final fill/caps remain255 and black-vs-white composite RGB0 across every status pixel.
- Posts, lower horizontal frame, geometry, ornaments, all status-outside pixels, Orc57 products/Orc generator and Composition.lua unchanged relative aca43980. Only12 Tauren status RGB/authorized joint-alpha TGA files differ.
- Direct enlarged visual self-check: FHD and UHD original post-bottom band and new status, plus exact source cell, under D:/Projects/Project_WF/_local_only/tauren-status-drafts/single-post-motif-1zhlol5d/. Triangles keep one apex and same orientation; no joint phase reset, no smaller mirrored peaks or hard hue-class rust edges.
- Master notified as soon as the full-width checks passed. Final normal PNGs fhd-light/dark.png, qhd-proposal-light/dark.png, uhd-proposal-light/dark.png. Extra images remain outside worktree. No commit.

## Latest correction: flat planar paint, no cylindrical/grid seams
- User rejected the cylindrical source shadows repeated on a flat status ribbon. Previous source-copy candidate is intermediate; native copies archived outside worktree at D:\Projects\Project_WF\_local_only\tauren-status-drafts\planar-status-y20tx98c.
- Same source cell supplies material swatches only: red interior x.08–.18/y.15–.45, teal interior x.42–.58/y.40–.72, cream interior x.20–.80/y.025–.08. Horizontal row means remove every x-dependent source stain; resulting row profiles keep only low-amplitude horizontal pigment variation.
- Native256 one-apex pitch16/17.066667/21.333333 preserved. A simple flat teal equilateral triangle/red remainder with diagonal cream stroke is drawn at8× resolution and reduced once. Upper/lower horizontal cream rails are explicitly x-constant at final pixels, so there are no vertical dark dips on those rails. No generic abstractions/new dependency.
- Same authorized joint-status alpha0, opaque final fill255, outside-status/Orc preservation and full-width runtime gates remain.

### Flat planar final delivery — latest authoritative result
- Only the latest planar candidate is final; preceding direct-cylinder/continuous/hard-class/strong-chroma candidates are cancelled intermediates outside worktree.
- Regular generator rc0: `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0`. Measured luminance spans24.210/26.569/28.775. Raw scratch tauren-planar-status-run-4g7ilvrv/tauren.log.
- `python -X utf8 Collection/tools/hud_parts.py --check` rc0: `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-planar-status-run-4g7ilvrv/parts.log.
- Final actual git/TGA/Lua rendering gate: PASS planar_status TGA_compared=126 changed_Tauren_status_TGA=12 outside_status_RGBA_diff=0 Orc_byte_identical=57 FULL_WIDTH_tile_RGB_diff=0 black_white_background_RGB_diff=0 horizontal_rail_x_RGB_spread=0 red_background_x_RGB_spread=0. Raw scratch tauren-planar-status-gate-57o01soj/gate.log; persistent report status-color-checks.json includes actual RGB/HSV samples, all measured limits and the authorized joint-status alpha exception.
- All126 product TGAs compared to aca43980. Only12 Tauren status files differ; alpha/RGBA outside status0, Orc57 byte-identical, source/Lua/geometry/posts/lower frame/ornaments unchanged. Actual FULL WIDTH1920/2560/3840 status equals a continuous256 texture repetition exactly; black-vs-white background difference0.
- Flat-plane measures: every final upper/lower rail row has x RGB range0; flat red row above the apex also has x RGB range0. Material profiles contain only y-dependent horizontal paint texture. Shape boundaries are8× antialiased diagonals; no cylindrical lighting or vertical shadow columns exist in the generator.
- Direct enlarged self-review files outside worktree: planar-status-y20tx98c/{fhd,qhd,uhd}-planar-post-status-4x.png. Parent notified immediately after FHD/UHD enlarged checks. Final native previews remain the normal tauren-pilot files; no extra worktree image drafts.
- No commit; parent owns final external QA/docs.

## Latest explicit correction: exact native RGB and connected apex
- Parent relayed user’s explicit override: no darkening/luma remapping/gray mix/saturation changes. The old <=40 contrast limit is withdrawn. Actual native lower-post red/teal/ochre pixels are used unchanged as the three flat paints. Masks only select source sample pixels; they do not segment/recolor the output image.
- Source samples are medoids (actual pixel nearest material-pool median) from native deck_joint lower band; exact TGA coordinates/RGB/HSV will be reported. Preserve existing planar8× antialiased geometry except the requested apex fix.
- Apex now exactly rail; base remains status_height-rail. Isosceles sides reach the full inner height, replacing the earlier equilateral min-height dead gap. Source RGB presence and every cell’s first row below the upper rail are asserted.
- Existing status-luma metric remains an observation only; removed <=40 assert, and retained final alpha255/full-width/outside-status gates. Dimmed planar previews archived outside worktree as dimmed-planar-intermediate-*.png.

- Parent input-dependency correction: native palette input now comes solely from crop_art(POST).convert(RGB).resize(native_width,native_height,LANCZOS), which exactly generates the unchanged lower-post band. Removed reading generated deck_joint from wood_surfaces. Actual product-TGA palette equality is checked after generation. Saved69 Tauren product hashes outside worktree before this source-input-only correction; expected output difference0.

- Implementation note: first wear insertion runner stopped at an exact-text replacement assertion before writing code; its following generator run still produced the unworn image. Corrected insertion after reading actual function. The previously intended palette/apex source asserts had not been installed by an earlier text match; they are now explicitly installed and final independent measurements will be authoritative. No failed insertion is counted as a wear success.

## Single wear refinement: coherent peeling patches, not speckles
- Parent enlarged review found the initial step2/high-energy speckles unlike long rubbed grain. That candidate is intermediate, archived as speckled-wear-intermediate-*.png outside worktree.
- Removed step2 sampling and binary energy selection. Larger source red/teal patches rotate into horizontal grain, isolate local structure with5px source blur, then uniformly scale0.4 into contiguous native2–5px features. Cream stays in its horizontal source orientation. A softly blurred energy field supplies continuous weights (60th–92nd percentile), with source-shaped local additive RGB wear only. Different cell phases/orientations remain.
- Keep base pigment RGB untouched wherever the soft wear is0; protect alpha, apex-contact row, outermost rails and mixed antialiased edge pixels. No global tone/saturation change.

## Latest correction: complete wear on the actual8× artwork master
- Parent/user require avoiding native-pixel wear and enlarged-native mock masters. Removed every post-downsample paint/rail overwrite and native wear operation. Source pigment/peeling details now compose on the same8× geometry canvas, then the image is reduced exactly once with area averaging.
- Source patches retain their continuous shapes: Gaussian low-frequency removal and axis-mean removal only, resized directly from source to8× texture fields. Soft68th–93rd percentile weights, per-cell phase/orientation, native2–5px scale; no skipped pixel sampling or binary dot mask.
- Preserved native exact base-color patches, apex-contact strip and outermost rail strips on the high-resolution canvas. Alpha never changes here.
- Export uhd-status-paint-master.png is the actual2048×224 image used immediately before the regular UHD TGA reduction, not a resized native image. A final byte/pixel gate will compare its one reduction directly with the packed TGA. This new PNG is explicitly requested inside tauren-pilot.

## Latest direction: source cell at nearly1:1 artwork scale
- Read parent proof.py complete1–42 and directly viewed one-to-one-proof.png. The patch-based wear master was rejected; archived outside worktree as patch-based-master-intermediate.png.
- Replaced all synthetic plane/patch/speckle overlays with the full175×230 original source cell. Integrated parent reference’s per-material broad horizontal-light correction and smooth hue-proximity blending; all original brush marks/peeling/wood details remain. Palette targets still derive from original native post pixels, not generated TGA input.
- Four-source-pixel edge feather; alternating source-cell mirrors follows parent proof to join the original texture. Continuous vertical UV maps source top0–30/body30–198/bottom198–230 to actual rail/body/rail, keeping top apex in the first body row.
- Exported UHD master remains the actual2048×224 image before the sole native BOX reduction. Source cell and UHD cell are nearly1:1, no small-sample enlargement. All earlier procedural wear candidates are intermediate, not final.

### Direct-source review sample — authoritative latest handoff
- Parent latest instruction: no further variant; keep only the shared direct1:1 source-cell sample as one review point. Final artistic approval is explicitly pending. All prior procedural/patch/native-wear variants are cancelled intermediates outside worktree.
- Regular Tauren generator rc0; `PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0`. `hud_parts --check` rc0: `part files=660 problems=0 shipped table compared=True`. Raw scratch tauren-direct-source-run-umnlnw3v/{tauren,parts}.log.
- Final actual input/output gate: PASS review_only direct_source_cell=175x230 master=2048x224 master_to_TGA_RGB_diff=0 TGA_compared=126 changed_Tauren_status_TGA=12 outside_status_RGBA_diff=0 Orc_byte_identical=57 FULL_WIDTH_tile_RGB_diff=0 black_white_background_RGB_diff=0. Raw scratch tauren-direct-source-gate-j8vkwvs_/gate.log. Current exact report status-color-checks.json marks review-only and approval pending.
- Actual UHD master2048×224, source175×230 cell near1:1, parent proof.py material-lighting correction integrated. One native BOX reduction equals packed deck_fill status exactly after its required96px phase; every FULL WIDTH Lua status pixel also equals the continuous256 texture and is opaque on black/white backgrounds.
- Source artwork, Composition.lua, Orc generator and Orc57 product TGA bytes unchanged versus aca43980; all status-outside RGBA and native render pixels unchanged. Only12 Tauren status files differ; joint status duplicate overlay stays alpha0 as authorized and final fill remains255. Luminance spans129.016/132.397/149.425 are observations only, not gates.
- Directly viewed the actual new UHD paint master and parent quality proof. Source wood grain, chips and painted texture are retained, rather than reconstructed from enlarged small swatches.
- No new variants or further artwork changes after this handoff; no commit. Parent handles user review/docs/external preview.

## Approved eagle support integration
- Parent relayed user confirmation of the right-hand supporting-eagle sample. Implementation scope: tauren_pilot.py, tauren-pilot outputs/checks/own manifest,12 divider*_top TGAs only. Parent handles approval record/shared manifest/external game review/commit.
- Recovery reading: current user AGENTS supplied in chat; no applicable root AGENTS in rf27 (only unrelated Dominos/Chattynator rules found). Change-control SKILL, impact and runtime policies fully reread. Current tauren_pilot.py1–448, work_log.md1–269, proposal_recipe.py1–70 and current tauren_preview.py complete read. Directly viewed approved contact-comparison.png right-hand sample.
- Baseline clean HEAD 863aa764; byte snapshot of all theme Parts/Ornaments, Composition.lua and status master in D:\Projects\Project_WF\_local_only\tauren-status-drafts\approved-eagle-l75mymz3\baseline.json. Recipe SHA256 96e7f7ff025796fc3a129f90aee66dd1684f4fc90f50cc024e6108a892061c00.

| Place | Link/type/search | Impact | Reason |
|---|---|---|---|
| divider_wings() | Caller run(); source tauren-wings.png and approved proposal_recipe.py | Together | Exact3-span8× composition, crown trim and tail mask; widths78/94/126 |
| fit_wing_face()/WING_FIT_STATS/wing_face_fit | Full rg across29 Python/JSON | Together | Dead previous fit/check record removed; replace measured wing_support contract |
| 12 divider*_top TGAs + own ornaments.json | tauren_preview reads width/height/canvas/offset directly | Together | New native14/16/22 height, same outer.y2 and symmetric centers |
| checks.json/native bright-dark PNGs | run() actual Lua render and overlay consumer | Together | Updated supporting wings, measured top contact and protected areas |
| Shared ornaments.json/tauren_preview.py/docs | External caller/twin metadata | Check only | Parent owns merge, canonical own manifest is handoff input |
| Source PNG/geometry/Lua/Parts/end ornaments/status master/Orc | Upstream producers and preserved parts | Check only | No content changes; all-theme byte snapshot validates preservation |
| hud_parts checker/runtime Apply | Locked existing checks | Check only | Normal generator and actual packed TGA render, recipe-equivalence gate |
| Old work_log/status records | Historical record | No impact | Keep old entries, append the new approved result only |

### Approved support integration — exact verification
- Regular generator `python -X utf8 References/codex-appearance/29-theme-decoration/tools/tauren_pilot.py` rc0; native3/light-dark6/protected0/roundtrip0. `python -X utf8 Collection/tools/hud_parts.py --check` rc0; `part files=660 problems=0 shipped table compared=True`. Raw scratch approved-eagle-run-m5_k6z0d/{tauren,parts}.log.
- Independent recipe reconstruction reads actual packed TGAs, compares all12 RGBA results and canvas padding, measures bearing contact and validates absolute offsets. Scene crop reconstruction uses the same approved room/raw runtime parts and matches all4 approved UHD support crops exactly.
- Verdict: PASS approved_eagle_support presets=3 TGA=12 recipe_RGBA_diff=0 approved_UHD_scene_diff=0 other_product_byte_diff=0 protected_render_diff=0 outside_support_render_diff=0. Raw scratch approved-eagle-gate-naurvbo2/gate.log; persistent exact report eagle-support-checks.json.
- Parameters/contact: [('fhd', [78, 14], 14, 27), ('qhd', [94, 16], 18, 39), ('uhd', [126, 22], 26, 47)]. Top y=outer.y2 in every preset; offsets[-39,-4]/[-47,-4]/[-63,-4]. Below split+border only native14/18/26 post columns remain.
- Snapshot gate: only12 divider*_top TGAs changed. Every Parts TGA, end ornament, other theme TGA, Composition.lua and existing UHD status master is byte-identical. Status texture/alpha untouched. Canonical before/after native renders differ only in the4 support boxes per preset; all protected rectangles0.
- Old fit_wing_face and wing_face_fit records are replaced in current checks.json by measured wing_support output; historical work-log entries unchanged. Own ornaments.json updated; shared manifest remains master-owned.

- Existing runtime tests: `python -X utf8 Collection/tests/composition/parts.py`; `python -X utf8 Collection/tests/composition/run.py`. composition-parts rc=0 lupa=2.8 cases=18 passed=18 failed=0; composition-run rc=0 lupa=2.8 cases=8 passed=8 failed=0. Raw scratch approved-eagle-runtime-tests-80msc0s6/{composition-parts,composition-run}.log.

- Final self-check: current divider_wings implementation and run() wing_support caller/record read after execution; dead fit_wing_face/wing_face_fit absent from current code/checks. Directly viewed current FHD/light and UHD/proposal/light native renders; recipe scene-crop equality0 confirms the approved UHD support image itself. Final code 435 lines. No additional changes, no commit.
