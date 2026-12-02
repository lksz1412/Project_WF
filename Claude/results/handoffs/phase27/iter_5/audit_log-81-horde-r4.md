# Step 81 horde round 4 — review B (a026e364deb2725e4, ~23:2x +0900), stored by master (findings condensed; numbers verbatim)

horde · structure PASS · identity borderline (UHD/QHD yes, FHD borderline) · 중대 0 · 중간 3 · 경미 3

Structure: hud_parts --check `part files=660 problems=0`; parts.py `18/18`; run.py `8/8`; status strip alpha_min 255 all three, UHD contrast 5.77 PASS; devil/orc/tauren diff 0; horde_redraw_verify `740/740`; frozen alpha 0; protected-zone overlap 0.
Weapon pixels: cut-out vs source RGB max diff 0; placed halves differ in 0 fully opaque pixels (cut/scale/180° only); halves FHD 130×30, QHD 173×40, UHD 260×60; head height 30/40/60; orientation matches R292; banner ≤ 1/3 and 0 overlap with head (R291).

## 중간 (master checked against the crops h4-L/h4-R and the report's measurements)
- M1 QHD/UHD hammer head lies mostly in the proposal-join PNG, not in product `Ornaments/*/end_*.tga` (UHD head x 344–433 vs end box edge x 320 → 0 head pixels in product). Needs the join-drawing Lua (Claude's code work) before release. → Claude code task, not Codex.
- M2 FHD half placed at x −75: 75 px of handle off-screen; only head + ~10 px handle visible; banner 9×5 px. → Codex fix.
- M3 hammer head body does not touch the Dominos surround: gap UHD left 12–19 px, right 13–19 px, QHD left 4–13 px; the butt-join check passes only via the rail line. Visible in master crop h4-L (gap between head and frame). → Codex fix.

## 경미
1. 3D-rendered hammer on painted rail — mixed style (user chose cut-out, R285): info only.
2. UHD banner extends 43 px beyond the handle's outer end.
3. registration.json rewritten 23:13 (shalamayne work), doomhammer values unchanged.

## Decisions (master defaults, decision queue)
- M2: FHD — the whole half must stay on screen; scale down so it fits, head ≥ 24 px.
- M3: head body must touch the surround (0 px gap in head rows).
- M1: Claude implements the ornament/join layer in Composition.lua before release (already pending work).
