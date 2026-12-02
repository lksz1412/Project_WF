# Step 81 review B — alliance 00:24 full + horde seams (a026e364deb2725e4, ~00:3x +0900), stored by master (condensed; numbers verbatim)

alliance · structure PASS · seams FAIL (one structural step; piece joins PASS) · identity yes (UHD/QHD) / borderline (FHD) · 중대 0 · 중간 3 · 경미 3
horde (07bc3c21, seams only) · seams FAIL (same structural step) · 중대 0 · 중간 2 · 경미 1

Structure (alliance): hud_parts 660/0; parts.py 18/18; run.py 8/8; status strip PASS (255, contrast 5.63–6.62); approved diffs 0; alliance_redraw_verify 653/653; chat #2A4A9A a92; R294/R292/R299/R301/R303 PASS (band cap step fixed).

## 중간 (master checked)
- A-M1 / B-M1 step of the chat top band's top line at both Dominos surround ends: UHD 8 px (x 433 / 3407), QHD 4 px, FHD 2 px — the surround's bottom edge (1816/1182/856) covers the band under Dominos while the band top outside starts at 1808/1178/854. Structural (9313a13a layout); hidden on devil by its shoulder plate, exposed now that shoulders carry only weapons. Master saw it in aU_ringend.png. → fix by art: continue the surround bottom-edge strip outward to the screen edge in the ornament layer (both themes).
- A-M2 FHD sword unreadable (blade mostly off-screen; consequence of R301 scaling) → decision queue.
- A-M3 sword pixels: whole cut-out rotated −0.80° (bicubic) then cut and bilinear-scaled; not the registered upper/lower; no recolour (source diff 0). → master default: accept the levelling rotation (keeps the blade straight, R280); record; registration.json to list the r301 cut-outs.
- B-M2 commit 07bc3c21 lacked the 48 approved horde Parts and tools → master verified (`git diff --stat 07bc3c21` 48 files) and committed them: c9d2e357 on the Codex branch.

## 경미
1. alliance hilt–frame 1–2 px translucent gap; butt check for alliance lowered to alpha ≥ 1 (native_redraw_verify.py:204-211).
2. UHD left blade tip x 1–55 faint (alpha 30–200).
3. FHD divider tops: dark trapezoid under the top band at 4 places.
4. horde FHD hammer heads cut at the screen edges (allowed by R293).
