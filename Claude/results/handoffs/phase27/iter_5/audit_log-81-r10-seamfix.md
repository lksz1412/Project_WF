# Step 81 review B — horde 00:52 / alliance 00:54 seam fix re-check (a026e364deb2725e4, ~01:0x +0900), stored by master (condensed)

horde · structure PASS · seams PASS · 중대 0 · 중간 0 · 경미 1 (FHD hammer heads cut at the screen edges, R293)
alliance · structure PASS · seams PASS · 중대 0 · 중간 0 · 경미 4

Band top line one y across the full width: horde/alliance FHD 850, QHD 1174, UHD 1804 (exceptions only where other art covers or the intended rounded end). chat-top-full-width: FHD {856:1920}, QHD {1182:2560}, UHD {1816:3840}. hud_parts 660/0; parts.py 18/18; run.py 8/8; status strip PASS; approved diffs 0; horde_verify 746/746; alliance_verify 656/656. Horde: only Ornaments end_left/end_right changed vs c9d2e357, 0 changed pixels over the hammer/banner. Alliance: sword unchanged; r301 cut-outs registered (−0.8016°, cut 80, hashes match).

## alliance minors — master saw both crops; treated as must-fix before showing (R304 rule: no visible step/mismatch)
1. New line has square ends at the screen edges over the band cap's rounded corner → ~6 px dark wedge (UHD x 0–6 / 3834–3840, y ~1815–1820).
2. surround_corner_bl/br grey mitre now sits in the middle of the continuous line → small grey wedge (UHD x 433–445 / 3395–3407, y 1804–1816; QHD/FHD same place).
3. hilt–frame 1–2 px translucent gap (unchanged).
4. FHD divider tops dark trapezoid (unchanged).

## Decision queue
- QHD x 214–229 / UHD x 320–433 of the new line lie in the proposal-join PNG → Claude's join-drawing Lua needed before release (same as horde head, M1 of round 4).
