# Brief — Step 73 review B: Codex's 13 redrawn HUD themes (R248, R250)

Role: you are the review B sub of Phase 27 Step 73 (unit = master + review B; no work A in this step — findings go to the master, who decides what goes back to Codex). Read only. You do not edit, create or commit any file in any repository. Your report is your return text; the master stores it as `Claude/results/handoffs/phase27/iter_5/audit_log-73.md`.

Boundaries: anything outside this brief (new documents, fixes, merges, new memory) is not yours — list it under "Decision Queue" in the report. Do not attribute your own judgements to the user or to Codex; mark them as yours. Do not delete anything while working (no `rm`, not even for cleanup); scratch output goes to a new folder under your scratchpad (`mktemp -d`). Do not run any downloaded executable. You may run the Codex Python tools and the composition test suite read-only with output to your scratch folder; never let them write inside either repository (`paint.py` regenerates TGA into `Collection/` even with `--output` — do not run `paint.py`; `preview.py`/`final_runtime.py` only with `--output` to scratch, and only if you have checked in their source that nothing else is written).

## Target (read only)

Repository `D:/Projects/Project_WF/_local_only/codex-hud-redraw-20261126`, branch `codex/hud-redraw-20261126`, HEAD `9313a13a`. Base = `ff6d38d5` (Claude commit the branch started from). `git diff ff6d38d5..9313a13a` = 949 files (mostly PNG/TGA).

Target files (full read, ~500-line windows, one after another; record ranges per window):
- `Collection/AddOns/DevilForever_Appearance/Composition.lua` (whole file; the diff guides where the change is)
- `Collection/tests/composition/parts.py`, `Collection/tests/composition/run.py`
- `References/codex-appearance/28-devil-structure/index.md`, `final-runtime/index.md`, `artwork/index.md`
- `References/codex-appearance/28-devil-structure/tools/{paint.py,preview.py,final_runtime.py}`
- Art: `Collection/AddOns/DevilForever_Appearance/Themes/<13 themes>/Parts/{fhd,qhd,uhd}/*.tga` — inspect with Python (header, size, bpp, alpha extents, tiling edges), not by eye only. Previews (look at them): `final-runtime/themes_13.png`, each `final-runtime/<theme>_fhd_light.png`, horde qhd/uhd light/dark, `final-runtime/horde_uhd_contact_4x.png`, `final-runtime/horde_chat3_before_after.png`, `artwork/<theme>_<res>_light_bottom.png` as needed.
- JSON (data — read only the values you need with Python): `final-runtime/report.json`, `artwork/*_report.json`, `geometry.json`.

Linked files (full read):
- Codex briefs `Collection/codex-briefs/appearance-28-devil-structure.md` and `appearance-27-hud-parts.md` (in the Codex repo).
- Codex plan `Codex/plans/2026-11-26-devil-forever-hud-redraw-plan.md`, `Codex/results/PHASE_32.3_hud-runtime_RESULT.md` and `..._RESULT_ADDENDUM_1.md` (what Codex says it did and what it left for its "Step 85").
- Callers of Composition: grep `Composition` / `GetPlan` / `GetSurroundPlan` under `Collection/AddOns/` in the Codex repo; read the calling files in full.
- Core presets geometry the art must match: `Collection/AddOns/!DevilForever_Core/Presets/{fhd,qhd,uhd}.lua` (whole files in windows; index cites 305–332 and 742–748).
- Chat placement code the panel insides must fit: `Collection/AddOns/DevilForever_ChatSetup/` geometry files (find them by grep for panel/inner rect; read the relevant files in full).

Do not read other records (Codex work logs, ledgers, Claude records) beyond the paths above.

## User requests the themes must meet (quoted from Claude's request ledger)

- R158: "테마가 좁은 화면에서 작성한것을 가로로 늘려놨더니 이미지가 깨져서 나사를 표현하려고 했던 것들이 타원이 되고, 스킬단축바1~3번을 둘러싼애들의 이미지가 도미노스 테두리에 가려 제대로 깔끔하게 보이지 않는다."
- R160: "스킬바 1~3 을 둘러싼 곳에 문제가 있는거 같은데? 특히 좌측 변 테두리와 스킬바 간의 간극 이질감 같은게 발생하는데? 여전히 도미노스가 테두리 위에 올라가서 굉장히 못생기게 가려져 버리는것도 여전하고."
- R216–R218: chat windows overlap the theme borders; every theme puts panels, minimap and border thickness differently — sections must be the same across themes.
- R219: Devil theme = layout baseline; other themes redrawn to the Devil structure; no stretched/squashed rivets — per-resolution art or centre-only stretch.
- R220: the three chat windows same width, equal spacing.
- R221: the Devil theme image is redrawn too.
- R234: chat message area height must fit the theme panel inner height.
- Codex-recorded later goals (its index.md): crest at chat 3 bottom-right, about 70% visible, translucent; chat panel insides a translucent filter; Devil = no crest; Onyx 0-px contact around bars 1–3 (Codex says not done yet).

## Already decided (do not argue against without file:line or run evidence)

- Claude does code/position; Codex draws (R162). This review judges the art against the requests and the code against correctness; it does not redesign the art.
- One layout only (New/V2, R226). Devil target structure from Claude Step 66.
- Nothing from this branch is merged. Claude's Step 72 (aura order) is a separate change not in this branch.

## Review type and rounds

P4 visual, structural change ③ = 10 rounds, one perspective per round, no early stop, one round adversarial. Fixed ③ = 연계 (existing themes and Composition.lua were changed).

Fixed 5 (P4):
1. Render — art and previews generate/render as claimed: TGA headers, sizes, alpha; previews correspond to the shipped TGA; report numbers match the files; if `_local_only/hud-pitbull4-crest70/DevilForever-0.1.5.zip` (relative to `D:/Projects/Project_WF`) exists, its hash vs the index claim, else say it is missing.
2. Tokens/gates — border 6/8/12 px, shared divider 14/18/26 px, rivets round 8/10/16, chat fill alpha 92/255, crest alpha ≤ 55 — measured on the actual TGA of all 13 themes × 3 resolutions, not taken from the report.
3. 연계 — Composition.lua changes against its callers, the Core preset geometry and the tests; old behaviour kept (fallback to old art when parts are missing); the registration table "filled only in the test runtime" — what would the user see in game if this branch were installed as is?
4. Completeness — every theme × resolution has every required part; no missing or orphan files; source of the crest art.
5. Meaning/intent — does each theme, at its real resolution and aspect, look as the user asked (round rivets, same sections, Devil structure, chat 3 crest)? Judge from the previews and the real TGA.

Variable 5 (master's defaults for this review):
6. Stretch/tiling — any non-uniform scaling anywhere on the code path; visible seams at repeat ends.
7. Section sameness — 13 themes give identical section rects per resolution (chat 1–3, action, minimap, strip), measured from the art alpha, not the report.
8. Chat fit — inner panel rects vs the chat message area the chat setup code uses; overlap with borders.
9. Action bar 1–3 surround vs Dominos/Onyx — current gap, draw order, what is left undone.
10. Adversarial — try to prove the three index.md claims wrong ("39 combinations", "byte for byte", "no stretching", the numbers); also any report wording that presents a test-only runtime as the product.

## Report format

First line = counts "중대 n · 중간 m · 경미 k". Grades: 중대 = does not work / meaning reversed / breaks the main flow; 중간 = works but someone will misuse it or need a workaround (say who, when, what — if you cannot, it is 경미); 경미 = wording/polish (max 5 listed, the rest as a count). Grades are proposals. For each 중대·중간: file:line or image path + pixel coordinates · what breaks · evidence (quoted original text or command output — not a summary) · connected places · whether it existed before this branch (at ff6d38d5). No fix proposals. Per round: perspective, windows read (file:line ranges), findings; if a round has no 중대·중간, what you read and what you tried to refute. Commands: command + the deciding output line only.

Memory norms to apply (read them in full first): `C:/Users/lksz1/.claude/BADA_HUB/feedback_chunked_review.md`, `C:/Users/lksz1/.claude/BADA_HUB/feedback_full_file_read_required.md`.
