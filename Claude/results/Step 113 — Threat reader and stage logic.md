# Step 113 — Threat reader and stage logic

## Done
New addon folder with the .toc, Locale, Settings, Reader, Judge, Main, and the first half of the test runner.

## Basis
Master read Reader.lua 1-402, Judge.lua 1-194, Main.lua 1-162 whole. Implementation ranges: `handoffs/phase38/iter_1/work_log.md`.
Decided on the open points:
- Aggro from any mob turns a damage dealer's warning red, even with an attackable target. This follows the master plan.
- `SetAlphaFromBoolean` takes the same type as `SetAlpha` (SingleColorValue), so the scale is 0 to 1.
- A pet taking the target from a tank counts as a loss. Members without an assigned role are not counted as possible tanks.
- Stance ids 5, 8, 18 stay, with the index fallback only when the function is missing. Real client check is in Step 119.
All files are new, so no existing place changes. tests/core `genregistry_output_matches_file` fails until the folder is registered in Step 118.

## Files
Collection/AddOns/DevilForever_ThreatMeter/ (6 files), Collection/tests/threatmeter/run.py.

## Gate
threatmeter run: 12 PASS, rerun by master. detailslayout exit 0. core 110 of 111, cause above.

## Next
Step 114. 2026-12-22T09:28:48+09:00
