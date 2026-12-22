# Step 116 — Options and diagnostics

## Done
Korean and English options panel (/dfthreat and the Details gear), count-only diagnostics, and the three meter defects found in Step 115.

## Basis
Master read Diag.lua whole, the Main.lua and Reader.lua diffs, and Options.lua 1-60. Implementation ranges, decisions and the impact map: `handoffs/phase38/iter_1/work_log.md`, Step 116.
Accepted: the panel's global name (needed by UISpecialFrames for Escape) and the slash command globals. The implementation also removed EnableKeyboard from Alert.lua, which the client documents as protected and which would have run in combat.

## Files
Options.lua, Diag.lua (new); Meter, Alert, Locale, Reader, Main, .toc, tests/threatmeter/run.py.

## Gate
threatmeter run: 38 PASS, rerun by master; detailslayout exit 0; no shared run of 6 lines with the four sources. Panel look and Escape on the real client: Step 119.

## Next
Step 117, independent review. 2026-12-22T09:59:41+09:00
