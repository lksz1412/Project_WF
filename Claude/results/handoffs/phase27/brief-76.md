# Brief — Step 76 work A: take over Codex's HUD branch (R252)

Repository / work tree: `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557` (branch `claude/adoring-hypatia-000557`). The master has already merged Codex's branch `codex/hud-redraw-20261126` 9313a13a into it (merge commit 893b1999). Base of Codex's work = ff6d38d5.

## Input (read in full before you write)
- Step 73 review report `Claude/results/handoffs/phase27/iter_5/audit_log-73.md` (M1–M4, minor 1–6, out-of-map links, decision queue).
- Master triage `Claude/results/handoffs/phase27/TRIAGE_phase27.md` section 「Step 73」.
- Codex docs `References/codex-appearance/28-devil-structure/index.md`, `artwork/index.md`, `final-runtime/index.md`.
- `Collection/AddOns/DevilForever_Appearance/Composition.lua` (whole) and `git diff ff6d38d5..893b1999 -- Collection/AddOns/DevilForever_Appearance/Composition.lua Collection/tests/composition`.
- `Collection/codex-briefs/phase27-game-check.md` (whole — format of the sections).
- `Collection/AddOns/DevilForever_StatusStrip/StatusStrip.lua` around line 297 and `Collection/AddOns/DevilForever_Skin_StatusStrip/Skin.lua` (strata/background of the status strip).

## User decisions (R252, quoted)
"테두리가 가운데가 두꺼운건 하단과 상단을 따로 작업하고 붙여서 두배가된거 아니냐? 그리고 채팅창 제목을 두려면 그 두꺼운게 나을것같은데?" · "고칠것 4종은 고쳐" · "1.이미지는 완성했으니 이젠 남은건 니일이다." · "2.비치는게 더 좋다." · "4.상태띠가 최상위로 배치되면 문제없는거 아니냐?"

## Work
1. New file `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` (Korean, plain): Claude's review note next to Codex's docs. Do not edit Codex's files (index.md ×3, reports, tools). Content:
   - (M1) actual product state at 893b1999: `Composition.lua` registers all parts for 13 themes × 3 presets (`PARTS_SHIPPED`, cite lines), crest in chat 3 bottom-right, surround to the Onyx outline — installing changes the screen; list the sentences in Codex docs that are now out of date (file:line) and what is true instead.
   - (M2) chat panel top border is 12/16/24 px opaque (two 6/8/12 metal strips: band bottom `paint.py:303` + deck top `paint.py:281`), sides and bottom 6/8/12; the user keeps it (title row on the thick band) — the docs' "모든 가로 테두리 6·8·12" reads as the single strip value.
   - (M4) the 0-px Onyx contact is a model result (`final_runtime.py:183` constants, model `parts.py:212` / `Composition.lua:350`), not a game measurement — open until the game check (item below).
   - (M3) pointer: Codex changed code outside `PARTS_SHIPPED` (list); reviewed by Claude in Step 76 — result recorded in the review report, not in this note.
   - see-through upper band and action-bar floor kept by the user's choice (R252 ②); decoration re-commission = Step 77.
   - Minor 1–6 as a short list "알려진 경미 사항".
2. `Collection/codex-briefs/phase27-game-check.md`: new section `## 19. 새 테마 부품 그림 (Step 76)` in the same format as the others: (a) 13 themes switch with the theme arrows, rivets round, same sections; (b) chat 3 crest bottom-right, no crest on Devil; (c) action bars 1–3 surround touches the Onyx button border with no gap and no overlap on all four sides (zoom screenshot), Dominos not drawn over the surround; (d) status strip text over the bottom rivets/dividers — readable? (strip is drawn above the theme, LOW vs BACKGROUND, without a background — R252 ④); (e) chat tab titles on the thick top band; (f) see-through behind the action bars.
3. Read Codex's code changes in `Composition.lua` (timer `queueSurround`, `hooksecurefunc` on Masque Normal regions, `onyxNormal`, `rootRect` signature, margin) as their maintainer now: confirm with file:line that callers of changed functions still match (`rootRect`, `GetSurroundPlan`, `PaintSurround`), hooks are installed once per region (no duplicate hooks on re-paint), nothing runs in combat that touches protected frames, fallback when Masque or Onyx is absent. Fix only real defects you can show with file:line and a test; if none, change no code. Record your reading in the work log.
4. Gates (run all, record command + deciding line): `python -X utf8 Collection/tests/composition/parts.py` · `python -X utf8 Collection/tests/composition/run.py` · `python -X utf8 Collection/tools/hud_parts.py --check` (check its usage first) · `python -X utf8 Collection/tools/luacheck.py` (usage first) · build dry-run (`Collection/tools/build.py` — use its dry-run/plan mode only, find the flag in its source; no ZIP written to the repo) · `git status --short` at the end lists only your files.

## Boundaries
You are work A (bada-a2-coder) of Phase 27 Step 76. Commit = master only; you change files and write the work log `Claude/results/handoffs/phase27/iter_5/work_log-76.md` (commands as run, output = deciding lines only, raw output paths in your scratch, files/line ranges you read, impact map table for any code change: place · type · how found · impact · reason). No new documents beyond the two above and the work log; anything else → Decision Queue in the work log. No false attribution — your own choices are yours. Do not delete files while working (no `rm`); scratch = new folder under your scratchpad. Do not touch Hekili, the game folder, or other worktrees. After you return, the master may call you again with the review report — keep the state needed to continue in the work log.

Memory norms: before any code change make the impact map (`C:/Users/lksz1/.claude/BADA_HUB/feedback_change_impact_analysis.md`), run what you changed (`feedback_post_edit_runtime_verification.md`), full read with ranges recorded (`feedback_full_file_read_required.md`). Read those three files first.
