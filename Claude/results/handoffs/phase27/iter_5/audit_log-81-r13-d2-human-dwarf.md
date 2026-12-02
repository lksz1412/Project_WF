# Step 81 review B — devil2 01:25 / human 01:28 / dwarf 01:39 (a026e364deb2725e4, ~02:0x +0900), stored by master (condensed)

devil2 · structure PASS (conditional) · seams PASS (composite) · identity yes (FHD borderline) · 중대 0 · 중간 1 · 경미 4
human · structure PASS · seams FAIL (status strip repeat bar) · identity yes · 중대 0 · 중간 1 · 경미 1
dwarf · structure PASS · seams PASS · identity yes · 중대 0 · 중간 0 · 경미 2
Common: hud_parts 660/0, parts 18/18, run 8/8, approved diffs empty, horde = 6c1ea488, alliance = 247b0ca8, status strips PASS (alpha_min 255), verify human 755/755, dwarf 755/755, devil2 725/725; band top line one y across the width for all three.

## Findings and master decisions
- devil2 M1: the surround-end wedge fix is ornament pixels drawn over the surround corner (exemption native_redraw_verify.py:236); in the product the ornament frame is BACKGROUND level 0 (Appearance.lua:37-38) while the surround is at bar strata (Composition.lua:484-485), so in game the surround would draw on top. Master verified the Lua lines. Decision: the ornament layer is not drawn by product code yet (Claude's pending work); horde's cap over the surround (R300) also needs it above → Claude will draw the ornament layer above the surround and below the action buttons. No Codex change.
- human M1: bright vertical bar in the status strip every 256 px at QHD (x 254+256k) and UHD (x 252/253+256k), inside the changed deck_fill art → Codex fix.
- dwarf minor 1: dark 1 px vertical line every 256 px in the status strip (FHD x 162+256k, QHD x 49+256k) → Codex fix (same kind as human's).
- dwarf minor 2: clamp shape differs per resolution (UHD U with two bolts, QHD Γ with one bolt — resembles the "7" the round-1 feedback rejected, FHD L) → Codex: UHD shape at all three.
- devil2 minor 2: devil2 Shalamayne uses the unrotated cut-outs; alliance uses the levelled r301 ones → Codex: use r301.
- devil2 minor 1 FHD weapons dots (size rule R277), minor 3 sword halves over the rail lines, minor 4 devil2 registration (Claude): recorded.
- human minor: divider foot rivet hangs below the base over the strip (position code-fixed) → recorded.
