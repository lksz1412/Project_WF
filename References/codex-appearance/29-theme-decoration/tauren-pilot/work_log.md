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
