# Phase 38.1 — New threat meter addon (Steps 112-117)

Master plan: `2026-12-22-threat-meter-plan.md`. Internal tier language: English.

| Step | Work | Estimate | Gate | State |
|---|---|---|---|---|
| 112 | Input contract (readable / secret / absent for every value) and impact map | 5-10 min | no empty cell in the contract | done |
| 113 | `Reader.lua`, `Judge.lua`, first half of `tests/threatmeter/run.py` | 8-12 min | threshold, mixed-value and role tests pass | done |
| 114 | `Alert.lua`, test mode | 8-12 min | secret-value tests pass, no leftover warning | in progress |
| 115 | `Meter.lua` (Details RAID plugin) | 10-15 min | 1/5/40 members and pets, row counts, own row pinned | planned |
| 116 | `Options.lua`, `Diag.lua`, locales | 5-10 min | settings survive reload; no name or threat number saved | planned |
| 117 | Review by an independent reviewer, fixes, re-check | 10-20 min | critical 0, medium 0 | planned |

One implementation subagent does 113-116 and the fixes; one reviewer does 117. Serial. Master commits after each step.
The contract is in `Claude/results/handoffs/phase38/brief.md`.
