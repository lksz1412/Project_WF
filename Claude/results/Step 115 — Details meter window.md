# Step 115 — Details meter window

## Done
Meter.lua registers DETAILS_PLUGIN_DEVIL_THREAT and draws the rows, the own-row pin and the "to aggro" line.

## Basis
Master read Meter.lua whole. Implementation ranges, decisions and the impact map (Reader.lua rosterVersion counter, Main.lua sample player): `handoffs/phase38/iter_1/work_log.md`, Step 115.
Accepted choices: spacing from the Details window, holder/tank/pet marks, slope from oldest to newest sample, difference hidden first when space is short, strata HIGH after a stretch.
Found by master, given back with Step 116:
1. `%.3g` prints 1e+03 for 999.5 to 999.99, also in the k range.
2. White text on the white priest bar has no shadow.
3. The "to aggro" line is limited to the name column although the number columns of that row are empty.

## Files
Meter.lua (new), Reader.lua, Main.lua, Locale.lua, .toc, tests/threatmeter/run.py.

## Gate
threatmeter run: 31 PASS, rerun by master; detailslayout exit 0. The three items above are open. Text widths and mark textures need the screen check in Step 119.

## Next
Step 116. 2026-12-22T09:50:22+09:00
