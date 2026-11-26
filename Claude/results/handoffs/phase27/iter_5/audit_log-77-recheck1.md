# Step 77 re-check 1 (review B a2416c4f78dd10923, ~20:18 +0900) — stored by master (verbatim core findings)

Step 77 re-check, review B — `Collection/codex-briefs/appearance-29-theme-decoration.md` (161 lines, read whole)

중대 0 · 중간 1 · 경미 3

C1, M2a, M2b and M3 are resolved. Every box and forbidden rectangle matches `geometry.json` when recomputed. One §4 suggestion (skyborne-horde action-corner gussets, :132) cannot be drawn inside its anchor's usable area, so it is the one 중간.

## 중간

**N1. §4 skyborne-horde: the action-corner gussets do not fit the allowed area**
- Brief :132: 「행동 칸 귀퉁이 삼각 덧판(장식 층 `divider2_top`·`divider2_foot`·`divider3_top`·`divider3_foot` — 행동 칸 양옆 칸막이)」
- Forbidden rect :82: 「행동 칸 안쪽(단축바 4·5) | (884, 866, 1281, 1046) | … | 버튼 자리(…) · Claude 가 더한 제한」
- In the old art (scratch `old_skyborne-horde.png`, 1:1 at fhd), the four gussets are triangles about 30×25 px sitting inside the action panel interior, at its corners.
- Usable area at those anchors once the forbidden rects are removed (fhd, `divider2_top` box [837,850,917,878)): the ribbon and top border, y 850–866; the 14 px divider column; the 6 px action border (878–884).
- `divider*_foot` likewise keeps only the divider column and the bottom border row 1046–1052. Nothing can go inside the action interior.
- Who goes wrong and how: Codex, following :132, either draws a thin sliver that does not read as a gusset, or draws the old triangle and fails the §5.4 overlap count (:141).
- Connected places: :82 is work A's own addition (work_log-77 Decision Queue 6). Bars 4 and 5 sit only at fhd y 866–964 (`Presets/fhd.lua:336-337`). So the lower part of the action interior, about y 964–1046, holds no buttons. That is where the old bottom gussets were.
- Existed before: no, the item is new in this round.

## 경미
1. :142 ② catalogue hash list cannot give per-pixel alpha difference counts asked at §5.3 (:140); Codex needs the old TGA files (e.g. `git show 467031d2:<path>`), not said.
2. :140 (나) luminance ≤ 40 does not say which pixels; composited status rows include `deck_joint` and bottom rivets (`Composition.lua:301`) — measured horde `deck_joint` 114.6 / 96.5 / 104.8, so a composited measurement fails before any change.
3. Manifest example :98 `"file"` path base not stated (:61 gives the full path).

## Earlier findings
C1, M2a, M2b, M3 resolved (details: anchor boxes recomputed from geometry.json — end_left/right, divider_top/foot, panel outer, forbidden rects all match; manifest example inside its box; cross-references after renumbering consistent; banned words only in the §7 list).

## Decision Queue
- Whether the action-inner forbidden rect (:82) should cover the whole interior or only the button rows (fhd y 866–964). Decides whether N1's gussets can exist.
