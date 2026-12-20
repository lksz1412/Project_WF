# Step 88 — work log (A2 writer)

Task: write `Claude/docs/HANDOVER_v0.1.5.md` (R403/R404; R405 added mid-task by master). No other repo file written. No commit, no game folder write, no delete.

## Files read (judgement basis)

| File | Range |
|---|---|
| `Claude/results/REQUEST_LEDGER_phase27.md` | 1–281 (Read 1–178, 179–281; tails of 200–206 via sed — those rows end in "S" in the file itself) |
| `Claude/plans/2026-11-18-devil-forever-addon-collection-plan.md` | 1–628 (Read 1–471, 472–628) |
| `Claude/plans/2026-11-18-devil-forever-addon-collection-phase27-세부계획.md` | 1–56 |
| `Claude/docs/HANDOVER_v0.1.0.md` | 1–95 |
| `Claude/results/Step 51 … Step 79` (all files for N ≥ 51: 51, 52, 53×2, 56, 58–76, 79) | each whole (21–40 lines each) |
| `Claude/results/Step 85 …`, `Step 86 …` | 1–8 each |
| `Claude/results/handoffs/step85/work_log.md` | 1–70 |
| `Claude/results/handoffs/step86/work_log.md` | 1–114 |
| `Claude/results/handoffs/step87/brief.md` | 1–29 |
| `Claude/results/handoffs/step87/alliance-output/NOTES.md` | 1–19 |
| `Claude/results/handoffs/step87/alliance-output/verification.txt` | 1–7 |
| `Claude/results/handoffs/step87/sword-refs/SOURCE.md` | 1–26 (same text as `References/claude-appearance/81-weapon-refs/SOURCE.md`, same size) |
| `Claude/results/handoffs/phase27/step82/work_log.md` | 1–226 |
| `Claude/results/handoffs/phase27/iter_1/work_log-52.md` | 35–70 (stage chain only) |
| master scratch `…\scratchpad\stage_build.py` | 1–92 |
| `Collection/tools/hud_whole_art.py` | 1–40 + grep of main() 730–760 |
| `Collection/tools/install_local.ps1` | grep of param/checks lines 2–132 |
| `_local_only/claude-p27-backup-16d4c177/installation.json`, `claude-p27-stage-4633c2a0/receipt.json` | top-level keys via python |
| `~/.claude/tools/banned_lexicon.json` | head (lexicon check) |

Mechanical checks: `git log --oneline --first-parent c64dcd7c..HEAD` (all), `git branch -a`, `git tag`, `git status` (worktree + rf27), `git show --stat d4f0219d / 9e0859a0 / 7f250fbe`, `merge-base --is-ancestor d5c685cb HEAD`, `file` on `81-weapon-refs/*-1.jpg` (HTML), `ls` of `_local_only` stage/backup counts, `rf27/work/gamecheck-r388`, `rf27/work/step87`.

## Findings surfaced in the handover (Step 88)
- `81-weapon-refs/shalamayne-1..4` named in ledger R399 are HTML block pages, not images.
- `d4f0219d` message "installed fix2 state" has no basis (R372 not installed, R373 rejected).
- R390 "qhd" vs Step 84 diagnosis "uhd".
- Plan Step 86 "Dominos pinned" vs step86 work_log :73 "not moved".
- `stage_build.py` exists only in master's volatile scratchpad.
- Steps 77/78/80–84/87 have no step history file.

## Not sourced (written as 근거 미발견)
Stage folder of Step 72 and Step 79 installs; Step 81 step file; how DevilUI 6.1 looked in game; user's Step 86 in-game check result beyond R398/R405; R366 pinning completion; v1 PNG location after v4 overwrote `alliance-output/`.

## R405
Received from master mid-task; not yet a ledger row (master records it). Reflected as first open task ③-1, Step 87 v1–v4 rejection, decision list update.

## Fix round (master message: R405 ledger row, stage_build.py in repo)

Read: ledger 254–282 (R386–R405 line rows, R405 at :282); `Claude/results/handoffs/step88/stage_build.py` (diff vs scratch copy = docstring + 2 comment lines only; uncommitted-check now :43–45).

Impact map (handover only):

| Place | Verdict | Reason |
|---|---|---|
| :9 R405 source, :19 ledger notation, :40 reading order | change | R405 is ledger :282; R380–R405 are line rows |
| 3.2 :147 method, :150 risk | change | stage_build.py now in repo; build_wrap.py stays outside |
| ③-2 item 7 (:404) | change | same |
| 4.1 items 1–3 (:414–416) | change | repo path, line numbers :43–45, run command from docstring, build_wrap outside repo |
| 3.2 "Codex 가 검사할 곳", checklist #10 | check only | wording still true (move to Collection/tools is a decision) |
| this work log earlier sections | none (record) | |

Check: grep for `scratchpad` / "대장 줄은" in the handover = 0 after edit.

## Fix round 2 (review M1 M2 m1–m5, master-verified)

Read: `Collection/tools/hud_whole_art.py` 420–480 (build :427–439, check :450–473, `peak <= ROUNDING and jcount == 0` :472), 302–314 (spec_gate uses design dict); `OrnamentsData.lua` 25–40 (alliance uhd end_left/right :29–30, join_left/right :35–36); `install_local.ps1` 20–40 (-DryRun :36, usage :26); ledger R351 row (:208 — no user original, Korean not present) and R364 row (:221 — Korean original present); `git log -1` = f7ff77e1.

Impact map:

| Place | Verdict | Reason |
|---|---|---|
| :3, 1-table 작업 가지 row | change | fixed HEAD hash goes stale → `git log -1`, last known f7ff77e1 |
| 1-table 설치본 row | change | allowRunningGame = install-time refusal, not current state |
| 1-table main 병합 row (R351) | change | English quote marked 대장 요약 (no user original in ledger) |
| 1-table Step 87 row | change | cite R405 (:282) |
| ① header, unit 프레임 row (R364) | change | Korean user original from ledger |
| 3.4 FUF quote (R364) | change | marked 대장 처리 칸 요약 |
| 3.14 stale-art bullet, ④ last bullet | change | --build conflicts with ingested theme |
| ③-1 입력·칼 마스크·완료 판정·도구 과제 | change | M2 mask method + M1 no --build / check expectation / tool task |
| 4.2 -DryRun cite | change | :36 (usage :26) |
| 4.4 gate table --check row + new 주의 paragraph | change | M1 |
| 8 checklist #2, #7 | change | M1, M2 |
| 4.3 ingest section | check only | already says --root before user acceptance |
| R351 rows in 5 and 6 (no quote) | check only | cite only, no quote |

Recheck: each changed place compared again with the source lines above; replace script asserted each old string occurred once (17 + 1 + 1 replacements).
