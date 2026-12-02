# Brief — Step 81 review B: per-theme review of Codex's redraw (R270)

User (R270, quoted): "와우의 각 종족별 특징이 잘 살았는지 확인하면서 구획을 제대로 잘 지켰는지 검수까지 하면서 작업물을 뽑아와야한다." Also R266/R268: structure = 9313a13a numbers; concept = our §3 concept (nightelf from its original); status strip opaque only.

Codex works in `D:/Projects/Project_WF/_local_only/rf27` (branch `codex/theme-redraw-20261127`, uncommitted — Codex cannot commit in its sandbox; Claude commits after this review). Codex is still running on later themes while you review — read only, never write in rf27.

## Spec (the yardstick)
`D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-30-theme-redraw-spec.md` (read whole): §3 concept row of the theme, §4 numbers, §5 status strip, §6/§7 checks and pass values.

## Per theme (the master names the theme each time)
1. Inputs: the theme's changed files (listed in `rf27/References/codex-appearance/29-theme-decoration/Codex/theme-done.txt`), its section in `29-theme-decoration/index.md`, its previews and `checks.json`.
2. Structure: rerun yourself (scratch copies of scripts, cwd rf27, read only) — `python -B -X utf8 Collection/tools/hud_parts.py --check`, `Collection/tests/composition/parts.py`, `run.py`, the spec's `status_strip_check.py` for this theme, the approved-theme diffs and ornaments check (§6), the protected-zone overlap and frozen-alpha measurement for this theme. Report each command + deciding line.
3. Race identity: look at the uhd gameplay preview and the 1:1 crops (Read the PNGs), and judge against the §3 concept row point by point (materials, signature motifs, palette, corner plate, dividers, end cap, status strip, chat colour). Say for each point: present / weak / missing, with what you see (image path + pixel area). Then one overall verdict: would a WoW player recognise the race at a glance (yes / borderline / no) and why. Be strict — the user rejected earlier art as "kindergarten Super Mario" and "does not evoke the race".
4. Art quality: crude shapes, flat fills, aliasing, seams at joins, stretched/squashed elements, mismatched shading — with locations.

## Report
First line: theme · structure PASS/FAIL · identity yes/borderline/no · counts 중대 n · 중간 m · 경미 k. 중대 = structure break, approved theme changed, translucent status strip, does not evoke the race; 중간 = identity point weak or quality defect a player would notice; 경미 = polish. Each with file/image + location + what you saw. No fix proposals. Ranges read / images viewed.

## Boundaries
Review B (bada-b-auditor), read only, no edits/commits/deletes anywhere; scratch in a new folder. Norm `C:/Users/lksz1/.claude/BADA_HUB/feedback_chunked_review.md`.

## Added after R303/R304 (user caught a border step the master missed)
5. Seams and row consistency — for every horizontal border run (chat top band: band_cap_left | band_fill | band_cap_right; deck; surround edges and corners) and every resolution: compare the row profile (luminance per row of the inner-edge column of each piece vs the first column of the next piece) and report any row offset or thickness difference ≥ 1 px with x position. Also scan the full width of each gameplay sample at 1:1 in windows (no gaps) and list every visible step, thickness change, missing line or mismatched pixel scale. A theme with any step or thickness mismatch is not shown to the user.
