# Step 81 review B — alliance 01:24 (a026e364deb2725e4, ~01:3x +0900), stored by master (condensed)

alliance · structure PASS · seams PASS · 중대 0 · 중간 1 · 경미 3
Fixed: FHD divider trapezoid gone (fhd deck_joint rows 0–5, 84 px, alpha same); UHD tips x 0 / 3839, clipped 0, hilt gap 0, scale UHD 0.6379751 / QHD 0.4253168 / FHD 0.3189876; FHD bright pixel gone. hud_parts 0 problems, parts 18/18, run 8/8, status strip PASS, approved diffs empty, horde = 6c1ea488, verify 666/666.

## 중간 1 → user decision (not a Codex defect)
UHD left tip reaches x 0 only by alpha > 0: columns x 0–20 max alpha 3–43, alpha ≥ 200 starts ~x 55–70. Cause: the upper half (cut along the handle centre line) holds only a thin translucent sliver of the angled tip (r301-upper tip-end columns max alpha 23–133). The right (lower half) visibly reaches the edge (alpha 145 at x 3839, 255 ten px in). Making the left look like it reaches needs a larger scale for the left only, which breaks R295/R301 "same scale both halves" → asked the user.

## 경미
1. Codex checks.json (01:23:46) written before the final tool edit (01:24:59) — not a rerun with the final tool.
2. Bright-dot fix sits inside the vertically tiled surround_edge part (row 47 FHD / 55 QHD).
3. QHD corner join x 2323 luminance diff 4.86, not visible.

Committed on the Codex branch after review.
