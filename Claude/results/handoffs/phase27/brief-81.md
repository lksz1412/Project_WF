# Brief — Step 81 work A (writer): exact spec for Codex to finish the 13-theme redraw (R267)

User (R267, quoted): "그새끼가 매번 명확한 명세를 주지 않으면 지가 뭘해야하는지를 까먹고 자꾸 개소리를한다. … 코덱스에 이미지 명세 명확히 제공하여 작업해오라고해봐." Earlier: R266 「9313a13a 구획 규격 준수 우수 · 477eb062 컨셉 우수」.

## Facts (master checked 2026-12-02)
- Codex branch `codex/theme-redraw-20261127`, worktree `D:/Projects/Project_WF/_local_only/rf27`, base `feaf3e94`, HEAD `2ed5e5f5` (2026-11-30 13:30), 29 commits; uncommitted files exist there (Codex's in-progress work).
- Codex record: `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/index.md` (read whole — it states the user's approvals: devil `d4bcae92` (R41), orc `aca43980`, tauren `2c1e73df`; horde and alliance in progress; method: corner plates joined at right angles to the Dominos outer frame, opaque status strip in the theme material, chat fill one colour α92, crest 70 % α≤55 inside chat 3 bottom-right, rivets at the 8 intersections, per-resolution drawing, no stretching). Also `tauren.md`, `Codex/results/Step 94 — *.md` in rf27 (read the ones the index links).
- Themes changed on the branch so far: alliance, devil, horde, orc (54 files each), tauren (66). Not started: human, dwarf, gnome, nightelf, troll, undead, skyborne, skyborne-horde.
- Reference list: `Collection/codex-briefs/theme-redraw-reference-paths.md` (this work tree) — structure files of 9313a13a and concept images of 477eb062 with absolute paths.

## Output
New file `Collection/codex-briefs/appearance-30-theme-redraw-spec.md` (Korean, plain, imperative, numbered — written so Codex can execute without asking and without forgetting). It must contain:
1. 목적 한 줄 + 사용자 판정(R266) 원문.
2. 손대지 말 것: approved themes devil/orc/tauren at their approved commits (exact files: `Themes/<t>/Parts/*`, ornaments); `.lua`; geometry; alpha of frozen parts (state the rule from appearance-29 §3-1); game folder; merge.
3. 기준 이미지 표 — one row per theme (13): theme · status (승인/진행 중/새로) · concept image absolute path (`22/racial-masters/<t>-whole.png`) · mockup absolute paths (`24/racial-appearance/screens/{fhd,qhd,uhd}-<t>.png`) · motif words (from `24/racial-appearance/index.md` table — quote, do not invent) · approved exemplar to imitate for method (orc/tauren/devil preview absolute paths in rf27 `29-theme-decoration/…` that the index links).
4. 구조 규격 — numbers with sources (border 6/8/12, divider 14/18/26, rivet 8/10/16 round, chat α92, status strip opaque, crest rule, surround contact) and the files that define them (absolute paths, from the reference list).
5. 순서와 한 테마의 완료 조건: horde finish → alliance finish → human → dwarf → gnome → nightelf → troll → undead → skyborne → skyborne-horde. For each theme: Parts TGA for fhd/qhd/uhd drawn separately; ornaments + `ornaments.json` entries; previews (uhd gameplay sample, fhd/qhd bottom, 1:1 crops of corner and a divider); checks with exact commands (`python -B -X utf8 Collection/tools/hud_parts.py --check`, `Collection/tests/composition/parts.py`, `run.py`, the protected-zone overlap and frozen-alpha measurements as in `29-theme-decoration/tools/orc_pilot.py`); a section in the 29 index; one commit per theme on the branch (message names the theme), no push needed.
6. 멈추지 말 것 / 묻지 말 것: decide by the approved exemplars; record open questions in the theme section; continue to the next theme.
7. 끝 보고 꼴: per theme one line — commit, preview paths, check results.

## Boundaries
You are work A (bada-a2-writer) of Phase 27 Step 81. Write only that file and `Claude/results/handoffs/phase27/iter_5/work_log-81.md`. Read rf27 files read-only (do not edit anything in rf27). No commit, no deletes. Every path you write must exist — check with a script and record the result. Do not invent motifs: quote the sources.
