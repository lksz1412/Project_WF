# Devil / Horde / Alliance native reconstruction

## Scope and recovery
Parent task: reconstruct only devil/horde/alliance from477eb062 art in frozen9313a13a geometry; no pet panel; source colors/material/curves preserved. New supplied left-corner art comes from outputs/capital-hud-477-931/faction-redraw-input/{theme}.png. Ownership: three theme Parts/new ornaments, tools/faction_pilot.py, faction-pilot/ output. No commits or deletion; preserve all other worker changes.

Baseline HEAD2c1e73df; existing unrelated Tauren work_log modification observed and untouched. Inputs are read-only source copies extracted from477eb062, provenance in inputs/source-manifest.json.

Initial changes: new dedicated generator/output only; inspect original whole masters and actual components before material mapping. No placeholder art will be exported as a final corner.

## Latest common-design and palette scope
- User correction supersedes separate faction concepts: all3 share Devil silhouette, geometry, alpha, every metal/corner/part. Factions change color only. No added studs/feathers/horns/patterns; preserve original chat3 faction crests byte-for-byte.
- Horde palette comes only from approved Orc actual metal dark/mid/light and leather colors; metal texture/geometry remains Devil, leather color goes only on Horde fill/ribbon. Alliance keeps broad silver metal, very thin edge gold, no-fabric navy fill, sampled from its477eb062 original. Gold must not spill across broad metal.
- Actual new input is inputs/devil-corner.png, copied from master supplied outputs path with SHA above in source-manifest.json. Original477 images will be read directly from git; current approved Orc palette uses git2c1e73df actual Parts.
- All copied whole/legacy TGA files under inputs/{devil,horde,alliance}/ are historical inspection copies only, not consumed by generator and excluded from suggested commit inputs. They are preserved untouched; no deletion/move. Current source-manifest explicitly separates them from the one real new input.

## Material observations and implementation map
- Original devil/horde/alliance whole PNGs from477eb062 visually read in full. Devil = scratched neutral silver/charcoal metal, curved corner, dark neutral fill. Alliance reference = broad silver, inner thin gold trim, flat navy fill (no fabric). Legacy divider/status TGA copies are inspection-only.
- New devil-corner PNG directly inspected: low LEFT tip, high RIGHT vertical face, transparent background, same worn neutral metal. SHA25697903dc978d0962b4f829b9fe1d2b658e9035dfa677af29f8404a001597ed55b. Reproduction input copied into faction-pilot/inputs/devil-corner.png.
- Horde palette measurement: approved Orc uhd deck_fill top12 rows, opaque3072px, actual15/50/90% luminance pixels RGB(45,36,32)/(57,47,43)/(167,150,137); approved deck_joint opaque red-leather381px RGB(39,17,14)/(59,28,23)/(96,45,37). Palette shapes/textures are not copied.
- Recovery/contract reading: 28 tools/final_runtime.py1–218, Collection/tools/hud_parts.py1–269 complete; master messages latest color-only corrections; existing user AGENTS and previously loaded scope/runtime/impact rules apply. New all-theme product/Lua baseline saved inputs/baseline-hashes.json before mutation.

| Place | Type / search | Impact | Reason |
|---|---|---|---|
| tools/faction_pilot.py | New CLI caller, imports frozen final_runtime→hud_parts | Together | Reproduce9 actual Lua layouts, native materials and optional corners |
| faction-pilot/inputs/devil-corner.png | Upstream new art, exact SHA | Check only | One common shape, no new faction art |
| Git477eb062 devil-whole/alliance-whole | Original texture and color producers | Check only | Devil metal/joins common; Alliance only navy/gold sample |
| Git2c1e73df Orc actual uhd Parts | Approved palette producer | Check only | Metal3 tones/leather colors only, no texture/shape import |
| Three theme Parts | Runtime consumer with9313a13a dimensions/masks | Together | Identical common alpha/relief, color-only faction mapping; crest bytes unchanged |
| Three theme Ornaments/end pair + own manifest | Future ornament renderer and canonical preview | Together | Shared curved support outside full Dominos; QHD/UHD unsupported inner joins separately marked proposal |
| geometry.json/Lua/spec/tests | Same values and locked runtime flow | Check only | Borders6/8/12, posts14/18/26, alpha92/162 fixed; no pet panel |
| Other10 themes, Tauren log, shared manifest, source originals | Work/scope boundary and twin data | No change | Byte baseline and modified path inventory guard |
| Historical inspection copies/source-manifest | Historical record | Check only | Exclude unused duplicate files from commit list; leave them untouched |

## Alliance silver correction after first actual preview
- Parent visual review: broad Alliance metal still retained warm Devil cast/orange ember pixels. Updated only Alliance metal palette path: sample477eb062 Alliance silver face x850–1900/y270–309 plus dark metal y310–334; apply whole-metal luminance-preserving chroma map before the existing thin gold mask. Fill remains navy; alpha/shape/texture/luminance unchanged.
- Impact: palettes() new alliance_silver data, tint() Alliance metal consumer, resulting Alliance Part/corner RGB and native previews. Devil/Horde paths unchanged. No new gold region/design.
- First regular run before correction rc0/9 combinations, protected0/common alpha/roundtrip0. `hud_parts --check` rc0,660 problems0. Raw scratch faction-first-run-oegufnjc/run.log and faction-format-90waqccu/parts.log.

## Official end-box correction
- Parent requires the full original curve fitted independently into legal55/214/320 widths, never a cropped fragment with missing high face. ornaments() now builds full supported art first, with original aspect ratio; previous large433/229 geometry is an explicit proposal only. Official QHD/UHD gap to Dominos15/113px is geometrically unavoidable in the existing end boxes; no new anchor or Lua was introduced.
- Supported and proposal are each composed from Parts independently, so official+expanded full corners are never layered twice. Official representative is now *-preview-* alias of *-supported-*. Full curves *-complete-* are proposal-only forQHD/UHD.
- Parts cap fallback: low-left source-tip material only (no high vertical full corner), fitted to cap width with inner-edge fade and painted above the existing bottom rail. This supplies thin native source finish while avoiding a second rising corner under either overlay. All3 share its alpha/shape. Bottom rail/crest rules remain.
- Changed units: corner source/colour helpers, cap final overlay, legal ornaments producer, render variants, current checks metadata. Existing giant inner-join PNGs are superseded untracked artifacts and excluded from delivery list; preserved, not deleted.

## Full-edge preservation and final gates
- Recovery full reads: change-control SKILL1–28; impact policy1–96; file-reading full-file policy1–91; ownership policy1–101; comments policy1–57; runtime policy1–48; own work_log1–53; faction_pilot.py1–333; final_runtime.py1–218; hud_parts.py1–269. Active user AGENTS and parent full task/correction messages reread. No applicable project AGENTS under these target paths (prior inventory).
- Before final edit, the visible original upright has a thin outer bevel: remove prior forced right2%/bottom0.8% trim, retaining full alpha bbox. This changes supported/proposal scaling heights and keeps the complete original curve rather than clipping its bearing face. Same producer/consumers and scope in impact table above; corner_source + own preview/check metadata together; source PNG unchanged. Backup D:\Projects\Project_WF\_local_only\faction-source-backup-5s8hnvm1/faction_pilot.py.
- Additional requested final gates: actual composited RGB protection, cap finish body occupancy, full-source proportional legal corner, crest hash, other-theme/Lua boundary, product roundtrip, existing part-format check. These operate on actual generated products and production-Lua layouts. Shared ornaments.json is master-owned expected change.

## Final actual execution and handoff
- Exact full-read ranges (correcting approximate counts above): SKILL.md:1–23; feedback_change_impact_analysis.md:1–65; feedback_full_file_read_required.md:1–57; feedback_code_ownership_scope.md:1–83; feedback_code_comment_discipline.md:1–41; feedback_post_edit_runtime_verification.md:1–46; final_runtime.py:1–218; hud_parts.py:1–269; parts.py:1–886; faction_pilot.py:1–351. Own work_log reread1–41 before final additions; current generator reread1–351 after final edit. parts.py read continuously1–260/261–560/561–886. No master planning records read or edited.
- Command: `python -X utf8 References/codex-appearance/29-theme-decoration/tools/faction_pilot.py`; final rc0; PASS9 combinations; protected alpha overlap0 and actual supported/proposal composite RGB difference0 for full Dominos rectangle/aux/status/panel interiors; all common Part/ornament alpha equal; TGA readback RGBA difference0. Body clear including Parts cap finish FHD99.9455%, QHD96.9851%, UHD94.0742% (gate75%). Fixed alpha unchanged outside authorized band_cap finish; native post widths14/18/26.
- Command: `python -I Collection/tools/hud_parts.py --check`; rc0; `part files=660 problems=0 shipped table compared=True`. Raw stdout/stderr only: `D:/Projects/Project_WF/_local_only/faction-final-gates-3410_t77/{generator,format}.log`. Prior scratch runs are intermediate, not final verdicts.
- Final hash boundary gate:535 baseline product/Lua files outside the3 owned themes unchanged;6 Horde/Alliance chat3 crest TGA byte-identical. Master-owned shared manifest synchronized and all3 data equal on direct JSON recompare. No Lua/source-original/other-theme changes by this worker.
- Official full-source end sizes FHD55×17,QHD214×65,UHD320×97; offsets y=-16/-64/-96. QHD/UHD official end to Dominos gaps15/113px remain, no unsupported new anchor. `*-preview-*` and `*-supported-*` are official Parts+legal ornament reference; `*-parts-*` actual production-Lua Parts only; `*-complete-*` QHD/UHD are proposal only. Optional ornaments are separate technical overlay in preview and not newly wired into product Lua.
- Direct visual check after final full-edge export: Alliance UHD dark broad neutral silver/thin gold/navy; Horde FHD light correct common small curve outside full Dominos; Alliance QHD dark full supported curve with gap; Devil UHD Parts-only has low tip finish, Parts+ornament has one rising curve. Native output and both ends are visible in whole-footer PNGs. This is local model rendering, not an in-game observation.
- Delivery file inventory: `delivery-files.json` (162 product files,93 current PNG previews; metadata/tool/new input). Actual new art input is only `inputs/devil-corner.png`. Historical duplicate whole/TGAs and old `*-proposal-join-*` PNGs are preserved unused and excluded. `checks.json`, `boundary-checks.json`, `palette.json` are current retained evidence. No commits. Parent handles independent review, final art acceptance and package.
