# Step 81 review B — alliance 01:09 wedge fixes (a026e364deb2725e4, ~01:2x +0900), stored by master (condensed)

alliance · structure PASS · seams PASS · 중대 0 · 중간 0 · 경미 3
(a) line ends curve with the band cap — no wedge; (b) corner parts RGB only (alpha identical, frozen-alpha 0), grey mitre gone, clean T join; (c) hilt gap 0 (left last col 54/228/432 = frame x1−1, right first 1865/2331/3407 = x2), sword pixels unchanged (moved +2/−2, +1/−2, +2/−1). chat-top-full-width one value; seams 102/114/154 OK; 1:1 full-width scan clean. hud_parts 660/0, parts 18/18, run 8/8, status strip PASS, approved diffs 0, alliance_verify 656/656, horde = 6c1ea488.

## 경미 (master: fix before showing — visible flaws)
1. FHD divider tops dark trapezoid (x 431–445 and 3 more), deck_joint unchanged since earlier rounds.
2. UHD blade tips 1–2 px short of the screen edge (x 2 / 3838) after the hilt move; check loosened to abs ≤ 2 (captured_weapon_checks.py:221).
3. FHD one bright pixel at the inner bottom corner of the surround (~60, 849) from the corner recolour.
