# Step 72 review B report (bada-a3-reviewer a2416c4f78dd10923, returned 2026-11-26 ~20:37 +0900) — stored verbatim by master

Step 72 review B — aura order, top-right hidden, dispel border (P1 code ②)

중대 1 · 중간 0 · 경미 3

The dispel border (R247) will not show on the Forever client. On that client PitBull4 always hands debuffs to Blizzard's native aura container, so the code that runs the highlight filters never sees a debuff. The aura order, the catch-up and the top-right hiding hold up against everything I tried.

## 중대

**C1. On the Forever client debuffs never reach the highlight filter, so the border never shows**
- Where the debuff path splits, `Collection/AddOns/PitBull4/Modules/Aura/Update.lua:871-874`:
  ```
  if self.UpdateNativeDebuffs and self:UpdateNativeDebuffs(frame, db) then
  	-- Blizzard owns these aura assignments, including secret combat data.
  	-- Do not leave a second, readable-only set of icons underneath them.
  	clear_auras(frame, false)
  ```
  Debuff entries reach `HighlightFilter` only through `update_auras` (`Update.lua:216-217` 「if db.highlight then PitBull4_Aura:HighlightFilter(db, entry, frame)」). The other route, `HighlightFilterIterator`, runs only when `enabled_debuffs` is false (`:879-884`).
- `Collection/AddOns/PitBull4/Modules/Aura/Forever.lua` is loaded only on Forever (`:6` 「if not PitBull4.Compat.IsForever then return end」). There, `UpdateNativeDebuffs` (`:246-248`) calls `update_native` with no combat or restriction check. Unlike buffs (`:252-258`), debuffs are not limited to combat.
- `update_native` returns false only when the container is unavailable, `force_show` is set, or there is a debuff filter: `:270` 「if unavailable or frame.force_show or (not is_buff and cfg.filter and cfg.filter ~= "") then」. In every other case it returns true (`:277`, `:307`, `:345`).
- All three layouts this step turns on have no debuff filter: `filter=""` in `Presets/uhd.lua:504` (보통, 대상) and `:553` (`partyAura`, used by 데빌 파티). The same holds on fhd and qhd.
- What breaks: `highlight=true` with `!H` (a debuff-only filter, `Options.lua:1680-1686`) never gets a debuff entry, so `SetHighlight` (`Highlight.lua:172-205`) always finds no result. The frame border never changes colour for player, target or party, in combat or out. R247 is not delivered.
- `Forever.lua` has no highlight code (grep finds no "highlight"). The only fallback is a client where the container cannot be created (`:282-285`).
- Evidence tier: established by reading the call chain. Not seen in game, and I did not run it.
- Gates: none checks the behaviour. The layoutv2 asserts check only the stored values (`highlight`, filters, style). `pitbull4runtime` and `pitbull4` do not mention highlight (grep found nothing).
- Connected places: `Update.lua:845-891` (UpdateAuras) · `Highlight.lua:85-110` (iterator) · check list `phase27-game-check.md` §18, the 해제 테두리 item · `Collection/data/feature-map.md:47`, which now promises the border.
- Existed before cfb5d3ef: the native-path code is older; the highlight had been off (`highlight=false`). This step turns on a feature that cannot work on the target client.
- 지도 밖 연결: `Update.lua:845-891` and `Forever.lua:246-273` are not in work A's impact map (`work_log-60.md:1417-1433`). The map lists `Forever.lua:263` only as a caller of the layout rule.

## 경미
1. `Collection/codex-briefs/phase27-game-check.md:172`: 「이전 판 설치: 다음 접속에 명령 없이 위 셋이 그대로 되는가.」 There are four items above it (target, player, top-right, dispel border).
2. `Collection/AddOns/PitBull4/Modules/Aura/Layout.lua:472`: 「first.offset_y = math.max(2, math.min(db.layout.buff.offset_y, db.layout.debuff.offset_y), rule.top_margin or 0)」. The default buffs-first branch now also uses the lower of the two offsets; it used to use `buff.offset_y`. A managed frame whose stored layout has the debuff offset below the buff offset would move its buffs down. Not the case for any preset layout (보통: buff 8 < debuff; party copies: both −2).
3. Work A's Decision Queue 3, confirmed. The catch-up writes with `Core.WriteOver`, which creates missing tables (`Core.lua:271-283`, `Presets.lua:530`). A collection profile with no "데빌 파티" Aura layout gets one holding only the five dispel keys (`V2.lua:54-58`).

## Adversarial items I tried (no defect found)
- Rule table nil: `rule.order` is read only after `type(rule) ~= "table"` returns (`Layout.lua:435-436`).
- Own-debuff rows: with `new_row_size` and `my_size ~= size`, height = own rows + others' rows (`:480-481`) = preset `debuffHeight` (`uhd.lua:510-511`); otherwise shared flow `rows_height(2*first_max, max(my_size, size))` (`:483`), conservative; `rows_height` reads spacing from `first` (`:474-475`).
- Buffs inside the debuff block: none. `second.offset_y = first.offset_y + first_rows + max(2, first.row_spacing)` (`:485`).
- Cache: the `same` check (`:444-452`) compares rule table identity; catch-up runs before PitBull4 reads the profile (`Presets.lua:617-621`); `dfAuraGeometry` written fresh under `replace`.
- Frames with no rule (e.g. "플레이어 아래 대상"): preset offsets already put debuffs first (`uhd.lua:508-513`).
- AceDB filling `!L/!I/!J`: four-entry list blocks it; logout strips default-equal entries, load restores {"!H","","",""} / {true,false,false,false}; `HighlightFilter` skips "" (`Highlight.lua:124`).
- Existing user layouts: catch-up touches only collection layout names (`V2.lua:4`, `:52`); foreign profiles untouched (`Presets.lua:568-573`).
- HideBlizzard `aura`: hides `BuffFrame` + `TemporaryEnchantFrame` (or `DebuffFrame`) (`HideBlizzard.lua:295-296`); weapon enchant known (DQ1); `castbar=false` kept.
- Focus and pet copies: `highlight=false` after copy (`uhd.lua:592`, fhd/qhd :592); catch-up writes false.
- Callers `Layout.lua:493`, `Forever.lua:263` get the same return shape. Later commits do not touch these files.

## Ranges read
Diff `cfb5d3ef..9769efeb` (V2.lua, uhd.lua, Layout.lua, layoutv2/run.py, check list, feature map; fhd/qhd by grep) · `uhd.lua:480-525, 543-556` · `V2.lua:1-75, 140-152` · `Layout.lua:405-502` · `Forever.lua:1-40, 230-348` · `Update.lua:205-222, 840-895` · `Highlight.lua:1-206` · `Options.lua:20-35, 105-130, 1676-1690` · `HideBlizzard.lua:270-315` · `Defaults/PitBull4.lua:238-265` · `Presets.lua:60-80, 290-310, 363-556, 560-660` · `Core.lua:271-283` · `brief-72.md` (whole) · `work_log-60.md:1356-1453`.

## Decision Queue
- Whether debuffs should take the readable path out of combat, or the native container should get its own highlight, so that R247 works on Forever. Choosing the fix is master/A work.
