# Brief — Step 72 review B (P1 code ②)

Work tree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557` (HEAD 7d1d15fd). Step 72 code = commit 9769efeb (diff `cfb5d3ef..9769efeb`, code part only — ignore Claude/ docs files in that diff). Later commits (Codex HUD merge, Step 76/77 docs) do not touch these files — confirm with `git diff 9769efeb..HEAD --stat -- <files>`.

## Target (full read of changed units)
- `Collection/AddOns/!DevilForever_Core/Presets/{fhd,qhd,uhd}.lua` — Aura loop ("보통", "대상"), "데빌 파티", copies "소환수와 주시"/"주시", HideBlizzard fragment + namespace fragment list.
- `Collection/AddOns/!DevilForever_Core/Presets/V2.lua` — `dfAuraGeometry` order rule, party dispel-key copy, `layoutV2Revision` 9.
- `Collection/AddOns/PitBull4/Modules/Aura/Layout.lua` — `GetManagedLayoutDB` `order == "debuffs_first"` (diff vs the upstream original via `Collection/patches/PitBull4.patch`).
- `Collection/tests/layoutv2/run.py` changed tests.
- Docs: `Collection/codex-briefs/phase27-game-check.md` §18, install guide line, `Collection/data/feature-map.md:47`.

## Linked (read)
- Callers/readers: `PitBull4/Modules/Aura/Layout.lua:489` and `Modules/Aura/Forever.lua:263`; `Highlight.lua` 100–210; `Options.lua` 20–35, 105–130, 1680–1686; `HideBlizzard/HideBlizzard.lua` 280–310; `!DevilForever_Core/Presets.lua` catch-up (revision-driven); `Defaults/PitBull4.lua` 240–262.
- Work A log: `Claude/results/handoffs/phase27/iter_4/work_log-60.md` section 「Step 72」 lines 1356–1453 (execution verdicts — do not rerun passing gates; rerun only if missing/disagreeing).
- Request originals R245–R247 quoted in `Claude/results/handoffs/phase27/brief-72.md` (read it whole, 36 lines).

## Impact map (work A's, in the log 1417–1433) — check it; find one "지도 밖 연결".

## Already decided
- Target: debuffs directly above the frame, buffs above them; player: buffs directly above, debuffs above (R246). Nothing at the top-right (R245). Dispel border only for debuffs I can dispel, colour by type (R247).
- Work A choices to test, not to re-litigate without evidence: `border` style; four-entry filter list to block AceDB default fill; focus/pet highlight off.

## Review type
P1 code ② — changed lines + map lines once, one adversarial item, link check. Adversarial: find a profile/state where the order rule or catch-up does the wrong thing — e.g. an existing user-made target layout rewritten, `order` read where the rule table is nil, own-debuff rows when `new_row_size` is false or `my_size == size`, the shared-flow branch placing buffs inside the debuff block, the highlight filter list still running `!L/!I/!J` through AceDB defaults, HideBlizzard `aura` hiding something the user still needs (the weapon enchant item is known — decision queue 1).

## Report
First line "중대 n · 중간 m · 경미 k". 중대·중간: file:line + quoted original + what breaks + evidence + connected places + existed before cfb5d3ef? No fix proposals. Minor ≤ 5. Ranges read. If 0: what you read and tried to refute.

## Boundaries
Same review B role; read only, no edits/commits, no deletes, scratch in a new folder. Memory norm `C:/Users/lksz1/.claude/BADA_HUB/feedback_chunked_review.md`.
