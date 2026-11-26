# Brief — Step 79 review B (P1 code ③ — layout rule became reaction-driven and two containers chain; 3 rounds: 연계 · 뜻 · 적대)

Work tree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557`, uncommitted on a9883359 (Step 79 + addenda R259/R260 by work A a43427c3c098f28e3).

## Target (full read of changed units; `git diff a9883359 -- <file>` as guide)
- `Collection/AddOns/PitBull4/Modules/Aura/Layout.lua`, `Update.lua`, `Forever.lua` (whole files for the last two — they changed most)
- `Collection/AddOns/!DevilForever_Core/Presets/{fhd,qhd,uhd,V2}.lua` Aura sections and catch-up fragments
- `Collection/AddOns/!DevilForever_Core/Registry.lua` and the WeakAuras 1.22.0 switch (manifest diff, extract config) — check only that version/ZIP names are consistent and sounds-off still applies
- `Collection/AddOns/DevilForever_Appearance/Composition.lua` (fileID fallback hunk)
- Tests: `Collection/tests/layoutv2/run.py`, `Collection/tests/pitbull4runtime/run.py`, `Collection/tests/composition/*` (changed parts)
- Docs: `phase27-game-check.md` §12 line, §20; `설치안내.md:66`; `feature-map.md:47`; `CLAUDE_REVIEW.md` changes; `survey-78-auras.md` two rows

## Linked (read)
- Work log `Claude/results/handoffs/phase27/iter_5/work_log-79.md` (whole — execution verdicts; do not rerun passing gates unless missing/disagreeing)
- Evidence files work A cites (read only): ForeverUnitFrames `Elements/Auras.lua` (112-117 and around), `AuraContainers.lua` (403-412 and around), `WeaponEnchants.lua` (1-40) — in `D:/Projects/Project_WF/_local_only/claude-phase27/Collection/upstream/Forever_Unit_Frames-0.65.2/` or this tree's `Collection/upstream`
- Requests (quoted, the target): R258 "3.내가건 버프도 크게" · weapon buff should show as in vanilla · "신버전 따라가" · "경미 해결" · R259 "아군, 적군으로 구분하는것 찬성. 나 포함 아군은 버프가 바로위 붙어서. 적군은 디버프가 바로 위 붙어서. 아군은 내가건 버프가 크게 적군은 내가건 디버프가 크게." · R260 "아군 디버프는 크게 적군 버프는 크게 쓴 사람 상관없이. 보여주는건 실제 개수만큼 잡아."

## Already decided
TRIAGE_phase27.md head and sections 「Step 72」「Step 76」 (dispel ring set up out of combat; in combat only SetUnit/UpdateAllAuras for the ring; Codex files not edited; R245 nothing at top-right). Party frames unchanged (work A decision 3 — master accepts as default; user may change).

## Rounds (code ③ = 3 rounds)
1. 연계 — callers/readers of changed functions (GetManagedLayoutDB callers, UpdateAuras, native container paths, catch-up revision 11, V2 intoExisting fragment), tests really exercise the paths.
2. 뜻 — does the result match R258–R260 exactly per unit (player, friendly/hostile target, focus; own vs all-large; actual-count height out of combat; weapon icons as buffs).
3. 적대 — find a state where it breaks: reaction flips in combat (anchor chain loop, both containers anchored to each other, refused calls left half-applied), secret entries in the count path, weapon enchant ending/starting in combat, target lost/changed, frame without aura layout, Musca saved-variable or registry mismatch, any per-frame work added.

## Report
First line counts; 중대·중간 with file:line + quoted original + what breaks + evidence + connected places + existed before a9883359?; no fix proposals; minor ≤5; ranges read per window; per round what you tried if nothing found.

## Boundaries
Same review B; read only; no edits/commits/deletes; scratch in a new folder. Norm `C:/Users/lksz1/.claude/BADA_HUB/feedback_chunked_review.md`.
