# Theme acceptance verifier work log

Ownership: only new `tools/native_redraw_verify.py`, `tools/horde_redraw_verify.py`, and this log. No product changes, commits, pushes, cleanup, or subagents. Other work in the shared tree is preserved.

## Input reading

- Parent work order and supplied AGENTS instructions: full message.
- Active ancestor `D:/Projects/AGENTS.md`: 1–80. No AGENTS.md found at the worktree root or the target's intermediate directories checked with Test-Path.
- User brief `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-30-theme-redraw-spec.md`: 1–128, 129–290. Initial bundled output truncated; relevant missing range was reread separately.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md`: 1–57.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_change_impact_analysis.md`: 1–65.
- Same change-control policy directory: `feedback_code_ownership_scope.md` 1–83; `feedback_code_comment_discipline.md` 1–41; `feedback_post_edit_runtime_verification.md` 1–46.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_review-chunking/references/policies/feedback_chunked_review.md`: 1–80, 81–139. The initial bundled read truncated and was replaced with these complete reads.
- `tools/devil_redraw_verify.py`: 1–220, 221–432.
- `tools/orc_pilot.py`: 1–276 (read only; not executed).
- `../28-devil-structure/tools/final_runtime.py`: 1–218.
- `Collection/tools/hud_parts.py`: 1–269.
- `Collection/tests/composition/parts.py`: 1–300, 301–600, 601–886.
- `Collection/AddOns/DevilForever_Appearance/Composition.lua`: 1–320, 321–604.
- Data inspection by Python: current geometry top-level schema and all preset screen/border/part_sizes/panels/ribbon/status/aux/joints/surface_bounds/desired_surround_outer/inner; shared manifest Horde/Alliance all preset entries and Tauren FHD divider anchor example; Alliance sources.json preset/proposals records; Horde sources.json record keys/proposals. PNG native dimensions measured with PIL (QHD 15×76, UHD 113×108 for both sides of current Horde and Alliance). Baseline 9313a13a band_fill and band_cap_left alpha rows inspected in all presets.

## Change list and impact map (before implementation)

Change: add a reusable native acceptance measurement module and exact no-argument Horde wrapper, reading shipped assets and shared manifest. Add optional CLI `--output FILE` for integration runs into fresh TEMP folders. Normal CLI writes the theme's checks.json. No existing file is edited.

| Place | Type / discovery | Impact | Reason |
|---|---|---|---|
| New native verifier + Horde wrapper | New entrypoint and run(theme) caller/callee | Together | Implement the requested verifier and wrapper contract. |
| Brief §§4–7; devil verifier; hud_parts constants | Same terms and numeric rules; full reading then rg for seam/checker/verifier names | Confirm only | Fixed alpha, protection, native format, transparency, seams, ramp and status thresholds. |
| Theme checks.json | Output consumer named by the brief | Together (new output on normal CLI only) | Parent will run normal CLI once artwork is ready; implementation test uses TEMP. |
| Shipped Parts/Ornaments TGA; shared ornaments.json; proposal PNG; Alliance sources.json | Inputs / producers; inspect actual schema, files and registration | Confirm only | Product ownership belongs to parent. Use no generation or palette-transfer tool at import/run. |
| final_runtime.runtime / parts.onyx_session / visible_parts / Lua Apply | Callees and placement producer; complete source reads | Confirm only | Preserve production registration and actual native positions. Measure transparent composites rather than gameplay RGB previews. |
| hud_parts.read_tga / load_parts / spec | Callees and dimension source | Confirm only | Header errors, canvas dimensions, transparent padding and repeat-axis semantics. |
| status_strip_check.py (parent authored) | Independent §5 producer | Confirm only | Capture exact command, return code and stdout; absent checker is FAIL, never a synthetic PASS. |
| Existing devil_redraw_verify.py | Related implementation, not a twin copy | Confirm only | Its older Horde alpha-162 rule and partial chat sampling must not be inherited. |
| Collection/tests/composition/parts.py | Existing locked tests (located via rg; full source read) | Confirm only | Parent runs §6 after artwork. No existing test consumes these new verifier names (rg found none). |
| New verifier names / old records | Twin copies and history search | No other copy found | rg of target tools and composition tests found no existing native_redraw_verify/horde_redraw_verify references. Existing historical checks remain unchanged until parent's final run. |

## Decisions

- Fixed specs and observations are separate fields in each check. The report is a TGA/Lua simulation, never a game observation or approval.
- Chat scans compose every shipped placement except crest, then scan every interior pixel after all ornament/proposal layers. Crest bytes, source crop/alpha and exact placement are checked separately.
- Contact is measured on a transparent end-ornament-plus-proposal canvas, restricted to actual surround y1:y2. Product-only contact is informational.
- Protection includes every ornament, proposal, and band-cap custom art. Existing baseline band_fill ribbon/metal pixels identify the rail region; upper custom art must not be excluded wholesale by the cap file name.
- Do not execute orc_pilot.py or other product writers. git operations are read-only.

## Execution output

This is an **interim baseline run only**, before replacement Horde artwork. No artwork acceptance is claimed.

1. Attempted normal Windows TEMP creation with `python -B -X utf8 -c "import tempfile; print(tempfile.mkdtemp(prefix='theme-checks-'))"`, then the Horde CLI with `--output <TEMP>/checks.json` and PowerShell redirection to `<TEMP>/run.log`.
   - Created path: `C:/Users/lksz1/AppData/Local/Temp/theme-checks-l127_8ed`.
   - Verdict: redirection `Access to the path .../run.log is denied`; verifier did not launch. `$LASTEXITCODE=0` was stale and is not a successful verifier result.
2. Created `.tmp-theme-checks-f44cn01u` with Python tempfile.mkdtemp inside the writable worktree. Launched the CLI through Python subprocess and attempted to save captured output there.
   - Verdict: output write `PermissionError: [Errno 13] Permission denied` for run.log. Direct CLI repeat with `--output .tmp-theme-checks-f44cn01u/checks.json` reached report serialization and failed with the same PermissionError for checks.json; this is an environment/write failure, not a completed acceptance run.
   - `icacls <that exact own scratch directory>` and `icacls <that exact directory> /reset`: `Successfully processed 0 files; Failed processing 1 files`, Access denied. No permission change succeeded.
3. Fresh usable scratch creation used Python tempfile.mkdtemp with only its directory-creation mode changed from private `0o700` to inherited `0o777` during that call; immediately restored os.mkdir. No product access control changed. This is my environment workaround, not a quoted project rule.
   - Command actually executed by subprocess: `C:/Users/lksz1/AppData/Local/Programs/Python/Python312/python.exe -B -X utf8 References/codex-appearance/29-theme-decoration/tools/horde_redraw_verify.py --output D:/Projects/Project_WF/_local_only/rf27/.tmp-theme-checks-aq7hy4ss/checks.json`.
   - Raw stdout/stderr: `D:/Projects/Project_WF/_local_only/rf27/.tmp-theme-checks-aq7hy4ss/run.log`. Detailed JSON: same folder `checks.json`.
   - Verdict lines: `horde redraw checks=631 passed=618 failed=13 actual_Lua_Apply=True game_observed=False`; `RESULT FAIL`; process return code 1. No stderr and no `*-measurement-completed` error rows.
   - Failed groups: each of the three presets' deck_cap_left/deck_cap_right/deck_fill status alpha and actual status (12 checks total), plus the section5 command (checker had not yet been created). Existing Horde alpha_min=162 was measured; it is not a replacement-art failure or a success claim.
   - All fixed-alpha, protection, body-transparency, full-chat, crest, native, contact, strip, actual-repeat and surround-corner measurements completed. Only current inputs were measured; no blanket claim about future inputs.

The parent subsequently reported that the exact §5 checker now exists. It was not rerun: parent requested immediate return and no further project scratch output. The parent will run the final no-argument verifier after new artwork is placed. Parent also reported the user's replacement completion rule: successful theme -> `Codex/theme-done.txt`, replacing per-theme commits. This subagent still performs neither action.

Additional reading after implementation: new `tools/native_redraw_verify.py` 1–250 and 251–484; `tools/horde_redraw_verify.py` 1–8. This read checked the written interfaces and comments; independent B review remains pending. No additional corner-case tests or product writers were run.

## Return state

Implemented both owned scripts. `run(theme, output=None)` returns a report and writes the theme's checks.json by default; the exact Horde entrypoint needs no theme argument and supports optional `--output FILE`. Report observations and specifications are separate. Later named themes have reusable geometry/colour configuration only; no later artwork or wrapper was implemented.

Independent B review and parent final integration remain pending. One review boundary to retain: the current `actual-status` read is from the transparent Lua layer after the separately measured added-art layer; baseline protected-status overlap is zero, so the observed baseline minimum matches the Lua-only minimum. A separate explicit raw-Lua status record and parsed §5-vs-Lua agreement would make that distinction direct if parent requires it. No such followup edit or rerun was made after the immediate-return instruction.

No existing file, product art, manifest, index, tests, collection tools, or other worker edit was changed. No commit, push, completion marker, cleanup deletion, or subagent. All three scratch directories above remain for parent cleanup; the first two are inaccessible under this runner. No user decision is required to continue the authorized review/fix loop. Runtime model/effort usage was not independently observed.

## Fix addendum — foot anchor and independent status records

Parent requested: correct divider foot placement to status top; measure Lua-only status before ornaments; compare Lua minimum with §5 output even on failure; preserve full command/report fields; test current Horde using --output within the parent's existing OS TEMP run. Formal gate remains parent-owned.

Recovery and new source reading before edits:

- Parent's complete followup and retained initial work order/messages; supplied user AGENTS instructions.
- Active ancestor `D:/Projects/AGENTS.md` 1–80, and confirmed no nearer AGENTS at the previously checked directories.
- Required policy rereads: full_file_read_required 1–57; change_impact_analysis 1–65; code_ownership_scope 1–83; code_comment_discipline 1–41; post_edit_runtime_verification 1–46; chunked_review 1–139 (output truncation around 70–79 repaired by a separate 69–80 read).
- This work log 1–74; own native verifier 1–250 and 251–484; Horde wrapper 1–8.
- `Collection/codex-briefs/appearance-29-theme-decoration.md` 1–165 (truncated middle repaired by 41–115). In particular 70–73 define end/top anchors at split and foot anchors at status top.
- `tools/native_redraw.py` 1–399. Producer `product_position` 221–231 uses status top for foot and split for other anchors. No producer function was executed.
- `tools/status_strip_check.py` 1–75; parser must retain its nine part rows, three composited rows and final result.
- Current shared manifest Horde entries all three presets by Python JSON inspection: 10 entries/preset (ends plus 4 top/4 foot); foot offsets -12/-16/-24, width 36/48/72. Geometry split/status top pairs 860/1052, 1186/1410, 1820/2124. Cached product checks inspected as data: native-theme-redraw-checks/1, 727 checks, 712 passed; no cached file edited.
- Prior integration raw `D:/Projects/Project_WF/_local_only/rf27/.tmp-theme-checks-aq7hy4ss/run.log` fully reread. **Correction to my earlier report:** its section5 command did execute the checker, and printed RESULT FAIL because alpha_min=162. The earlier statement that the checker was absent at that run was my incorrect inference from a failed check name. Raw output now confirms it was present. This corrects that attribution without rewriting historical entries above.

Pre-edit backup: three owned files copied into `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/verifier-fix-qdu4q1dq` (`BACKUP files=3`). The fresh directory used tempfile.mkdtemp with inherited creation permissions as recorded above; no deletion.

| Place | Type / discovery | Impact | Reason |
|---|---|---|---|
| native verifier ornament_position -> decorations -> protection/chat/body scans | Caller/callee; full source + rg ornament_position/product_position | Together | Foot y must derive from status[1], preserving end/top split anchors. |
| native_redraw.product_position and manifest producer | Input producer and parallel position implementation; full native_redraw + actual manifest | Confirm only | Existing producer is correct; do not change it or product files. |
| Brief29:70–73 and brief30 §5/§7 requirements | Same value/rule; full original29 plus retained original30 reading | Confirm only | Foot reference differs from end/top; actual status must be Lua-only and agree with independent §5. |
| verify_preset -> run -> CLI and cached checks.json schema | Output producer/consumer; own full reads, cached schema Python inspection | Together | Preserve observed/specification rows and add explicit status command/parsed records and both status layers to the full returned/saved report. |
| status_strip_check stdout / command | Callee/output parser; full checker read | Confirm only | Keep all measured rows and command result; disagreement and missing measurements are FAIL without hiding either measurement. |
| Horde wrapper | Caller; 1–8 | Confirm only | Exact no-theme-argument entrypoint and --output interface stay the same. |
| Twin implementations / existing locked tests | rg across target tools and composition tests | Confirm only | Producer position is the related implementation, not a file to overwrite. No existing composition test calls this new verifier. Test the real wrapper/current shipped assets; no new test files or mutations. |
| Historical logs / product cached checks | Records | No change | Keep earlier result distinguishable; parent refreshes product checks with the formal gate. |

Implementation and execution result follow below.

Changes made:

- `tools/native_redraw_verify.py`: ornament_position foot anchors now use status[1]; end/top remain split-relative. Lua-only status is measured immediately after the Lua placement composite and before decorations. A separately named decorated-status record retains the later measurement.
- The §5 command now retains command/cwd/returncode/stdout/stderr/final_line and all twelve parsed measured rows, prints the checker stdout, and compares each preset's reported composite minimum and dimensions with Lua-only measurement regardless of the command's PASS/FAIL result. Missing or duplicate measurements cannot produce agreement. All old report fields remain, with `status_strip_check` and per-preset `status` added to both the returned and serialized report.
- Horde wrapper unchanged. No producer, TGA, manifest, tests, collection tools, product checks, or other worker file changed.

Execution (current shipped Horde; local integration only, not parent's formal gate):

- Exact CLI: `C:/Users/lksz1/AppData/Local/Programs/Python/Python312/python.exe -B -X utf8 References/codex-appearance/29-theme-decoration/tools/horde_redraw_verify.py --output C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/verifier-fix-qdu4q1dq/checks.json`.
- Raw stdout/stderr: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/verifier-fix-qdu4q1dq/run.log`; detailed report in that folder `checks.json`.
- Verdict: process return code **0**, stderr empty; `horde redraw checks=734 passed=734 failed=0 actual_Lua_Apply=True game_observed=False`; final `RESULT PASS`.
- Embedded §5 command: exit 0; final `RESULT PASS`; twelve parsed measurement rows. Minimum printed white-text contrast 11.66; all nine part alpha minima 255.
- FHD/QHD/UHD Lua-only status minima **255/255/255**, decorated minima **255/255/255**, and independent §5 composited minima **255/255/255**. All three agreement checks true; section5 dimensions 1920×22, 2560×24, 3840×28.
- All twelve foot box checks pass. Their measured y ranges are FHD **1040–1052**, QHD **1394–1410**, UHD **2100–2124**, matching the actual manifest offsets from status top. Full x/y boxes are in the temporary report.
- Read the final written verifier 1–275 and 276–533, unchanged Horde wrapper 1–8, and the complete 15-line raw run.log. `git diff --no-index -- <backup/native_redraw_verify.py> <current/native_redraw_verify.py>` confirms only the requested position/status/report changes (exit 1 means differences, not a test failure).

Return state: requested verifier fixes complete and locally measured on current Horde. Parent must run the formal no-argument CLI to refresh the product cached checks.json with the new complete fields, then finish independent review/gates. Failure-output preservation is implemented without a success-only conditional; no additional mutation/corner-case test was run beyond the requested current-Horde integration. No user decision, commit, cleanup deletion, completion marker or subagent. Remain available for the same review/fix loop.

## R272 source-packing implementation

New parent scope replaces procedural artwork with original ImageGen source extraction. Own native_paint.py, native_redraw.py and targeted verifier changes only. Parent owns new source images, generation, all theme wrappers, prompt sets, product integration and formal gates. Alliance remains second under the latest explicit request.

Pre-edit reads: appearance-30-review-round1.md 1–43; appearance-30-theme-redraw-spec.md 1–136 and 137–290; tools/native_paint.py 1–146; native_redraw.py 1–399; devil_redraw.py 1–250 and 251–474; artwork/devil-redraw/prompt-set.json 1–73; artwork/faction-redraw/alliance/prompt-set.json 1–140 and 141–261. Existing policy requirements from the preceding same-session reads continue to apply. Viewed the new Horde round1-fhd-paint.png, measured native size 1536×1024, and inspected its full alpha histogram: source foreground peaks at 252/253, maximum254; extraction must not assume source alpha255. rg of native_paint/native_redraw imports identified old per-theme procedural wrappers (parent-owned and being replaced), and preserved preview/position downstream helpers.

Restoration copies of native_paint.py/native_redraw.py/native_redraw_verify.py/this log: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/imagegen-pack-6k3_xqiv`.

| Place | Connection / discovery | Impact | Reason |
|---|---|---|---|
| native_paint.py | Source extraction implementation, full read | Together | Remove all procedural decorative painting; source islands/registration/crops and seam finishing only. |
| native_redraw.py | Packer, guide, placement/preview helpers, full read | Together | Pack source colours into fixed alpha and native placements; preserve helper contracts; add build_imagegen API and isolated destination parameters. |
| native_redraw_verify.py CHAT | New R272 Alliance colour, current module previously fully read | Together | Exact #1B2D5C requested; no unrelated verification weakening. |
| Six-island same-preset atlas | New input producer; visual inspection and PIL alpha/dimension read | Confirm only | Real ImageGen input only; absent or unsuitable source errors must stop rather than invoke procedural fallback. |
| Devil packer + approved prompt sets | Related source-fitting and packing contracts; full reads | Confirm only | Uniform source fitting, native material cuts and seam matching; no approved product rewrite. |
| Alliance 2ed5e5f5 parts/manifest | Preserved input via git show; actual part sizes/alpha | Confirm only | Replace only shoulder body and alpha92 pane backplates, retain all other pixels/bytes as applicable. |
| Per-theme wrappers and old procedural imports | Caller search in tools | Confirm only, parent-owned | Parent replaces wrappers to call build_imagegen; old procedural callbacks must no longer execute. |
| geometry, Lua Apply, hud_parts and actual_parts/complete_layer/previews/product_position | Callees / unchanged consumers | Confirm only | Preserve fixed dimensions, status, native placements, proposal origins and preview flow. |
| Existing tests and cached results | Earlier composition test read; rg found no new packer coverage | Confirm only | Temporary one-preset extraction/packing check only; formal full staged builds and §6 belong to parent. |
| Raw source versus registered native painting outputs | Output consumer / source provenance | Together | Keep raw round1 source immutable; save separate native guide/assembled painting and provenance records. |

Implementation and local one-preset evidence follow below. No product/source/wrapper writes are authorized in this subagent's test.

Implemented:

- `native_paint.py` now contains only generated atlas extraction/registration. Removed Painting, material noise, bevel brushes, code bolts/leaves/curves and decorative polygon authoring. Six semantic search regions use the largest alpha-connected island, then adaptive solid-face crops. The largest component avoids accidentally including the post's top in the right shoulder search box. Same-preset uniform fitting, native socket cuts, generated-face extension and bounded toe trims are recorded; no old decorative source fallback.
- `native_redraw.pack_imagegen_preset(theme,preset,chat,source=None)` is product-independent and returns parts, entry records, ornaments, proposals, registered corners and complete native-source record. Generated upright finial/base pixels supply the new divider top/foot art; rail, status, post shaft and rivet all come from that same atlas. Old fixed alpha masks and exact chat/status rules remain.
- `build_imagegen(theme,chat,output=None,appearance=None,presets=(...),capture_path=None,render=True)` writes isolated output/appearance when output is provided, otherwise the normal product path. It prepares every requested preset before any product writes. Preserved actual_parts/complete_layer/previews/product_position interfaces. build(style) now delegates to ImageGen packing without calling any style drawing callback.
- Raw source remains `artwork/<family>/<theme>/round1-<preset>-paint.png`. Separate outputs are `<preset>-guide.png`, `<preset>-registered-shoulder-<side>.png`, `<preset>-native-paint.png`, gameplay/native previews and `native-sources.json` (source hash/cells/uniform operations/native placements/proposal origins). Preview painting saves in its output directory and cannot overwrite the raw source sheet.
- Alliance branch reads 2ed5e5f5, changes only band-cap shoulder body and alpha92 backplates, asserts zero RGBA changes outside those ownership masks, preserves all other TGA and crest bytes, and leaves rails/status/rivet/dividers intact. Official shoulder alpha>30 height minimums: FHD64/64, QHD64/61, UHD60/60. Unsuitable source raises before product writes. New source is credited in native-sources plus the legacy proposal-registration record, avoiding attribution to the old source for new shoulders.
- Verifier Alliance CHAT changed to exact `(27,45,92)` / #1B2D5C. Other verifier logic unchanged.

Local evidence (all product-independent; parent owns full preset builds, visual acceptance and §6):

1. `python -B -X utf8 -c "... Atlas(<actual Horde round1-fhd-paint.png>,'fhd'); shoulder(...); strip(...); upright(...); finial(...); rivet(...) ..."`: exit0. Six actual foreground cells found; native shoulder55×64, rim6×64, status22×256, shaft180×14, generated top36×13/foot36×12, rivet8×8. This first diagnostic preceded the component-based bbox correction; the later pack used the corrected extractor.
2. `python -B -X utf8 -c "... n.pack_imagegen_preset('horde','fhd','#1A0F0B'); hud_parts.strip_problems(...) ..."`: exit0. Verdict `PACK parts=17 ornaments=10 proposals=0`; all six strip problem lists empty; left/right single continuous socket contacts are y8–63 (55 pixels); `PRODUCT_WRITES=0`.
   - Measurements/provenance: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/imagegen-pack-6k3_xqiv/fhd-pack-record.json`; registered shoulder PNGs in that directory.
3. `python -B -X utf8` with stdin invoking pack_imagegen_preset, actual runtime placements, verifier.compose and verifier.actual_seams: exit0; `STRIPS problems 0`; actual-repeat-cap-seams=True, actual-surround-corner-seams=True, actual-joint-rail-seams=True; `FAILED []`; `PRODUCT_WRITES=0`. Detailed native seam measurements: same TEMP directory `fhd-native-seams.json`. No full formal gate was claimed.
4. `python -B -X utf8` with stdin invoking `n.build_imagegen('horde','#1A0F0B',output=p,presets=('fhd',),render=False)`: exit0; `PACKED horde presets=1 original_ImageGen=True procedural_decoration=False`; `STAGE files=27 TGA_header_problems=0 source_records=1 product_writes=0`; manifest FHD entries10.
   - Raw builder stdout: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/imagegen-stage-j50fnw2_/run.log`; TGA/manifests/native-sources remain in that isolated folder.
5. After strengthening the unchanged-crest writer to copy exact git bytes, repeated only the affected FHD isolated build/writer path: exit0; `PACKED horde presets=1 original_ImageGen=True procedural_decoration=False`; `CREST original_bytes=True parts=17 ornaments=10 product_writes=0`.
   - Raw stdout/verdict: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/imagegen-bytes-t_uswkmt/run.log`. No previous scratch was deleted.

Final written-source reading: native_paint.py1–209, native_redraw.py1–130 and131–447, targeted verifier CHAT line. All decorative packing now derives from generated same-preset pixels; neutral guide rectangles and preview button placeholders remain geometry/preview only.

Return state: shared source packer ready; parent already received the early API notification and is running the real multi-preset Horde pipeline. Alliance preservation and source-height gates are implemented, but its new generated source fit is **not yet measured by this subagent**. No assertion of Alliance visual success. No per-theme wrappers, products, prompt sets, raw sources, index, markers, collection tools/tests or other scripts edited; no commit, git write, cleanup or subagent. Await same-unit fixes if parent's actual source/full gate finds a mismatch.

## R273 shoulder registration correction

Parent identified repeated red-emblem rectangles in the UHD shoulder's remaining 276px. Cause is my Atlas.shoulder generated-face extension: a largest opaque rectangle is not guaranteed to be plain material, and repeating it can repeat the focal emblem. Remove this operation entirely. No focal shoulder/emblem/hammer repetition is allowed. Use width-uniform fit plus transparent top margin, maximum four native rows of top trim, otherwise explicit needs-refit error. Permit a separately generated same-preset original shoulder sheet override.

Pre-edit reading: new parent request fully; native_paint.py1–209; native_redraw.py1–447; this log1–125 and126–170. Existing same-session read policies and prior spec/R272 source reads remain applicable. rg of shoulder/source/pack/build/np.tile confirmed one focal extension site, the pack caller and build caller; periodic rail/status and upright shaft repetition are separate material contracts and remain unchanged.

Backup before edits: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/shoulder-refit-8ffx_oes` contains native_paint.py/native_redraw.py/this log.

| Place | Connection | Impact | Reason |
|---|---|---|---|
| Atlas.shoulder / uniform fit / native source record | Changed implementation and callee; full reads + rg | Together | Remove focal repetition and large toe crop; enforce actual source proportions with clear needs-refit error. |
| Atlas input constructor | Input producer / selected island extraction | Together | Separate original shoulder override needs only left/right islands, preserving the same-preset source hash and crop record. |
| pack_imagegen_preset -> build_imagegen | Call chain / returned provenance / output JSON | Together | Pass optional shoulder_source / per-preset shoulder_sources through without changing ordinary material inputs or downstream preview APIs. |
| Whole same-preset new ImageGen atlas / optional separate shoulder sheet | External producer | Confirm only | Master creates/inspects sources; do not modify generated sheets or repeat focal imagery. |
| Helpers/manifest/proposal origins/Alliance preservation and height gate | Consumers / related rules | Confirm only | Existing native geometry, status and preservation contracts remain; unsuitable proportions fail before writes. |
| Old approved Devil support() | Related fit policy, previously read devil_redraw.py134–150 | Confirm only | Uniform native width and no more than four top trim rows; no decorative fallback. |
| Existing wrappers/tests/historical output | Caller/locked tests/history search | Confirm only | Master owns wrappers and full formal runs. Test actual source inputs only in TEMP or memory; no product writes or new tests. |

Implementation and isolated evidence follow below.

Changes: removed the entire shoulder extension/repetition and height-fit/large-toe-crop paths. Shoulder registration now uses the unique source once, uniform scale from its native width, optional at-most-four-row top trim and transparent top margin. Large height mismatch raises `needs refit` before writes. Atlas can select just left/right cells for a separate original same-preset shoulder sheet; pack accepts `shoulder_source=PATH`, build accepts `shoulder_sources={preset:PATH}`. The separate sheet's source hash/cells/fit operations are nested under `shoulder_source` in native-sources; ordinary rail/status/post sources are unchanged. No painted-rail fallback was added because the explicit refit error preserves focal artwork without guessing plain material.

Executed `python -B -X utf8` with stdin calling current actual Horde pack for FHD/QHD/UHD and isolated FHD build with `shoulder_sources={'fhd': n.atlas_path('horde','fhd')}`. Process exit0 reports the distinct measured outcomes below; it does not mean QHD/UHD sources fit.

- `fhd PACKED`: left/right native55×64, trim0, transparent top margin7, single contact y8–63 (55px), `focal_source_copies=1`. Actual FHD atlas hash `8a469ed5f50d163cde4da6700126a862d6471bf8773a1249429c9930318a2e73`.
- `qhd NEEDS_REFIT`: width-uniform229×158 exceeds229×76 by82 rows. Correctly rejected; no replacement image was fabricated.
- `uhd NEEDS_REFIT`: width-uniform433×297 exceeds433×108 by189 rows. Correctly rejected; no repeated-emblem extension produced.
- `fhd-override OVERRIDE_PACKED`: real same-preset source override uses only left/right cells, retains its separate source record, and completes the isolated FHD writer/manifest/provenance path.
- `PRODUCT_WRITES=0`.

Raw outcome lines: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/shoulder-refit-8ffx_oes/run.log`; isolated builder stdout `builder.log`; source/fit detail `measurements.json`; unique FHD shoulder PNGs and override-stage are in that TEMP folder. No previous scratch removed. Final source reread: native_paint.py1–200; changed pack/build call units native_redraw.py246–265 and396–408, with unchanged surrounding file already read fully before this edit.

Return: two owned files corrected. Master has been told the existing QHD/UHD raw sheets need geometric refit (QHD229:76≈3.01; UHD433:108≈4.01) or proper same-preset shoulder overrides. New R273 hammer sheets/visual inspection and formal build/gates remain master's work. No product, generated image, wrapper, verifier, index or marker edits; no commit, cleanup or subagent.

## Shifted atlas cells and stacked shoulder sheets

New order: actual R273 sheets shift islands below the old cells (QHD shoulder down to618, rim656–735, status799–892, post623–1001). Add global component extraction plus optional `<source>.cells.json` exact cell rectangles; choose the intact source foreground component, excluding isolated matte/extraneous. Auto-use same-preset round1-<preset>-shoulders.png when present; those sheets stack full-width shoulders in top/bottom halves. Devil is a final exception owned by master; do not start it.

Pre-edit reads: current native_paint.py1–200 and native_redraw.py1–450 fully, new work order fully; viewed actual new round1-qhd-paint.png and measured1536×1024 RGBA alpha0–254. Prior user spec/policy and same-unit log remain in context without compaction. Backup of both targets and this log: `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/atlas-cells-koki1qv3`.

| Place | Connection | Impact | Reason |
|---|---|---|---|
| foreground component finder -> Atlas cell constructor | Source producer/callee; full reads | Together | Find complete connected source islands globally; no clipping to old layout coordinates. |
| Source .cells.json | New explicit geometry input | Together (reader only) | Verify mapping against whole connected-component extents, keep hash; no silent partial crop. Parent owns actual sidecars. |
| pack_imagegen_preset -> Atlas selected shoulders | Caller/callee | Together | Automatically select original same-preset shoulder sheet if present; stacked top/bottom full-width regions plus explicit overrides. |
| native source/proposal registration and build_imagegen | Consumer/output contract | Confirm only | Preserve source hashes, geometry origins, unique focal images and strict needs-refit gate. |
| Parts/preview/Alliance preservation/Devil | Downstream protected behavior | Confirm only | No product/test/wrapper edits or Devil execution. |
| Existing actual shifted sheets, optional available shoulder sheets | Inputs / targeted runtime evidence | Confirm only | Inspect/extract to TEMP only. No generated source edits or procedural substitute. |
| Previous fixed CELLS and same-name uses | Twin/rule search in owned files | Together | Replace fixed normal-cell coordinates; retain only semantic names and requested stacked half bounds. |

Implementation and targeted results follow below.

Implemented global alpha>=200 connected-component extraction instead of fixed source cells. The exact selected component supplies the crop and a two-pixel antialias allowance; other components' opaque pixels are removed. Isolated thin border matte is excluded. Optional `source.with_suffix('.cells.json')` maps semantic names to full source rectangles, rejects rectangles that clip the selected connected component, and records the sidecar hash. Raw input size/hash, selected component extents/pixel counts, native registration and source operations remain recorded.

The default `round1-<preset>-shoulders.png` is now selected automatically when present. Its actual dimensions are used, including the supplied 2172×724 sheets. The two full-width connected objects define consecutive rows; the separator comes from the transparent gap between them. A mathematical half-height split was rejected in the initial UHD test because its first object reaches y373 beyond half-height362. The corrected separator preserves that entire object. Original shoulder pixels are used once, with uniform width fit and transparent top margin; the earlier strict refit gate remains.

R278 steering supersedes the earlier Devil exception: original Devil remains untouched, separate devil2 is later work, and this change does not implement it. Six-island primary extraction also recognizes two upper full-width shoulder rows before the four lower material islands. This normal stacked-six branch is implemented but has not yet been measured on an actual new race primary sheet; explicit verified `.cells.json` remains available.

Targeted commands all used `python -B -X utf8` with stdin importing the actual owned tools. Outputs below remain in `C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/atlas-cells-koki1qv3`; no product files were written.

1. Actual `Atlas(n.atlas_path('horde',preset),preset)` for FHD/QHD/UHD: exit0; three `EXTRACTED` verdicts, six cells each; `PRODUCT_WRITES=0`. QHD complete core boxes include left `[50,357,747,618]`, rail `[52,656,984,735]`, status `[52,801,986,895]`, post `[1035,621,1175,1004]`. These are observations, not fixed specification coordinates. Raw `run.log`, data `extraction.json`, extracted PNGs in the same TEMP folder.
2. Actual stacked QHD/UHD `Atlas(...,cells=('left','right'))` and automatic `pack_imagegen_preset('horde',preset,'#1A0F0B')`: initial equal-half extraction passed QHD and correctly rejected clipped UHD; TEMP copy of the actual QHD primary with exact `.cells.json` also passed (`qhd explicit-cells True`). Historical raw `stacked-run.log`, data `stacked-and-mapping.json`.
3. After deriving the real gap separator, actual automatic QHD/UHD `pack_imagegen_preset` calls: exit0, `qhd True`, `uhd True`, `PRODUCT_WRITES=0`. Each side records `focal_source_copies=1`, `top_edge_trim=0`. QHD native229×76 contacts34/34px, transparent top margins39/38; UHD native433×108 contacts58/55px, margins42/47. Raw `stacked-final.log`, full provenance/results `stacked-final.json`, registered native shoulder PNGs named `*-final-registered-*.png`. No full formal gate or visual approval is claimed.
4. Actual primary extraction all three presets, counting extracted alpha>=200 against each recorded selected component's original core count, plus TEMP QHD sidecar shortened by10 rows: exit0; `EXACT_COMPONENTS cells=18 other_core_pixels=0 clipped_mapping_rejected=True product_writes=0`. Rejection: `cell mapping clips a foreground component: region=[50, 357, 747, 608], component=[50, 357, 747, 618]`. Raw `isolation-run.log`, data `component-isolation.json`.

Recovery before this completion addendum: reread complete parent orders/steering and supplied AGENTS message; active D:/Projects/AGENTS.md1–80; assigned full_file_read_required1–57, change_impact_analysis1–65, code_ownership_scope1–83, code_comment_discipline1–41, post_edit_runtime_verification1–46, chunked_review1–139 (truncated middle repaired with70–89 and90–139); current native_paint.py1–294; native_redraw.py1–230,231–453; this work log1–115,116–222; appearance-30-review-round1.md1–43; appearance-30-theme-redraw-spec.md1–145,146–290; devil_redraw.py1–240,241–474; artwork/devil-redraw/prompt-set.json1–73; artwork/faction-redraw/alliance/prompt-set.json1–140,141–261. Fully reread the four short raw logs named above; inspected measurement JSON top-level shapes with Python. The final isolation verdict was confirmed from its saved log after the preceding output had truncated; no inferred PASS was substituted.

Return state: only native_paint.py/native_redraw.py changed in this fix; this log appended. No new tests/scripts, product/source PNGs, per-theme wrappers, manifests, markers, index or other worker edits. No git writes, commit, cleanup or subagent. The actual QHD/UHD automatic shoulder override is ready for parent's full pipeline/formal gate. Alliance real new source fitting and normal stacked-six production input remain unmeasured here. No decision is blocking the parent; remain available for same-unit fixes.

## Alliance two-shoulder-only source input

Parent now supplies original stacked asymmetrical shoulders only in round1-<preset>-paint.png. Read full new order; current native_paint.py1–294/native_redraw.py1–453 and assigned rules are retained from immediately preceding full reads (no compaction). Restoration copies of both tools and this log: TEMP rf27-redraw-3a228ffee628/alliance-two-5g4cwlje. No product output authorized.

| Place | Connection / discovery | Impact | Reason |
|---|---|---|---|
| pack_imagegen_preset -> Atlas | Caller/callee; complete current reads | Together | Alliance raw input has only left/right; do not demand four unused material cells. Preserve raw source hash in the primary record. |
| Atlas two-cell row detection | Input consumer; same source reads | Together | Exactly two disconnected stacked shoulders need not occupy >65% of source width; verify real separated rows. |
| Alliance preservation -> build_imagegen raw writer | Downstream consumer; full pack/build read | Confirm only | Keep non-owned TGA bytes copied from2ed5e5f5, retain zero changed pixels outside ownership. |
| Official shoulder height gate | Same numeric rule; latest order supersedes previous strict64px thresholds | Together | Measure every side/preset; use requested FHD30/QHD40/UHD55 lower bounds and report UHD target55–70 without an unrequested ceiling. |
| Current source PNGs and future wrappers | Producer/caller | Confirm only | Parent owns generation and wrappers. Only QHD is currently present; run available real source in memory/TEMP. |
| Existing tests/twins/history | Prior rg and full source read | Confirm only | No twin Atlas implementation/test consumes the new constructor behavior; preserve existing history. Formal gate and visual inspection remain parent-owned. |

Runtime input finding and linked correction: the first QHD source's longest single opaque source column was the thin outer stroke of its hollow U-shaped frame. Width downsampling mixed neighboring hollow pixels, producing two disconnected3px edge runs rather than an opaque butt face. The linked units are Atlas.shoulder candidate selection -> uniform resize -> existing actual contact gate -> Alliance pack caller. Only these owned units need a change; source generation remains parent-owned. Added optional solid_socket selection using an interior alpha neighborhood sized for the resampling footprint, then retained the existing actual resized-contact gate. The pack enables this option only for Alliance; ordinary Horde registration stays on its existing single-column path.

Implemented: Alliance primary Atlas opens exactly left/right and records the actual original raw hash/size; a pair of vertically separated components is accepted without demanding both be >65% of sheet width. Alliance preservation/writer still uses2ed5e5f5, changes only the two band-cap shoulders and three backplates, and retains all other raw TGA bytes through the existing unchanged writer. Height measurements now collect both sides before failure, include official-end and whole registered height separately, and use requested lower bounds30/40/55 for FHD/QHD/UHD. The UHD55–70 target is recorded, without a new hard upper limit.

Actual `python -B -X utf8` stdin tests (TEMP only):

- Initial QHD pack failed the actual native contact gate. Diagnostic source face318px reduced to two separated3px runs; raw `run-initial.log`, data `socket.json`. The first diagnostic exception handler also encountered the same contact error; no success was reported for it.
- After the solid interior selection, the initial three sources fitted contact, but official heights were FHD15/15, QHD22/25, UHD23/36 and were rejected. Raw `run.log`, data `measurements.json`. A diagnostic-output formatter initially raised `KeyError: operation` because uniform-scale records have no operation key; corrected the TEMP formatter to use get, recorded that failed attempt in `contact-and-link.log`. No product code change was needed for the formatter.
- Final actual `pack_imagegen_preset` calls for both themes/all three presets: process exit0 (outcomes caught and reported individually), raw `final-run.log`, successful source records `final-horde-records.json`. Final FHD Alliance source had been replaced concurrently by parent: raw1341×1173, hash `a3a17b8db182faab598c713592139b18d314a32c91726225ea33b5d338495e34`, cells left/right only. `alliance fhd PACKED`; official heights64/63 and registered64/63. `PRESERVATION outside_changes=0 parts=17` was read from the returned record. This is an in-memory packing result, not a formal gate or visual acceptance.
- Same final run: `alliance qhd REJECTED ... official shoulder heights {'left': 22, 'right': 25} below minimum 40; registered heights {'left': 37, 'right': 37}`; `alliance uhd REJECTED ... official shoulder heights {'left': 23, 'right': 36} below minimum 55; registered heights {'left': 67, 'right': 68}`. UHD's tall inner rise is mostly in the proposal-width region; parent was given the measured difference for source refit. No painting/rescaling was fabricated to pass the height gate.
- `horde fhd PACKED`, `horde qhd PACKED`, `horde uhd PACKED`; QHD original contacts34/34, UHD58/55 retained after limiting the new solid-socket option to Alliance. Every actual pack test writes no product files: `PRODUCT_WRITES=0`.

All raw logs/data/native diagnostic PNGs above remain under the new TEMP `alliance-two-5g4cwlje` folder. Final changed-unit reading: native_paint.py176–225 and226–301, native_redraw.py250–324; unchanged surrounding sources were fully read immediately before this order. Previous restoration copies remain. Product-independent code implementation is complete; current QHD/UHD input height gates remain explicit failures for parent's regeneration/inspection. No products, sources, wrappers, manifest, index, marker, tests or other scripts edited. No commit, git write, cleanup or subagent. Return for the same-unit followup.

## Devil2 staged verifier

New ownership: tools/devil2_redraw_verify.py, minimal shared native_redraw_verify support, and needed staged status adapter. Parent owns all staged/product/art/manifest/preview writes. No Collection Themes/devil2 path may be created. Exact stage is devil2-staging/Themes/devil2; public ornaments.json supplies the active devil2 entries. Actual approved Devil Lua Apply is used as a disclosed layout alias because Devil2 is unregistered. Original §7 plus raw48Part equality, exact end/join alpha and upper-body comparison are required.

Pre-edit reading: new order/messages fully, native_redraw_verify.py1–270 and271–533, Horde wrapper1–8, original status_strip_check.py1–75, final_runtime.py1–218, hud_parts.py1–269. The original spec and R278 review were read fully in preceding same-session recovery. Own current work log retained, no compaction. Backup shared verifier/log into TEMP rf27-redraw-3a228ffee628/devil2-verify-fm81nkhd. The stage/weapon-registration.json are not yet present at this inspection.

| Place | Connection / discovery | Impact | Reason |
|---|---|---|---|
| run -> verify_preset -> decorations -> proposal input | Caller/callee; full source + source paths | Together | Parameterize actual input root, artifact folder, baseline theme and Lua layout alias; ordinary callers keep their real-root defaults. |
| old_bytes and fixed-alpha/crest rules | Input consumer; full shared verifier | Together | Staged Devil2 uses Devil9313a13a alpha and no crest; never ask git for nonexistent staged/new-theme paths. |
| status_command -> original status checker | Caller/parser/output | Together (adapter only) | Execute the untouched checker with its PARTS binding set to staging/Themes; retain complete12rows and report fields. |
| devil2 wrapper extra checks -> staged48Parts / d4bcae92 / shippedDevil | New consumer, real bytes via git/read_tga | Together | Require exact raw bytes and measured alpha preservation; neither stage nor base can be written. |
| Approved Devil ends/proposals/manifest and actual Lua runtime | Input producer/contracts | Confirm only | Compare approved shape/registration/body; Lua alias disclosure prevents claiming public registration. |
| Weapon registration + previews | Parent producer, schema pending | Confirm only | Read actual record before designing measurements; no fabricated source/weapon success. |
| Ordinary theme wrappers, report schema and cached docs | Callers/output consumers; full Horde wrapper/shared module, prior schema knowledge | Confirm only | Keep native-theme-redraw-checks/1 and existing status/measurements/failed fields. New staging metadata is additive. |
| Existing tests/twin implementations/history | Earlier searches/complete source reads | Confirm only | No locked test for staged Devil2 yet; run actual new CLI against stage once parent creates it, one ordinary-root regression. No existing art/tool copy edited. |

Implemented three scoped files:

- New devil2_redraw_verify.py: exact no-argument default stage/preview roots, optional --output FILE, approved Devil Lua layout alias and Devil9313a13a alpha baseline, no crest. Adds independent48Part raw comparisons against d4bcae92 and shipped Devil, end/join full-alpha and placement preservation, upper-body fraction versus reconstructed approved composition, native weapon mask dimensions/thickness/silhouette/original-visible fraction and changed-pixel containment.
- Minimal native_redraw_verify.py support: optional appearance/layout/baseline/artifact roots and additional checks callback. Ordinary callers retain their real-root inputs and original status command. Existing native-theme-redraw-checks/1 fields remain; staged report adds explicit unregistered-layout-alias disclosure. Counts need not be734 because Devil2 has no crest and has only two ornaments per preset.
- New staged_status_strip_check.py: loads the unmodified original status_strip_check.py with runpy, binds that original main function's PARTS global to the staging Themes directory, calls the original main with devil2 argv. Original checker source is never changed. Reproducible command from real repo root: `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/staged_status_strip_check.py devil2 --parts References/codex-appearance/29-theme-decoration/devil2-staging/Themes`. Original source/geometry/Lua/tool imports use the real repo cwd. The report stores exact command, cwd, all output, twelve parsed rows, binding, and original script hash.

Clarification from measurement and parent: approved d4bcae92 Devil deck_fill alpha92 RGB is exactly17,19,20 in all three presets; shipped raw bytes equal that approved source. The parent's literal #000 shorthand conflicted with exact byte copy. Parent explicitly clarified that the user meant same black chat as approved Devil, so configured measured #111314 alpha92. No recolouring was applied. This is a parent clarification, not a user quote or an invented exception.

Parent supplied the weapon record contract and confirmed original_visible_fraction denominator: approved reconstructed end+join alpha>30; numerator those pixels whose native weapon mask<128. Actual producer devil2_redraw.py1–165 was read fully. Actual weapon-registration.json inspected as data: approved_revision/layout_theme/staged_parts/presets keys, all three presets and six side records; each native grayscale mask sampled independently. Parent owns native_redraw preview changes and all stage/art/manifest writes; none made here.

Actual runtime commands/results (all my output in fresh OS TEMP subdirectories of devil2-verify-fm81nkhd):

1. `C:/Users/lksz1/AppData/Local/Programs/Python/Python312/python.exe -B -X utf8 References/codex-appearance/29-theme-decoration/tools/horde_redraw_verify.py --output <ordinary-root-xpd56v60>/checks.json`: exit0, stderr empty; `horde redraw checks=734 passed=734 failed=0 actual_Lua_Apply=True game_observed=False`; `RESULT PASS`. Raw complete stdout in ordinary-root-xpd56v60/run.log. This confirms the unchanged ordinary real-root path and report shape.
2. Exact staged adapter command above before the complete stage was available: exit1; FHD four measurement rows PASS with alpha255/contrast14.86 minimum, then FileNotFoundError for staging QHD deck_fill.tga. Raw stdout/traceback in staged-status-ohpq8ggw/run.log. This was an incomplete-input run, not a checker success. Original status file SHA256 before/after identical: `cad789bdb4b98fd297b649ccce30a85e6d6e0264a3558f33ebb381ea1a2f013a`.
3. After parent announced complete stage/proofs/previews: `C:/Users/lksz1/AppData/Local/Programs/Python/Python312/python.exe -B -X utf8 References/codex-appearance/29-theme-decoration/tools/devil2_redraw_verify.py --output C:/Users/lksz1/AppData/Local/Temp/rf27-redraw-3a228ffee628/devil2-verify-fm81nkhd/stage-complete-3jsy4dpj/checks.json`: exit0, stderr empty. Verdict `devil2 redraw checks=716 passed=716 failed=0 actual_Lua_Apply=True game_observed=False`; `RESULT PASS`. Raw complete15-line stdout: same folder run.log. No post-run code fixes were needed.

Measured complete-stage results:

- 48/48 raw Parts equal d4bcae92 and shipped Devil; no crest file/placement. Literal chat17,19,20,92 scans pass every pixel of all three panes.
- All six end and four proposal alpha comparison counts0 against both approved and current Devil; approved placement metadata identical. Fixed alpha against Devil9313a13a, format/native padding, protection, symmetry, all repeated/native corner seams and full chat pass.
- Upper-body transparent fractions FHD0.9803037807495459, QHD0.943940764631844, UHD0.9313603026463713; each exactly the approved comparison fraction, change0.
- Native mask sampled thickness left/right FHD4/4px, QHD6/6px, UHD10/10px; all single continuous sampled runs in specified4–6/6–8/8–12 bands and equal recorded facts. Silhouette spill0 and changed RGB outside registered masks0 on every side. Original visible fractions left/right: FHD0.8523706897/0.8653637351; QHD0.8178672135/0.8819264630; UHD0.8003254523/0.8568752702, agreeing with independently recomputed record fractions.
- Original-code §5 adapter exit0, all twelve rows PASS, min contrast14.56. Lua-only/decorated/§5 status minima255 for all presets; all three agreement rows true. Report explicitly says theme_registered=False, registration_overridden=True, layout_theme=devil, baseline_theme=devil, and actual Devil production Lua placements applied to unregistered staged Devil2 bytes; game_observed=False.
- Read-only path check: Collection/AddOns/DevilForever_Appearance/Themes/devil2 does not exist. My only file writes were the three owned scripts, this log and temporary outputs; no stage, product, art, manifest, preview, index or marker write.

Final source reading after implementation: native_redraw_verify.py1–230,231–445,446–559; devil2_redraw_verify.py1–195; staged_status_strip_check.py1–22. Final report data fields and all special measurements inspected with Python; complete final raw output read. Earlier applicable rules/source reads remain same-session, without compaction. No commits, git writes, cleanup or subagents. Parent runs the formal gate and owns artistic/independent review; this return claims the measured stage verification only. Ready for same-unit fixes.

## R279–R286 split faction packing

Latest order supersedes generated weapons: captured JPEG-derived original cutouts and complementary halves only, master-owned at Codex/weapons/{doomhammer,shalamayne}-{whole,grip-end,head-end}.png plus registration.json. Same-preset round2 ImageGen sheet now has only bare left/right bases and rail; no generated weapon. Left base's Horde banner is painted into that new source. New owned split_weapon_redraw.py plus minimal native_redraw hooks; no source/art/product/manifest writes in my tests. Devil2 later work is not started here.

Read full updated appearance-30-review-round1.md1–82 (including latest weapon section/Horde round2/Alliance round2), complete parent R279–R284 order and superseding R285/R286 message; current native_redraw.py1–230 and231–461. Prior assigned rule/spec/current native_paint and work log reads remain in the same un-compacted context. Input schema proposal/physical-fit concerns sent early to parent. Backup native_redraw/log to TEMP rf27-redraw-3a228ffee628/split-faction-0yv1z6qr before edits.

| Place | Connection / discovery | Impact | Reason |
|---|---|---|---|
| New split_weapon_redraw.py -> captured whole/halves registration | New parser/producer chain; latest order | Together (reader only) | Verify recorded hashes/exact complementary crop, one common native uniform scale, no mirroring/warping/redrawing. |
| Round2 Atlas left/right/rail + same-preset round1 Atlas | Inputs/callees; explicit cells mapping | Together (consumer only) | New base + Horde forged rail, all other Horde material remains round1; Alliance retains baseline assets outside shoulder/backplate ownership. |
| native_redraw.pack_imagegen_preset | Caller/callee contract; complete source | Together | Permit supplied source Atlas and fitted corners without refitting old round1 shoulders; reuse existing fixed-alpha and Alliance ownership implementation. |
| native_redraw.build_imagegen writer -> provenance/legacy proposals/previews | Output consumers; complete source | Together | Accept supplied preset packer and separate round2-sources.json; preserve normal defaults and older raw/provenance inputs. |
| Shared geometry/ornaments_parts split/actual Lua preview | Existing helpers/contract; current source and prior full runtime reads | Confirm only | Official end pixels and socket contact are distinct measurements; no protected geometry changes. |
| Existing normal wrappers, checks, source records | Callers/twins/history search in current tools | Confirm only | Parent owns wrappers/formal verifier/artifact publication. No twin new split module exists. Old provenance remains historical. |
| Locked tests / actual input generation | Input producers and tests | Confirm only | No existing split-weapon test; test available real input via in-memory pack and isolated builder, never fabricate source art to claim passing. |

Interim API return while master produces inputs:

- New `split_weapon_redraw.pack_split_preset(theme,preset,chat,placement=None)` returns an in-memory pack. `build_split_faction(theme,chat,placements=None,**kwargs)` uses the ordinary builder's output/appearance/presets/render/capture_path parameters, writing separate round2-sources.json. Optional per-preset placement has uniform_scale/y/left_x/right_x; no rotation, flipping, warping or procedural weapon artwork.
- Captured input reader expects registration.weapons.<name> (or direct <name>) with whole/grip_end/head_end entries as {file,sha256} or filenames plus sha256.{whole,grip_end,head_end}; crop_rect, source_grip_cut_x, cut_x, head_bounds; optional horizontal grip_centerline. Verifies source/crop cut coordinate agreement, each file hash and exact RGBA half equality to whole.crop. Raw capture halves are never changed; uniform whole resize is split at the corresponding native grip column into exactly one copy of each half. Actual master schema is still pending and must be read/adapted before final runtime acceptance.
- Round2 Atlas reads only explicit left/right/rail sidecar cells. New bases fit the real socket, weapon cut edges face inward, tips outward. Native overlay position, actual official-rectangle pixels, projected head/frame height and clipping are separate measurements. Horde rail cell replaces only the round1 rail input; other materials remain same-preset round1. Alliance uses unchanged baseline preservation. Official end height lower gates are Horde30/40/55 and Alliance64/64/55; UHD around62 remains a visual target. No visual-success claim.
- Minimal native hooks permit preloaded Atlas/corners and an injected preset packer/source record filename. Normal callers retain their previous behaviour; legacy Alliance proposal provenance adds round2_shoulders without rewriting the old native-sources.json.

Actual regression command: `python -B -X utf8` stdin loads the pre-edit native_redraw.py backup into a module using the real source __file__, runs both old/current `pack_imagegen_preset('horde','fhd','#1A0F0B')`, and compares every returned image byte/size and entries. Exit0; `ORDINARY_FHD original_flow_pixel_equality={'parts': True, 'ornaments': True, 'proposals': True, 'corners': True} entries_equal=True PRODUCT_WRITES=0`. Verdict/raw single-line output: TEMP split-faction-0yv1z6qr/ordinary-memory.log. This exercises the changed normal pack flow, not the untested split path.

Final input inventory at interim return: Codex/weapons/registration.json absent; no round2 files in either faction artwork folder. Therefore captured reader, actual split packing and isolated full writer are **not yet runtime verified**. No fake input/image was manufactured to replace that test. Read newly written split_weapon_redraw.py1–170 and changed native_redraw units250–273/410–462; the complete pre-edit file was read above. Await actual registered captures and round2 sheets/cells for the same A to execute the real pack/build and return measurements. No product/art/source/manifest/index/wrapper writes, no commit, cleanup or subagent.

## R287/R288 longitudinal dispatch followup

Parent requests helper-only changes: preserve the transverse implementation, dispatch on actual registration.split_axis, support longitudinal upper/lower exact crops and optional nested longitudinal source record. Left upper unchanged, right lower rotated180°, no mirroring. Both cut faces sit on the same straight bottom rail, with meaningful official product pixels even at UHD. Latest review explicitly supersedes the earlier transverse placement; parent retains both reference crops, and owns selection/input/art/products.

Pre-edit: reread complete newest82-line appearance-30-review-round1.md (including weapon/R288 section and Horde round2), current split_weapon_redraw.py1–170, complete new parent order and retained prior order. Other supplied same-session current code/rule reads remain in context without compaction. Backup helper/log to TEMP longitudinal-daj3s1oc.

| Place | Connection / discovery | Impact | Reason |
|---|---|---|---|
| load_weapon -> registration + exact source crop checks | Parser/input producer; full helper/latest order | Together | Choose explicit split_axis and selected source dictionary, verify upper/lower as exact whole y crops; retain transverse hashes/crop agreement. |
| weapon_overlays -> longitudinal native placement | Caller/callee; full helper | Together | New longitudinal path uniformly fits complete halves, rotates lower180°, aligns cut bottom faces to one rail, measures official pixels. |
| pack_split_preset -> source provenance/output | Existing consumer; helper full read and prior native full read | Confirm only except dispatch call | Existing same-theme packing continues consuming returned overlays/proof; no product/wrapper/provenance-path edits. |
| Existing transverse branch | Parallel contract/twin semantic source | Confirm only | Preserve existing pixel transformations/placements, expose selection through recorded axis. |
| Captured files / round2 inputs / formal tests | Parent producer; inventory | Confirm only | Runtime test requires actual supplied data. No fabricated source or product write; TEMP stage only when data appears. |

Actual inputs arrived during this followup. Read registration.json completely as data: weapons doomhammer/shalamayne; captured files whole/grip_end/head_end/upper/lower, all five per-weapon hashes; Doomhammer whole537×247/cut_x183/cut_y123/head353,1,537,247; Shalamayne whole680×183/cut_x129/cut_y80/head160,0,680,183. Both records currently explicitly select transverse. Read all three supplied Horde round2 .cells.json (left/right/rail rectangles); no source or sidecar writes. The latest R288 source interpretation can be selected by parent updating registration or by explicit per-preset placement split_axis='longitudinal'; both the registered and requested axis are preserved in output provenance.

Implemented only helper code in this followup: load_weapon dispatches transverse/longitudinal (top-level upper/lower/cut_y or nested selected alternative), validates actual hashes and complementary crop pixels, and verifies a longitudinal cut agrees with the recorded horizontal grip centreline/source y. The longitudinal path uses complete upper unchanged at left and complete lower rotated180° at right; one common uniform scale, no reflection, no clipping of the fitted half, both bottom cut boundaries on one rail. Defaults fit inside official end width and require measured official alpha>30 pixels. Existing transverse placement is retained. No native_redraw or other script edit in this followup.

Executable latest-R288 API used in tests:

`build_split_faction('horde','#1A0F0B',placements={p:{'split_axis':'longitudinal'} for p in ('fhd','qhd','uhd')},output=<fresh TEMP>,render=False)`

Actual runtime evidence:

1. `python -B -X utf8` stdin loads each actual captured weapon under both axes and calls weapon_overlays for all three presets; then pack_split_preset on actual Horde round2 inputs under both axes. Exit0; both capture hash/exact crop checks pass; all twelve theme/axis/preset overlay calls complete; all six Horde axis/preset pack calls complete. `PRODUCT_WRITES=0`. Full raw verdicts/record data/native overlays and corners: TEMP longitudinal-daj3s1oc/actual-captures-1fkx9gtt/run.log and records.json. No caught ERROR/PACK_ERROR lines occurred.
2. Actual full three-preset latest-R288 isolated build using the API above: exit0; `PACKED horde presets=3 original_ImageGen=True procedural_decoration=False`; `STAGE TGA_files=51 header_strip_problems=0`; `ACTUAL_LUA_SEAMS checks=283 failed=0`; `STATUS exit=0 final=RESULT PASS`; `ROUND2_RECORD_EXISTS=True OLD_NATIVE_RECORD_WRITTEN=False`; `PRODUCT_WRITES=0`. All output remains at TEMP longitudinal-daj3s1oc/stage-longitudinal-zye1lgx1. Summary run.log, native seam rows seams.json, untouched checker bound to the real staged Themes stdout status.log, round2-sources.json and staged images remain there. This is an isolated pack/Parts-format-strip/native-seam/status run, not parent's complete formal §6/§7 gate or visual approval.
3. Actual-source orientation/compatibility run `python -B -X utf8` stdin compares current transverse overlays against the pre-edit helper on both weapons/all presets and independently compares longitudinal native visible RGBA/alpha against upper array unchanged and lower array[::-1,::-1], uniformly resized. Exit0; `TRANSVERSE_EQUAL=12/12 LONGITUDINAL_RGBA_ORIENTATION_EQUAL=12/12 BOTTOM_CUT_FACES_ALIGNED=12/12 PRODUCT_WRITES=0`; differences empty. Full raw verdict: TEMP longitudinal-daj3s1oc/orientation-y_ggw0u9/run.log.

Measured latest-R288 details: Horde half sizes FHD55×13 both, QHD173×40 both, UHD260×60 both. Bottom cut boundaries at local y54/64/92 on both sides. UHD official-rectangle weapon pixels6317/6343; Alliance overlay-only UHD official weapon pixels4356/6599 (no Alliance product build). The complete Horde painted base+overlay official end heights are FHD46/45, QHD55/54, UHD76/78. This is taller than the ~60px UHD visual target because of the supplied bases/banner; parent was explicitly notified. The helper preserves uniform native source fit and reports the discrepancy, without warping or repainting the base. FHD whole-half proportions restrict weapon height to13px in the physical55px span; native legibility remains parent's visual decision.

Post-edit full helper reading1–239, plus actual registration/sidecar inputs and complete raw verdict outputs above. Parent received executable API/result promptly. No product, raw image, sidecar, named-theme wrapper, provenance/approval path or public manifest changed; only helper + this log and new TEMP outputs. No cleanup, git write, commit or subagent. Functional packing/orientation tests completed on actual inputs; formal gate/artistic approval and the next serial theme remain parent-owned. Return for same-unit fixes.
