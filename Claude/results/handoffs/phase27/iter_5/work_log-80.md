# work_log — Phase 27 Step 80 part 1 (theme decoration sample: horde, tauren, fhd) — work A (bada-a2-coder)

Brief `Claude/results/handoffs/phase27/brief-80.md:1-17` (read whole). Everything below is my (work A) reading and choice unless a source is named.

## Read

- `Collection/codex-briefs/appearance-29-theme-decoration.md:1-165` (whole): fixed values §2, §3-1 parts and frozen alpha, §3-2 anchors/boxes/forbidden rects/manifest, §4 horde and tauren rows, §5 checks.
- Old art: `Themes/{horde,tauren}/Composition/fhd_top.tga`, `fhd_deck_reviewed.tga` (rendered to scratch at 1920 width and viewed: horde = dark rusted iron, copper highlights, bevelled shoulders with rivets, rivets on rails; tauren = carved brown wood, horn-like end with leather X wrap and bone pins, fringe, red/cream zigzag band).
- Rejected Codex branch: `_local_only/codex-theme-decoration-20261127/References/codex-appearance/29-theme-decoration/index.md:1-40` and `samples/step90/tauren_fhd_light.png` (viewed): flat thin lines, crude horn silhouettes, no material depth — avoided.
- `References/codex-appearance/28-devil-structure/tools/final_runtime.py:1-165` (placement through `parts.onyx_session` + `Apply`, compositing order), `Collection/tools/hud_parts.py` (`tga_bytes` `:78-83`, `read_tga` `:138-160`, `line_difference`), `Collection/tests/composition/parts.py:320-360` (`onyx_session`, `visible_parts`), shipped horde fhd part pixels (Python, rows/bboxes).

## Decisions (mine)

1. Frame parts copy the shipped alpha for every frozen part (so the structure numbers stay exact) and repaint RGB only; `band_fill` body stays fully transparent; `band_cap_*` = ribbon + rail continued with a short end post (the ornament carries the end shape).
2. Textures are periodic in 256 and tied to screen x (caps use `(x − cap) mod 256` / `(W − 2·cap + x) mod 256`) — fixes minors ① and ③; surround corners use the edge thickness profile — fixes ②.
3. Ornaments: `end_left`, `end_right` (mirrored copy, own file), `divider1-4_top`. The anti-aliased rim is clipped out of every forbidden rect after drawing.
4. Tools: PIL only (no numpy), deterministic hashes, 4× supersampling with premultiplied reduction; bevel = offset difference of a blurred mask used only to shade (the output itself is not blurred).
5. First tauren end looked like a thin scythe (viewed at 4×) — redrawn as a thicker hooked horn on a carved post with a broad wrap, X lacing, two bone pins and eight tassels.

## Commands (deciding lines; raw in `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s80.af5F/`)

| Command | Deciding line |
|---|---|
| `python -X utf8 Collection/tools/theme_decoration_art.py --out <scratch>/try1` | rc=0 · forbidden overlap 154 / 170 (anti-aliased rims) → clip added |
| `… --out <scratch>/try2` | overlap 0 · tauren end judged crude at 4× → redrawn |
| `… --out <scratch>/try3` | overlap 0, viewed at 1:1 and 4× |
| `python -X utf8 Collection/tools/theme_decoration_art.py` (into `References/claude-appearance/80-decoration-sample/`) | rc=0 · `horde: frozen alpha diff 0, band body alpha0 1.000, upper band alpha0 0.885, status range 8.97, ornament forbidden overlap 0, inside boxes True` · `tauren: … upper band alpha0 0.911, status range 32.84, … overlap 0, inside boxes True` · seams pass (deck top rail max 1.75 / 3.25, band rail max 0.5 / 2.5) · corner vs edge 0 |

Outputs: `References/claude-appearance/80-decoration-sample/` — `Parts/{horde,tauren}/fhd/*.tga` (16 each), `Ornaments/{horde,tauren}/fhd/*.tga` (6 each), `ornaments.json`, `report.json`, previews `{horde,tauren}_fhd_{light,dark}.png`, zooms `*_zoom4x_left_end.png`, `*_zoom4x_divider1_top.png`, `index.md`. Not written: `Collection/AddOns/.../Themes/*/Parts/`, `Composition.lua`.

## Decision Queue

1. Whether the user likes the direction (horde bracket with spikes; tauren horn + wrap) before the other 11 themes and qhd/uhd.
2. The end ornaments' lower part sits behind the chat tab row (band centre) — readability only in game.
3. The divider caps cover the joint's top rivet (each cap draws its own rivet).
