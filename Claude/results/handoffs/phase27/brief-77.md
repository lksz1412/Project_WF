# Brief — Step 77 work A: Codex brief for theme decoration (R252 ③)

Work tree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557` (HEAD 467031d2 — Codex HUD branch merged).

## Why
User R252 ③: "이건 문제가 있다 장식을 다시 의뢰하자." — after Codex's redraw the 13 themes differ only by colour and 48–96 px end caps; the decoration of the old theme art is gone (Step 73 review decision-queue item 2: `References/codex-appearance/28-devil-structure/final-runtime/themes_13.png`; old art: `References/codex-appearance/28-devil-structure/comparison_fhd.png` top half, and the old TGA under `Collection/AddOns/DevilForever_Appearance/Themes/<theme>/Composition/`).

## Output
One new file `Collection/codex-briefs/appearance-29-theme-decoration.md` (Korean, the same style and rules as `Collection/codex-briefs/appearance-28-devil-structure.md` — read that one and `appearance-27-hud-parts.md` in full first). It must let Codex work without asking back:
1. Goal: each theme gets its own decoration again (material, motifs, shapes that say "Horde", "Alliance", "Night Elf" …) on top of the fixed structure, at FHD/QHD/UHD, per-resolution art, never stretched.
2. Fixed (must not change): part names, canvas and draw sizes, section rects, border 6/8/12 (chat top band 12/16/24 stays — R252: kept for chat titles), divider 14/18/26, rivet 8/10/16 round, chat inside alpha 92 see-through (R252 ②: "비치는게 더 좋다" — upper band body and action floor stay see-through), crest rules (chat 3 bottom-right, ~70 %, alpha ≤ 55, Devil none), tiling rules. Take the exact numbers from `Collection/AddOns/DevilForever_Appearance/Composition.lua` (`PART_SIZES`, `REQUIRED_PARTS`) and `Collection/tools/hud_parts.py` gates — cite file:line.
3. Where decoration may go: inside the existing parts (end caps, joints, band fill, deck fill, surround pieces) within their alpha areas and sizes — the code needs no change. If Codex judges a theme needs a larger ornament than any part allows, it writes a proposal (size, anchor, which theme) into its result instead of changing `Composition.lua` — code and position are Claude's (R162). Codex does not edit any `.lua` file.
4. Reference per theme: one line each for the 13 themes — what the old art had (look at the old TGA / comparison image and describe what you see; do not invent), what to bring back.
5. Checks Codex must pass before handing back: `python -X utf8 Collection/tools/hud_parts.py --check` problems=0; `References/codex-appearance/28-devil-structure/tools/final_runtime.py` previews regenerated; new previews in `References/codex-appearance/29-theme-decoration/` with `index.md` (simulation, not a game screenshot — say so); report claims are measured values, not constants (Step 73 M2/M4 lesson: say which numbers are measured and which are model values).
6. Work on its own branch from the current work-branch commit (name it `codex/theme-decoration-<date>`), commit and push only there; Claude merges after review.
7. Rules from earlier Codex briefs: forbidden words (정본·거울·문면·문안·전량·발동·수권); no game-folder install; no deletes during work.

## Boundaries
You are work A (bada-a2-writer) of Phase 27 Step 77. Commit = master. Write only the brief file and your work log `Claude/results/handoffs/phase27/iter_5/work_log-77.md` (files and line ranges read, decisions you made). Other findings → Decision Queue in the work log. No false attribution. No deletes; scratch in a new folder under your scratchpad. Image viewing: look at the PNGs with Read; describe only what is visible. The master may call you again with a review report.
Memory norms (read first): `C:/Users/lksz1/.claude/BADA_HUB/feedback_full_file_read_required.md`, `feedback_communication_style.md` (plain Korean, banned words list `C:/Users/lksz1/.claude/tools/banned_lexicon.json` if present).
