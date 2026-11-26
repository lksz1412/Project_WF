# Step 76 review B report (bada-a3-reviewer a2416c4f78dd10923, returned 2026-11-26 ~19:42 +0900) — stored verbatim by master

중대 0 · 중간 1 · 경미 4

I found no defect in the code: none in Composition.lua or its tests. The one 중간 is a citation in CLAUDE_REVIEW.md that points to a label that does not exist.

## 중간 (suggested grade — master to confirm)

**M1. CLAUDE_REVIEW.md cites §19 "(c)" and "(d)", but §19 has no lettered items**
- `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md:51`: 「맞댐은 게임 확인 항목 `Collection/codex-briefs/phase27-game-check.md` 19절 (c) 를 볼 때까지 열린 사안이다.」
- `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md:71`: 「… 읽히는지는 게임에서 본다(19절 (d)).」
- What breaks: `phase27-game-check.md` §19 (lines 174–182) is seven unlabelled bullets. `grep -n "([a-e])"` finds no `(a)`–`(e)` anywhere in that file. If someone counts bullets from the top, "(c)" is the crest bullet (176 바뀐 것 · 177 테마 13개 · 178 문장), not the surround bullet at 179. Likewise "(d)" is the surround bullet, not the status-strip bullet at 180. Counting only the 결과 bullets lands on the intended items, but nothing in the text says so.
- Who goes wrong: the person running the game check, or master, follows CLAUDE_REVIEW §3 or §5 to "19절 (c)/(d)" and opens the wrong bullet. Partial offset: the surround bullet at :179 links back to 「CLAUDE_REVIEW.md 3절」.
- Connected places: the work log `iter_5/work_log-76.md:82` (DQ2) also says 「§19 (c)」. That is a record, so no change there.
- Existed before ff6d38d5: no. Both files are new in Step 76.
- The brief's rule for this file is "every line/number it cites must match". If master counts this as a wording slip, grade it 경미.

## 경미
1. `phase27-game-check.md:179` gives the ring and Onyx edges as closed ranges, 「x 55–1865 · y 796–856 … x 61–1859 · y 802–850」. The source, `28-devil-structure/index.md:3` and `:28`, uses half-open ranges `[55,796,1865,856)`. Someone measuring pixels may count column 1865 / row 856 as part of the ring.
2. `CLAUDE_REVIEW.md:11` says 「Onyx 가 아니거나 Masque 가 없으면 `:409-415` 에서 … 대체」. It does not mention that a single non-Onyx shown button sends that whole bar to the fallback (`Composition.lua:351` 「if not rect then return end」, tested by `parts.py:756-762`).
3. `Composition.lua:334-335`: 「local path = normal.GetTextureFilePath and normal:GetTextureFilePath()」 / 「path = path or (normal.GetTexture and normal:GetTexture())」. If the client's `GetTextureFilePath` returns a fileID number, `GetTexture` is never asked and `:336` falls back to the frame rectangle. The surround then looks as it did before the change, so nothing breaks. Whether the client does this is unverified: it cannot be shown offline.
4. `artwork/index.md:39` (a Codex record) gives the crest coordinates as 「x=chat3.outer.right-crestSize」. The code it describes, `tools/paint.py:396-400`, uses `panels["chat3"]["inner"]`, and so does `Composition.lua:306-307`. CLAUDE_REVIEW §1 does not list `:39`'s "outer" wording among the stale lines.

## Adversarial item: hooks and timer
I tried each path the brief names; none breaks:
- **Re-entry into `PaintSurround`:** none. `PaintSurround` → `GetSurroundPlan` → `onyxNormal`/`rootRect` only call getters on Normal regions (`IsShown`, `GetTextureFilePath`/`GetTexture`, `GetTexCoord`, `GetLeft`…), and those are not hooked. `paintPlacements` (`:443-461`) only writes to the composition's own pool textures. Nothing inside the paint calls `SetPoint`/`SetSize`/`SetTexture`/`SetTexCoord` on a Normal (hooks at `:527-529`).
- **Work every frame:** none from the code itself. The Normal hooks only queue a paint (`queueSurround` `:489-496`, at most one `C_Timer.After(0)` per frame). In Masque, the only callers of those four methods on the Normal are `Update_Normal` (`Normal.lua:81-92`: SetAtlas/SetTexture/SetTexCoord), `Skin_Normal` (`:183-239`: SetTexture/SetSize/SetSkinPoint), `Hook_SetNormal` (`:119-129`, on the button's SetNormalTexture/Atlas) and `SetEmpty` (`Icon.lua:88`). All are event-driven, with no OnUpdate. Whether Blizzard or Dominos call `SetNormalTexture` per frame in the live client: unverified.
- **Protected frames in combat:** none touched. A paint triggered by a hook writes only `DevilForever_CompositionSurround`, a child of the composition frame under `DevilForever_AppearanceRoot`. Those are plain frames (`Appearance.lua:35-41`, `Composition.lua:475-479`). Dominos and button frames are only read. `hooksecurefunc` on a secure button's NormalTexture runs after the original call and only starts a timer.
- **Wrong surround after a skin or scale change:**
  - Onyx → another skin without UseStates: Masque reuses the same `Normal_Custom` region (`Normal.lua:187-188`), and its SetTexture is hooked.
  - Onyx → a UseStates skin: the hooked `New_Normal:SetTexture()` fires (`Normal.lua:172`), and on the next frame `GetNormal` returns the new region, which falls back.
  - Back to Onyx: the hooked custom region gets SetTexture (`Update_Normal`).
  - Masque scale: `Region:SetSize` (`Normal.lua:234`) is hooked.
  - Dominos scale: `SetFrameScale` is hooked.
  - UI scale: `Appearance.lua:174` → `Apply` → `paintParts` → `PaintSurround`.
  - Remaining gap: a Normal region Masque creates after the last `watchDominos` is not hooked. Work A already filed this as DQ2.
- **Timer after a theme switch:** harmless. `PaintSurround` returns at `:472` once `hideParts` has cleared `partsShown`.

## Link check (callers, check only)
- `Appearance.lua:46,165`: `Create`/`Apply` signatures unchanged.
- `Crests.lua` 1–17: unchanged since ff6d38d5 (diff stat empty); `family`/`composition` fields used as before.
- `Chattynator.lua:133-160`: reads only `composition.parts.sizes[...].border`, which is unchanged. I also checked its uniform-border assumption against the thick top band. At fhd, the strip centre is 855, so the message top is 844 + 27 = 871 (`MESSAGE_TOP=27`, `TAB_ROW=22`). The inner top is 860 + 6 = 866, which equals the bottom of the band (854–866). No overlap.
- `fhd.lua:333-335`: bars 1–3 at x 61/661/1261, y 802, 48 px buttons with a 50 px pitch. So 61–1859 · 802–850, ± border 6 → 55–1865 · 796–856. This matches §19 and `index.md:28`.
- `fhd.lua:735-748`: Grid2 only; no link to the change.
- Composition.lua, parts.py and run.py at 893b1999 are identical to Codex 9313a13a and to the work tree (`git diff --stat` empty).

## 지도 밖 연결 (one item)
Other readers of `PARTS_SHIPPED`/`parts.shipped`/`GetPartsPlan`/`GetSurroundPlan` across `Collection` and `References`: only `hud_parts.py:21,236` (the table check, which passes in the work log) and `run.py:110`. `tests/chatsetup/run.py:1466,1472,1533` replaces `DevilForever_Composition` with its own stub, so filling the table does not affect it. `verify_archives.py` checks only the Composition surface paths. No new link found.

## Cited lines checked (CLAUDE_REVIEW.md)
All match the files they cite:
- Codex docs: `index.md:14,32,38,50,54`, `artwork/index.md:3,33,37,39`, `final-runtime/index.md:3,21-23,25`.
- Codex tools: `paint.py:112,281,303,327-338,615,635`, `final_runtime.py:173,183`.
- Composition.lua: `:57-68,123,296,301,303-311,316-329,331-361,405-415,424,489-496,510,524-534`.
- Tests: `parts.py:212` (`pad = pixels / 14` = region 128/112 of the visible size), `run.py:10-14,110`.
- Status strip: `StatusStrip.lua:297` (`SetFrameStrata("LOW")`), `Skin.lua:26` (a BACKGROUND texture used as the separator).
- Counts: 660 parts = 624 + 36, and the 94+/14− and 208+/6− line counts match the numstat. Band edges recomputed from PART_SIZES and the paint code: fhd 854–866 / 1046–1052, qhd 1178–1194, uhd 1808–1832. W − cap = 1872 / 3744.
- The 70 % crest crop matches `paint.py:254-272`.
- §19 items match the brief's summary of R252 (thick band kept, see-through kept, contact and status strip left to the game check). I did not read R252 itself; it was not an input.

## Execution
Work A's raw outputs agree with its log: `parts.txt` 17/17, `run.txt` 8/8, `hud.txt` `part files=660 problems=0 shipped table compared=True`, `luacheck.txt` `checked=7 failed=0`. I did not rerun them.

## Ranges read
- `Composition.lua` 1–598 (one window) and the diff ff6d38d5..893b1999.
- `parts.py` 1–480, 480–861.
- `run.py`: diff, 1–30, 95–130. The rest of the file is unchanged, so I did not read it.
- `CLAUDE_REVIEW.md` 1–80.
- `phase27-game-check.md` 160–182, plus the diff against 893b1999.
- `work_log-76.md` 1–83. The brief asked for the execution section only; the file is short and I read all of it.
- `Masque/Core/Regions/Normal.lua` 1–266. `Masque_Onyx/Skins.lua` 41, 44, 94–98, 291–295. Masque grep of IsEmpty / UseStates.
- `Appearance.lua` 1–192. `Crests.lua` 1–17. `Chattynator.lua` 108–113 and 115–200.
- `fhd.lua` 288–342, 730–751.
- Codex `index.md` 1–54, `artwork/index.md` 1–41, `final-runtime/index.md` 1–35.
- `paint.py` 110–114, 250–306, 325–340, 381–400. `final_runtime.py` 125–190.
- `StatusStrip.lua` 295–299. `Skin.lua` 20–30.

## Decision Queue
None beyond Work A's DQ1–3.
