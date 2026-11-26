# Step 79 review B report (bada-a3-reviewer a2416c4f78dd10923, ~03:55 +0900) — stored by master (findings verbatim; round notes condensed)

중대 0 · 중간 1 · 경미 2

One problem: the focus frame gets the friend/enemy order but none of the size difference R259–R260 asks for, because its aura layout is the party layout with one size. The docs and the work log state focus sizes that the code does not produce.

## 중간

**M1. Focus frame: the friend/enemy order applies, but the size rules cannot (layout is 24/24), while §20, the feature map and the install guide say it gets them**
- `Collection/AddOns/!DevilForever_Core/Presets/V2.lua` (new): 「for _, label in ipairs({"플레이어", "대상", "주시 대상"}) do root.dfAuraGeometry[label].order="by_reaction" end」.
- The focus frame uses layout "주시": `uhd.lua:457` 「["주시 대상"] = {… layout="주시", dfCompanion=true}」; `uhd.lua:599` 「proposal.namespaces.Aura.layouts["주시"] = DevilForever_Core.CopyTable(proposal.namespaces.Aura.layouts["데빌 파티"])」; party placement `uhd.lua:550-553` 「size=24,my_size=24 … new_row_size=false」, unchanged by this step.
- The managed rule takes sizes from the layout: `Layout.lua:479` 「size = math.max(1, math.floor(original.size * ratio)), my_size = math.max(1, math.floor(original.my_size * ratio))」; `:484-485` 「cfg.large_size, cfg.small_size, cfg.inner = cfg.my_size, cfg.size, … if not cfg.inner then cfg.size = cfg.my_size end」. With 24/24 the inner block's own auras are not larger, and the outer block's "all large" is the same 24. In `Forever.lua update_native`, `large == small`, so `new_line` is false and own auras share one row with others.
- What breaks: R259 「아군은 내가건 버프가 크게 적군은 내가건 디버프가 크게」 and R260 「아군 디버프는 크게 적군 버프는 크게」 are not met on the focus frame. The docs state they are: check list §20 「플레이어 프레임과 아군 대상(파티원·아군 NPC)·아군 주시 대상은 강화 효과가 프레임 바로 위(내가 건 것 큼 fhd 32 · qhd 43 · uhd 64 px …)…」; `data/feature-map.md:47` 「플레이어·아군 대상·아군 주시 대상은 강화 효과가 프레임 바로 위(내 것 큼)…」; `install/설치안내.md:66` 「내 캐릭터와 아군(아군 대상·아군 주시 대상)은 … 내가 건 것은 크게 자기 줄에 …」.
- The work log repeats the claim: `work_log-79.md` table 「friendly target / focus | … debuffs all 64」.
- Connected: the 「소환수와 주시」 layouts (`uhd.lua:598-605`); the `"주시 대상"` rule `{above=true,width=cw}` (`V2.lua:154`). Existed before a9883359: no.

## 경미
1. `Update.lua:930-932` native-buff branch 「for i = #weapons + 1, #controls do controls[i] = controls[i]:Delete() end」 deletes leftover buff controls without the reset `clear_auras` does (`:881` 「controls[i].cooldown.noCooldownCount = nil」) — a pooled control keeps `noCooldownCount`.
2. `Layout.lua:451` reads 「local unit = frame.unit」 for `UnitIsFriend`; `Forever.lua:191`, `:314` use 「frame.best_unit or frame.unit」 — order and icon-border reaction could disagree on a frame where they differ (none known among presets).

## Rounds (condensed)
- 연계: GetManagedLayoutDB callers (`Layout.lua:545`, `Forever.lua:282`, `:276`), new fields read only by update_native, cache key incl. weapons/friendly/counts; StacksByShownAuras one caller; native order and cache; catch-up revision 11, intoExisting honoured; §12 `true 11 11`; Musca registry/manifest/toc 1.22.0, WeakAurasSaved; Composition fileID fallback + test.
- 뜻: player, friendly/hostile target meet R258–R260; actual-count height out of combat; in combat outer container anchored to inner (estimate per ForeverUnitFrames); focus = M1; party unchanged.
- 적대: reaction flips — never mutually anchored; unreadable reaction keeps last; groups switched with SetAuraGroupEnabled; secret count entries keep counts; weapon ends in combat → SetPoint in combat (DQ3); target lost harmless; no per-frame work added.

## Ranges read (reviewer's statement)
`Layout.lua:395-554`; `Update.lua` diff + `:420-482`, `:860-960`, `:1007-1070`; `Forever.lua` diff + `:140-360`; presets `uhd.lua` diff, `:457`, `:546-605`, `:637`; `V2.lua` diff; Registry/Composition diffs; manifest grep; WeakAuras.toc; docs diffs; `work_log-79.md` whole. Not read whole (against the brief): `Update.lua`, `Forever.lua` remainder; test diffs (log verdicts used); ForeverUnitFrames evidence files (log quotes used).

## Decision Queue
- Focus: own/all-large sizes, or docs drop focus from size claims (M1).
