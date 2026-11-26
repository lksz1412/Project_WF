# Brief — Step 76 review B (one review, code ② + docs)

Work tree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557`, uncommitted on top of 893b1999 (merge of Codex branch 9313a13a; Codex base ff6d38d5).

## Target (full read)
1. Codex's code change now owned by Claude: `Collection/AddOns/DevilForever_Appearance/Composition.lua` (whole file; changed units = `git diff ff6d38d5..893b1999 -- Collection/AddOns/DevilForever_Appearance/Composition.lua`: `queueSurround` C_Timer path, Masque Normal `hooksecurefunc` hooks, `onyxNormal`, `rootRect` signature, margin, `PARTS_SHIPPED`, crest placement), and its tests `Collection/tests/composition/parts.py`, `run.py` (diff from ff6d38d5).
2. New `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` — every line/number it cites must match the files it cites.
3. `Collection/codex-briefs/phase27-game-check.md` §19 (lines 174–182) — items match R252 and the brief; pixel rectangles match the code.

## Linked (full read)
- Callers: `Collection/AddOns/DevilForever_Appearance/Appearance.lua`, `Crests.lua`; `Collection/AddOns/DevilForever_ChatSetup/Chattynator.lua` lines that read Composition; `Collection/AddOns/!DevilForever_Core/Presets/fhd.lua` 290–340 and 735–748.
- Masque region code the hooks rely on: find `Masque/Core/Regions/Normal.lua` (under `Collection/upstream` of the main checkout `D:/Projects/Project_WF/_local_only/claude-phase27` or `References/forever-addons` ZIP — read only).
- Work A log `Claude/results/handoffs/phase27/iter_5/work_log-76.md` — execution output section only (do not rerun passing gates; rerun only where the log is missing or disagrees).
- Codex docs cited by CLAUDE_REVIEW.md (the cited lines).

## Impact map (master)
| Place | Impact |
|---|---|
| Composition.lua changed functions | fix if defect (owned code) |
| Callers listed above | check only |
| CLAUDE_REVIEW.md, game-check §19 | fix if wrong |
| Codex index.md ×3, reports, tools | no change (Codex records, kept) |

## Already decided
- R252: thick chat top band kept; see-through kept; Codex docs not overwritten (note beside them); decoration re-commission = Step 77; 0-px contact and status strip over rivets = game check.
- Step 73 triage: M1–M4 confirmed (see `TRIAGE_phase27.md` 「Step 73」).

## Review type
P1 code ② (local change, now treated as owned code): changed lines + map lines once, one adversarial item, link check. Adversarial item: find a path where the new hooks or the timer do work every frame, re-enter `PaintSurround` recursively (a hook firing from inside PaintSurround's own SetPoint/SetSize on Normal regions?), touch protected frames in combat, or leave the surround wrong after a skin/scale change. Also "지도 밖 연결" as one item.

## Report
First line "중대 n · 중간 m · 경미 k". 중대·중간: file:line + quoted original + what breaks + evidence (command output) + connected places + existed before (ff6d38d5)? No fix proposals. Minor ≤ 5. Ranges read per window. If 0 중대·중간: what you read and what you tried to refute.

## Boundaries
You are review B (bada-a3-reviewer) of Phase 27 Step 76. Read only; no file edits, no commits (master). Out-of-brief items → Decision Queue. No false attribution. No deletes; scratch in a new folder under your scratchpad. Memory norm: `C:/Users/lksz1/.claude/BADA_HUB/feedback_chunked_review.md` (read first).
