# Step 114 — Full-screen warning and test mode

## Done
Alert.lua draws the orange and red layers; test mode cycles safe, danger, red and ends at combat start.

## Basis
Master read Alert.lua whole and the Main.lua diff. Implementation ranges and decisions: `handoffs/phase38/iter_1/work_log.md`, Step 114.
Accepted choices: band alphas .45 and .6, strong pulse .25 s per half cycle (2 cycles per second for 2 s), faint 1.2 s, slight overlap at the corners, sound kits 8959 and 12889 with sound off by default.
Impact: Main.lua got the test branch and the reset reason "test"; Reader, Judge, Settings are unchanged. No place outside the new addon is affected.

## Files
Alert.lua (new), Main.lua, Locale.lua, .toc, tests/threatmeter/run.py.

## Gate
threatmeter run: 21 PASS, rerun by master. The look on a real screen and the client's drawing of secret values are not verified; Steps 119 and 120.

## Next
Step 115. 2026-12-22T09:35:27+09:00
