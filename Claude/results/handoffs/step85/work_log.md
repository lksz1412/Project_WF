# Step 85 — work log (A2 coder)

Task: bar-surround side pieces (ornament layers `above_surround` and `join`, every theme and preset) always drawn
with the theme's ornaments; no dependency on the default surround box (user decision R394). Meters untouched.

## Files read (judgement basis)

- `Collection/AddOns/DevilForever_Appearance/Composition.lua` 1-937 (whole)
- `Collection/tests/composition/parts.py` 1-1081 (whole)
- `Collection/tools/ornaments_data.py` 1-306 (whole)
- `Collection/tools/hud_whole_art.py` 60-420 (session, assemble, build, render, check, ornament_layer) + grep of the rest for ornament/above
- `Collection/AddOns/DevilForever_Appearance/OrnamentsData.lua` 1-20 (header, surround), 70-80 (devil2 qhd/uhd); every `layer =` entry listed by grep (alliance/devil/dwarf/.../undead joins = "join", devil2 joins = "above_surround", devil2 end_right = "below_surround_and_buttons")
- grep over Collection (excluding upstream) for `defaultSurround`, `ornamentsAbove`, `ornamentJoin*`, `ornamentFrame`, `gated`, `OrnamentsData`, `desired_surround_outer`, `.surround` readers
- `Claude/results/handoffs/phase9/iter_1/work_log-a2.md` (gate command forms)

## Impact map (before editing)

| Place | What it reads / does | Verdict | Reason |
|---|---|---|---|
| Composition.lua 366-371 comment | describes the default-box gate | change | gate removed |
| Composition.lua 425-426 `gated`/`above` fields | classify pieces into pools | change | `gated` meaning "hidden off the default box" is gone; field becomes `join` (layer join, not over the surround) — same set (JOIN and not thicker) |
| Composition.lua 415 `thicker` | joins over the surround for a thicker theme surround | check-only | kept as designed |
| Composition.lua 434-445 `defaultSurround` | only caller = layerOrnaments 776 | change (remove) | no caller after the change |
| Composition.lua 738-769 `paintOrnaments` | paints join pool then hides it; above frame hidden | change | join pool stays shown; above frame still hidden until layerOrnaments sets strata |
| Composition.lua 773-785 `layerOrnaments` | shows joins/above frame only on default box | change | always shown when painted; strata/level over the surround when a surround plan exists |
| Composition.lua 787-796 `hideParts`, 885-892 pcall error path | reset `ornamentJoins` | change | `ornamentJoins` counter only fed the gate loop; removed |
| Composition.lua 810 `PaintSurround` call | `layerOrnaments(self, plan, theme, preset)` | change | signature drops theme/preset |
| OrnamentsData.lua header + `surround` table | read only by `defaultSurround` | change | orphan after removal; header text describes the gate |
| ornaments_data.py docstring 13-14, 31-34 + `lua_text` header/`surround` emission | generator of OrnamentsData.lua | change | keep generator and file identical; `desired_surround_outer` still used by `covers()`/`join_position()` (layer choice, default x) — kept |
| hud_whole_art.py `ornament_layer` (reads `above`) | export of ornament boxes | check-only | `above` field unchanged |
| hud_whole_art.py `check` | renders with and without WholeFrames, same code both sides, ideal Onyx | check-only | run as gate |
| tests/composition/parts.py | no ornament gate test (OrnamentsData not loaded in sessions) | change | add Onyx-fails case |
| WholeFrames.lua signature | excludes ornaments | none | ornaments not in the part list |
| Meters (Details, threat), Dominos, art TGAs | — | none | not touched |

## Baseline

- `python -I Collection/tests/composition/parts.py` → `lupa=2.8 cases=23 passed=23 failed=0` (raw: `_local_only/rf27/work/step85/baseline_parts.txt`)
- `python -I Collection/tools/ornaments_data.py --check` (before) → `... differing=4 stray joins=0`, DIFFERS = alliance qhd/uhd join_left/join_right TGAs only (pre-existing; OrnamentsData.lua not differing). Generator is NOT run in write mode (would overwrite art TGAs).

## Changes

- `Collection/AddOns/DevilForever_Appearance/Composition.lua`
  - 366-370 comment: joins and above-surround pieces drawn wherever the bars and their surround are, and with no surround.
  - 425 field `gated` -> `join = entry.layer == ORNAMENT_JOIN` (`above` unchanged: ABOVE, or JOIN with a thicker surround).
  - old 432-445 `defaultSurround` removed (its only caller was layerOrnaments).
  - 721-754 `paintOrnaments`: join pool painted after the flat pool and left shown (no hide, no `ornamentJoins` count); above frame still hidden here.
  - 755-766 `layerOrnaments(self, plan)`: above frame shown whenever its pieces painted; strata = surround strata, level = surround level + 1 when a surround plan exists, else the frame keeps its last strata/level.
  - 771 `hideParts`: `ornamentJoins` reset removed; 790 `PaintSurround` call `layerOrnaments(self, plan)`; 871 pcall error path `self.ornamentsAbove = false`.
- `Collection/AddOns/DevilForever_Appearance/OrnamentsData.lua` 1-8: header text updated, `surround` table removed (orphan). Hand edit made identical to the generator output (verified by `--check`, file not differing).
- `Collection/tools/ornaments_data.py`: docstring 13-14, 30-33; `lua_text` header lines and `surround` emission removed; unused `geometry` parameter of `lua_text` dropped (definition + the one call in `main`). `desired_surround_outer` still used by `join_position`/`covers` (layer and default place of a join).
- `Collection/tests/composition/parts.py` (after `apply_moved`): `ornament_session`, `drawn_ornaments`, `SIDE_PIECE_CASES`, `side_pieces_problems`, case `side_pieces_drawn_without_onyx_moved_or_hidden_bars` — devil2 uhd/qhd (above_surround), alliance uhd (join + thicker -> above frame), horde uhd (join on the composition frame); Onyx detection failing (no Masque, bar frames = visible + 1 px so surround = Onyx surround + 3 px per side, asserted), bar 1 moved 300 px, bars hidden; joins drawn on the expected frame, drawn set equals the Onyx case, above frame strata/level = surround + 1; then every theme x preset in the fallback case draws every ornament OrnamentsData lists.

## Gates (raw output under `D:\Projects\Project_WF\_local_only\rf27\work\step85\`)

| Command (Git Bash, repo root) | Verdict line |
|---|---|
| `python -I Collection/tests/composition/parts.py` (after) | `lupa=2.8 cases=24 passed=24 failed=0` (after_parts.txt) |
| new case against HEAD Composition.lua + HEAD OrnamentsData.lua (`old_check.py`, scratch) | `problems=36` — joins not drawn in fallback / moved / hidden states for all 4 cases; Onyx case drew them (old_check.txt). Reproduces the in-game cut. |
| `python -I Collection/tests/composition/run.py` | `lupa=2.8 cases=9 passed=9 failed=0` (run.txt) |
| `python -I Collection/tools/luacheck.py Collection/AddOns/DevilForever_Appearance` | `runtime=Lua 5.1 luajit=False lupa=2.8 checked=9 failed=0` |
| `python -I Collection/tools/ornaments_data.py --check` (after) | `... differing=4 stray joins=0` — same 4 alliance join TGAs as baseline; OrnamentsData.lua not differing |
| `python -I Collection/tools/hud_whole_art.py --check` | `whole checks=39 failed=0` (whole_check.txt) |
| `python -I Collection/tools/build.py --dry-run` | rc=1 `ERROR diff failed for Chattynator/Skins/DevilForever.lua: diff: nul: No such file or directory` — environment: patches.py passes `os.devnull` ("nul") to Git Bash diff; unrelated to this change |
| same via `build_wrap.py` (sets `os.devnull="/dev/null"`, runs build.py unchanged) | rc=0 `dry-run folders=30 files=4244 target=...DevilForever-0.1.5.zip` |

## Left unverified

- In-game: which `onyxNormal` check fails in the client is still unknown (not needed for this fix; the side pieces no longer depend on it). Surround ring itself still measures 3 px larger in the game.
- With no surround plan (bars hidden / no Dominos) the above frame keeps its previous strata/level (or BACKGROUND, level of a child of the composition frame, if never set) — harness frames do not model inherited strata.
