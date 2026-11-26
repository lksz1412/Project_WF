# Step 77 review B report (bada-a3-reviewer a2416c4f78dd10923, returned 2026-11-26 ~20:02 +0900) — stored verbatim by master

Step 77 review B — Codex brief `Collection/codex-briefs/appearance-29-theme-decoration.md`

중대 1 · 중간 2 · 경미 2

Main result: followed exactly, the brief cannot bring back most of the old per-theme decoration. Only the two band end caps may change shape, and they are the same parts that already carry the only per-theme difference the user rejected (R252 ③). The brief's own per-theme suggestions in §4 do not fit the places it allows. Of the 16 cited code and tool spots I opened, only `paint.py:580-585` does not say what the brief claims (경미 1); the measured alpha values in §3 match the files.

## 중대

**M1. The alpha rule leaves room only for the parts that already differ (meaning / intent defect)**
- Brief :52 — 「알파 모양을 바꾸지 않는 부품: `band_fill` · `deck_fill` · `deck_cap_*` · `deck_joint` · `rivet` · `surround_*`. 이 부품들은 RGB(색·명암·무늬)만 … 알파 모양을 바꿔도 되는 것은 `band_cap_*` 뿐이다」
- Brief :9 states the goal against this: 「테마끼리 다른 것이 색과 위 띠 양 끝의 작은 끝 마감(fhd 48 · qhd 64 · uhd 96 px 폭)뿐이다」.
- What breaks: the only part allowed a new shape is `band_cap_*`. That is fhd 48×124 at each screen end, 2 × 5,952 px. Every other change is recolouring inside strips 6/8/12 px thick (14/18/26 px at the dividers). Following §3 exactly gives "colour plus small end caps" again, with texture inside the thin strips. That is the state R252 ③ rejected. The proposal route (:55-57) produces nothing visible now, because the code does not draw proposals.
- My measurement (current art, read-only Python over all 13 themes × 3 presets):
  - Alpha-channel SHA-256: `band_cap_left/right` = 13 distinct values. All other 14 parts = 1 each, including `surround_corner_tr/bl`, which the brief says were not measured.
  - So the parts frozen by :52 are exactly the parts that today look the same in every theme.
- Codex's own tool already fixed this: `paint.py:580-585` asserts a common alpha for `deck_fill`, `deck_joint`, `rivet`, `surround_edge_top` and `surround_edge_left` across themes. :52 carries that rule forward.
- Old ornaments are far larger than the allowed places. Sizes below are judged by eye on the scratch PNGs, which are 1:1 at fhd 1920 width (추정):
  - **tauren**: horn cap with leather cross and bone pins about 140×65 px. Tassels hang below the band into the chat1 top. Red/cream zigzag band about 14 px tall along the very bottom.
  - **nightelf**: leaf cluster at the top-left about 90×50. Fern cluster at the bottom-left about 160×85. Vines along the whole band body and the whole bottom rail.
  - **dwarf**: angular corner block about 140×60. Bottom rail about 30 px tall with diamond studs about 30×15 sitting under the dividers, not on a 256 px repeat. Triangle flares at the divider feet about 40 px wide.
  - **human**: towers about 30–45 px wide, which fit a cap. But the stone shoulder curve runs to about x 130, and the blue cloth band runs along the bottom.
- The brief's own §4 suggestions do not fit §3:
  - :69 dwarf 「마름모 징·홈 무늬(`deck_fill` 아래 테두리 — 256 반복)」: a 6 px row cannot hold 30×15 diamonds, and a 256 px repeat cannot line up with the dividers.
  - :73 tauren 「뿔 끝 + 가죽끈 + 술(`band_cap_*`)」: 48 px wide versus about 140 px.
  - :73 「지그재그 짠 무늬(`deck_fill` 아래 테두리 줄 안 — 상태띠 자리는 그대로)」: squeezes a band about 14 px tall into 6 px.
  - :71 nightelf 「넝쿨(반복 띠 줄 안에서 256 반복으로)」: a vine inside a 6 px metal line.
  - :47 「한 번만 나오는 장식(모서리 쇠붙이·매듭 등)은 여기 테두리 안에 둔다」: the place is `deck_cap` cols 0–6, a 6 px column.
- Connected: :14 「3절의 자리 안에만 넣는다」 · :44-50 table · :85 (§5.3 alpha check) · :104 (Claude's later alpha check) · §4 rows :65-77. Work A's log decision 1 and Decision Queue 2 already show awareness of this.
- Existed before: new file.

## 중간

**M2. Places that need no code change but that §3 closes**
- Brief :45 (`band_fill`): 「그 위 몸통은 투명 그대로」. :46 (`deck_fill`): 「알파 92 막과 상태띠 자리는 지금 그대로」.
- **(a) Band body above the bars.** The band covers fhd y 736–860 (`appearance-28-devil-structure.md:11`). The bar surround is y 796–856, x 55–1865 (`28-devil-structure/index.md:28`). That leaves a strip about 60 px tall across the whole width, plus x < 55 and x > 1865.
  - Today it is alpha 0. My measurement: horde `band_fill` x=100 runs fhd (0,114,α0)(114,118,α88)(118,124,α255).
  - In the old art the band top edge and nightelf's vines sat there.
  - A sparse 256 px-repeat trim at the band's top rows would leave most of it see-through. It is closed only because :52 freezes `band_fill` alpha.
  - Caveat: Dominos class bar is saved at fhd x=260 y=748 (`Presets/fhd.lua:341`), so part of that strip sits behind it.
  - Whether a sparse trim conflicts with R252 ② 「비치는게 더 좋다」 is a user call → Decision Queue.
- **(b) Status zone, colour only.** fhd deck rows 192–213 are α162 in every theme (my measurement: `deck_cap_left` col 0 runs (0,192,255)(192,213,162)(213,214,255)).
  - The old tauren zigzag, human blue cloth and dwarf rail sit at the very bottom of the old deck, judged by eye in the same y range (추정).
  - The brief freezes even the RGB of that zone (:46, :73). Work A's Decision Queue 2 gives the reason: status text readability, game-check §19.
  - Changing the RGB while keeping α162 needs no code change, but the brief does not offer it.
- Who goes wrong: Codex, following §3, puts these motifs into 6 px rows or into proposals only, so nothing visible comes back for those themes.

**M3. Copied tools cannot run in the 29 folder: `geometry.json` is missing there**
- Brief :86 — 「`28-devil-structure/tools/` 의 도구(`paint.py`·`preview.py`·`final_runtime.py`)를 `29-theme-decoration/tools/` 로 복사해 경로를 29 폴더로 바꿔 쓰고, 새 해시 목록도 29 폴더에 둔다」
- What breaks: all three tools take their reference folder from their own location, so after the copy it is the 29 folder:
  - `paint.py:14` `REFERENCE = Path(__file__).resolve().parents[1]`, then reads `REFERENCE / "geometry.json"` at :383, :626 and :633.
  - `final_runtime.py:14` (same), then :98 `geometry.json` and :163 `artwork/catalogue_report.json`.
  - `preview.py:16` `OUTPUT = …parents[1]`, then :537 `OUTPUT / "geometry.json"`.
- The brief never says to copy or recreate `geometry.json` in 29. The copied `paint.py --all` and `final_runtime.py` fail with a missing file. Codex must then guess one of three things:
  - copy the frozen 28 file;
  - capture new geometry with `preview.py --geometry`, which changes the source hashes that `verify_sources` (`final_runtime.py:98-105`) checks;
  - run the 28 tools in place, which overwrites the 28 record the brief forbids touching (:86).
- This is the "run without asking back" gap the review order asked about.
- Connected: :87 (output folder), :88 (commands and output lines go into index.md).

## 경미
1. Brief :86 「`paint.py:580-585` 의 「공통 알파」 검사는 3번과 같은 조건이므로 남긴다」 — not the same condition. `paint.py:580` covers only `("deck_fill", "deck_joint", "rivet", "surround_edge_top", "surround_edge_left")`, and it compares themes with each other inside the new set. §5.3 compares 12 parts against `467031d2`.
2. Brief :32 cites `appearance-28-devil-structure.md:56` for the action and minimap floors being alpha 92. That line covers only the minimap; the action see-through part is supported by `CLAUDE_REVIEW.md:69`.

## Checked with no defect found
- All 16 cited spots open and say what the brief says, except `paint.py:580-585` (경미 1):
  - `Composition.lua:36-40, 43-51, 52-55, 57-68, 65, 78-91, 93-95, 229-236, 238-252, 293-297, 298-302, 303-311`
  - `paint.py:17` (TINT α92), `:18` (AA=6), `:99-120` (metal_strip), `:112`, `:281`, `:284-285`, `:300-303`, `:311-317`, `:478-483`, `:254-276`
  - `final_runtime.py:91-106, 130-154, 163-164, 183`
  - `hud_parts.py:41-46` (seam 2.0/8.0, ramp 24), `:78-83, 138-160, 167-189, 205-208`
  - `appearance-28:10, 14-44`; `appearance-27:45-46, 50`; `28/index.md:26-30`
- §3 numbers match my measurement:
  - `band_fill` α runs fhd/qhd/uhd: 114/118/124 · 132/136/144 · 188/192/204.
  - `deck_cap` edge: 0–6 / 0–8 / 0–12 opaque down to 192 / 224 / 304.
  - Horde cap rows 48/63/93 (from work A's bounding box, consistent).
- Caps fhd < 55, qhd < 229, uhd < 433: no overlap with the bar surround.
- §4 「보이는 것」 for human, tauren, nightelf and dwarf matches what I see in the old PNGs.
- Measured and model values are separated: §3:40 marks Claude's measurements; §5.6 asks Codex to mark measured versus model values and cites the `gap_px` constant.
- Branch base: "the latest commit carrying this brief". Codex can find it, and work A's Decision Queue 3 offers the hash.
- The forbidden-word list matches master brief item 7.

## Ranges read
- Brief `appearance-29-theme-decoration.md` 1–105 (whole).
- `brief-77.md` 1–21.
- `work_log-77.md` 1–52 (whole; short).
- `appearance-28-devil-structure.md` 1–129 and `appearance-27-hud-parts.md` 1–88 (whole).
- `Composition.lua` 1–598 (read whole earlier in this session for Step 76; unchanged since).
- `paint.py` 1–24, 40–46, 97–122, 250–320, 325–340, 381–400, 474–486, 576–588, 620–645.
- `final_runtime.py` 1–16, 88–107, 125–218.
- `preview.py` grep (16, 524, 537).
- `hud_parts.py` 38–47, 76–84, 136–210.
- Images viewed: `old_human`, `old_tauren`, `old_nightelf`, `old_dwarf`, `new13_0` (a quarter of `themes_13.png`). I did not view `comparison_fhd.png` or the other old PNGs.
- Python measurement run from a heredoc, nothing written to disk.

## Decision Queue
1. Whether sparse ornaments on the band body (y 736–796 fhd), or colour-only motifs in the α162 status zone, are compatible with R252 ② and with status-text readability: user decision (M2).
