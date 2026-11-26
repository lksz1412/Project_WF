# Brief — Step 77 review B (P5 ② one review)

Work tree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557` (uncommitted on 467031d2).

## Target (full read)
`Collection/codex-briefs/appearance-29-theme-decoration.md` (new Codex brief).

## Linked (full read)
- Master brief to work A: `Claude/results/handoffs/phase27/brief-77.md` (what the brief must contain).
- `Collection/codex-briefs/appearance-28-devil-structure.md`, `appearance-27-hud-parts.md` (style and rules it follows).
- Every file:line it cites in `Collection/AddOns/DevilForever_Appearance/Composition.lua`, `Collection/tools/hud_parts.py`, `References/codex-appearance/28-devil-structure/tools/{paint.py,final_runtime.py}` — open and check the cited lines.
- Images it describes in §4: `References/codex-appearance/28-devil-structure/final-runtime/themes_13.png`, `comparison_fhd.png`; old theme TGA as converted PNG in `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s77.NYDT/` (look at them; check §4 says only what is visible).
- Work A log `Claude/results/handoffs/phase27/iter_5/work_log-77.md` (measurements section only).

## User intent (quoted)
R252 ③ "이건 문제가 있다 장식을 다시 의뢰하자." (13 themes differ only by colour and small end caps; the old decoration is gone) · R252 ② "비치는게 더 좋다." · thick chat top band kept for chat titles · R162 Codex draws, Claude does code/position.

## Already decided
Structure numbers fixed (border, divider, rivets, chat alpha 92, crest rules); Codex edits no `.lua`; own branch; forbidden words list.

## Review type
P5 general document ② — one review of the whole brief + one adversarial item + link check.
Adversarial item (main one): work A chose "only `band_cap_*` may change alpha; every other part RGB only, alpha byte-identical". Test whether this leaves Codex enough room to bring back theme decoration the user asked for (look at the old art: how big were the ornaments, where; could they fit inside 6/8/12 px strips and the 48–96 px caps?). If the brief, followed exactly, cannot produce visible per-theme decoration, that is a meaning/intent defect (the brief would defeat its own goal). Also check whether any other allowed place is missing (e.g. ornaments over the see-through band body that keep most of it see-through) — report as finding with evidence, no fix text.
Also: can Codex run every step without asking back (paths, commands, branch base), and are measured vs model values separated as asked.

## Report
First line "중대 n · 중간 m · 경미 k". 중대·중간: file:line + quoted text + what breaks + evidence + connected places. No fix proposals. Minor ≤ 5. Ranges read. If 0: what you read and tried to refute.

## Boundaries
You are review B (bada-a3-reviewer) of Phase 27 Step 77. Read only, no edits, no commits. Out-of-brief → Decision Queue. No false attribution. No deletes; scratch in a new folder. Memory norm: `C:/Users/lksz1/.claude/BADA_HUB/feedback_chunked_review.md` (read first).
