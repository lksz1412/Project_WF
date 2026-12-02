# Step 81 review B — undead 02:56 re-check (a026e364deb2725e4, ~03:0x +0900), stored by master (condensed)

undead · structure PASS · seams PASS (fixed rows) · identity yes · 중대 0 · 중간 1 · 경미 1
Fixed: QHD pointed arch window on both corners (qhd-pointed-window PASS); surround bottom-edge rows one colour per row (straight-surround-bottom PASS, FHD dots 0). hud_parts 0, parts 18/18, run 8/8, only 15 undead files changed vs 910f4e87, approved diffs empty, status strip PASS, verify 764/764, frozen alpha 0, protected 0.
중간 1: the same 64 px repeat remains one band lower in the chat top band (FHD y 856–865 dots at x 34+64k / 31+64k; QHD y 1182–1193 corr 1.0 at 64; UHD y 1816–1831). Fixed-alpha parts (band_fill, deck_fill) → RGB only.
경미 1: the fixed line is a flat single colour per row — reads as a plain grey stripe next to the textured stone.
Master: second pass for undead — lower the contrast of the repeating features in those rows so no dots/wave are visible, and give the straight line a subtle low-contrast stone grain.
