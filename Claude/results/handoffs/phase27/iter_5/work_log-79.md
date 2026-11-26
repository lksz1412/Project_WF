# work_log — Phase 27 Step 79 (R258) — work A (bada-a2-coder)

Brief `Claude/results/handoffs/phase27/brief-79.md:1-30` (read whole). Base HEAD a9883359 (tree had only the `Collection/manifest.*` autocrlf flag from Step 72-fix install; bytes = HEAD). Everything below is my (work A) reading and choice unless a source is named.

## Read (files · ranges)

- `Presets/uhd.lua:456-640` (aura block `:486-524`, party `:546-592`, `dfAuraGeometry` `:627-631`); `fhd.lua:486-524`, `qhd.lua` (diff against fhd `:486-524`: sizes 27/43, width 342, base 5).
- `Presets/V2.lua:1-80` (layouts copied, party dispel-key copy `:51-58`, revision `:28`).
- `Presets.lua:7-20` (fragment fields, `intoExisting`), `:150-160` (validation), `:460-535` (`writeFragment`, `intoExisting`, `replace`, `Core.WriteOver`), `Core.lua:265-283`.
- `PitBull4/Modules/Aura/Layout.lua:1-502` (whole); `git show cfb5d3ef:…/Layout.lua:455-490` (managed rule before Step 72).
- `PitBull4/Modules/Aura/Update.lua` (read whole in Step 72 fix; re-read `:1-60`, `:400-430`, `:535-745`, `:845-905`, `:944-1013`), `Forever.lua` (whole in Step 72 fix; ring section and `update_native` re-read).
- `ForeverUnitFrames/Elements/WeaponEnchants.lua:1-224` (whole), `AuraContainers.lua:140-180`, `:340-445`; `Hekili/Engine/Schema/Spec/Auras.lua:15-35` (comment only; Hekili not changed).
- `tests/layoutv2/run.py:85-112`, `:365-440`, `:556-605`, `:701-784` (grep); `tests/pitbull4runtime/run.py` (whole in Step 72 fix); `tests/core/run.py:555-565`, `:1115-1150`.
- Musca: `References/forever-addons/MuscaAuras/SOURCE.txt` (whole); `extract.py:180-195`, `:505-535` (SOURCE parsing: last value wins → the 1.22.0 section); both ZIPs compared in Python (743 = 743 files, none added/removed, 78 changed; `soundsMuted` lines equal in RegionPrototype.lua, BlizzardAuraDisplaySounds.lua, OptionsFrame.lua, WeakAuras.lua; `## SavedVariables: WeakAurasSaved` in both; saved-variable init block 1.21.0 `WeakAuras.lua:1825-1862` → 1.22.0 `:1841-1884`, same first-load fields, new `classicDesign` read only); `Defaults/WeakAuras.lua:1-27`; `Registry.lua:2315-2410` (grep).
- Docs: `install/설치안내.md:9`, `:66`; `data/feature-map.md:47`, `:51`; check list `phase27-game-check.md:166-182`; `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` (mine, Step 76); `survey-78-auras.md:30-60`, `:100-115`; `tests/composition/run.py:1-20`; `Composition.lua:331-341`.

## Impact map (before change)

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| **a** `Presets/{fhd,qhd,uhd}.lua` aura loop `:495-523` (buff `my_size`, offsets, block heights) | ★ same value | read | fix | own buffs = own-debuff size (32/43/64) in own rows; stacked offsets recomputed incl. a weapon row on "보통" |
| **a** `Layout.lua` `GetManagedLayoutDB` `:468-485` | ★ callee | read | fix | rows already handle `my_size ≠ size`; add the weapon row for the buff block when `enabled_weapons` on the player; minor: buffs-first branch back to `buff.offset_y` |
| **a** `Forever.lua` `update_native` buff group `:179-222` (forceNewLine / layoutIndex) | ★ callee | read | check only | own buffs first, others start a new row when sizes differ — matches the preset rows |
| **a** `V2.lua` revision `:28` (9 → 10) + catch-up (`Presets.lua`) | ★ producer | read | fix | existing setups follow once (V2 copies 보통/대상 Aura layouts whole) |
| **a** `tests/layoutv2/run.py` `:559` (보통 = 대상 except layout), `:577`, `:589`, `:598` (revision 9), screen-map overlap pins | ★ locking tests | read | fix | new sizes, `enabled_weapons` only on 보통, revision 10, overlaps re-pinned if they change |
| **b** `Update.lua` `UpdateWeaponEnchants` `:944-1013` (old `GetWeaponEnchantInfo()`) | ★ callee | read | fix | ForeverUnitFrames `WeaponEnchants.lua:6-12`: on Forever only `C_Item.GetWeaponEnchantInfo(slot)` reports them (old API "none", checked in game by that addon) |
| **b** `Update.lua` `UpdateAuras` buff branch `:855-868` (native buffs → `clear_auras(true)`) | ★ caller | read | fix | in the restricted state draw the weapon entries with the readable controls (not aura data) |
| **b** `Forever.lua` `update_native` buff placement `:309-345` | ★ callee | read | fix | the native buff container moves up by one own-size row while weapon icons are shown (FUF `AuraContainers.lua:340-350`, `:403-412`: container moved in combat, "a plain frame") |
| **b** `Presets/*.lua` `enabled_weapons` on "보통" | ★ same value | read | fix | R258 |
| **b** HideBlizzard `aura` (hides `TemporaryEnchantFrame`) | ★ same rule | Step 72 log | check only | kept: weapons now on the player frame |
| **b** tests pitbull4runtime | ★ locking tests | read | fix (add) | weapon read via `C_Item`, weapon icons while restricted, container shift |
| **c** `Collection/AddOns/WeakAuras*` (5 folders) | ★ twin of upstream | ZIP compare | fix (copy 1.22.0) | unmodified third-party folders must equal the extract; 78 files change, none removed |
| **c** `manifest.json/md` (extract), `Registry.lua` (genregistry) | generated | tools | fix (regenerate) | version / path 1.22.0 |
| **c** `Defaults/WeakAuras.lua` (`soundsMuted`) | ★ readers | ZIP compare | check only | flag and its readers unchanged in 1.22.0 |
| **c** `tests/core/run.py:1117` cite `WeakAuras.lua:1825-1862` | ★ same value | read | fix | moved to `:1841-1884` |
| **c** `install/설치안내.md:9`, `data/feature-map.md:51` | ★ same value | git grep | fix | 1.22.0 |
| **c** `SOURCE.txt`, the 1.21.0 ZIP | record / source | — | no effect | master updated; ZIP kept |
| **c** `Claude/docs/HANDOVER_v0.1.0.md`, plan, Results | record | git grep | no effect (record) | — |
| **d** `Layout.lua:472` | ★ callee | read | fix | see a |
| **d** `V2.lua:51-58` party dispel keys | ★ producer | read | fix | separate Aura fragment with `intoExisting = {"layouts"}` → written only into an existing "데빌 파티" |
| **d** `Forever.lua` `UpdateNativeHighlight` restricted branch (not wanted → false) | ★ callee | read | fix | while the ring is active in combat return true (no second Lua border); hidden after combat |
| **d** pitbull4runtime ring case | ★ locking test | read | fix (add) | unit change out of combat while the ring is active |
| **d** `Composition.lua:334-335` | ★ callee | read | fix | non-string `GetTextureFilePath` (fileID) → `GetTexture` |
| **d** `tests/composition/parts.py` | ★ locking test | read | fix (add) | numeric file path case |
| **d** `phase27-game-check.md:179` ranges, `CLAUDE_REVIEW.md:11`, §1 (`artwork/index.md:39` "outer") | doc | read | fix | — |
| **d** `CLAUDE_REVIEW.md` §6 items 3–4 (ZIP link, non-reproducible PNG) | doc | read | check only | already listed (Step 76) |
| **d** `tests/composition/run.py:10-14` docstring | doc in test | read | fix | describes the fallback path only now |
| **d** `survey-78-auras.md:36`, `:49` | doc | read | fix | wording per the Step 78 review (ElvUI source not local — basis = the review) |
| **e** check list new section | doc | — | fix | own buffs, weapon icon in/out of combat, Musca 1.22.0 |
| `patches/PitBull4.patch` | generated | — | fix (regenerate) | Layout/Update/Forever |
| feature-map `:47`, install guide `:66` (aura sentence) | ★ same claim | read | fix | own buffs larger, weapon icons |
| check list §12 `true 7 7` revision line | ★ same value | read | check only (Decision Queue) | already stale before this step (revision 9); outside the brief's item e |

## Changes

### a. Own buffs larger (presets fhd/qhd/uhd, V2, Layout.lua)

- Presets aura loop: `buff.my_size = own` (= own debuff 32 / 43 / 64) on "보통" and "대상" (`new_row_size = true` was already set). Block heights from one helper `rows(count, side)`: buff block = own rows (14) + others' rows (14) + (on "보통") one weapon row (own + spacing); debuff block = own rows (16) + others' rows (16).
- `V2.lua`: `layoutV2Revision` 9 → 10 (the catch-up writes the V2 layout once; V2 copies the "보통"/"대상" Aura layouts whole).
- `Layout.lua GetManagedLayoutDB`: weapon row added to the buff block height when `enabled_weapons` and the frame's unit is the player (cached by that flag).

Numbers (layout offsets, px above the frame top; managed rule `above=true` uses the same base and heights):

| | fhd before → after | qhd | uhd |
|---|---|---|---|
| own buff size | 20 → 32 | 27 → 43 | 40 → 64 |
| player buff offset | 4 → 4 | 5 → 5 | 8 → 8 |
| player debuff offset | 72 → 152 | 94 → 200 | 136 → 292 |
| target debuff offset | 4 → 4 | 5 → 5 | 8 → 8 |
| target buff offset | 152 → 152 | 200 → 200 | 292 → 292 |

Before: player buff block = `ceil((2·14+2)/perRow)` rows of the small size (shared flow, no larger own buffs). The stacks get taller (worst case reserved, as for the debuff blocks); the screen-map overlap checks of `layoutv2` still pass with the player unit and its two weapon icons now included (see the test change below).

### b. Weapon enchant buffs (Update.lua, Forever.lua, presets)

- Cause (my reading): `enabled_weapons = false` on all layouts, HideBlizzard `aura` hides `TemporaryEnchantFrame`, and PitBull4 read enchants only through `GetWeaponEnchantInfo()`, which ForeverUnitFrames records as answering "none" on Forever (`WeaponEnchants.lua:6-12`: "Forever reports them only through C_Item.GetWeaponEnchantInfo(slot)… the older GetWeaponEnchantInfo() … said 'none' with Rockbiter Weapon on (checked in game)"). In combat the native buff container has no weapon enchants (they are not auras).
- `Update.lua`:
  - `read_weapon_enchants()`: `C_Item.GetWeaponEnchantInfo(0/1)` (first entry with `hasEnchant == true`: ms left, charges, id), each slot under `pcall`; falls back to `GetWeaponEnchantInfo()` when the C_Item function is absent; returns false when a read fails (secret) → `UpdateWeaponEnchants` changes nothing (icons keep their last state). Booleans normalised so an absent enchant compares as before.
  - `weapon_entries(frame, db)`: the weapon entries `update_auras` would add (player, `enabled_buffs`, `enabled_weapons`, buff filter).
  - `UpdateAuras`: sets `frame.aura_weapon_count`; while the native container draws the buffs, the weapon entries are drawn as readable controls (same `set_aura`, rule `weapon_buffs`, own size) instead of clearing all buff controls. Weapon reads use no aura data, so they work while restricted (ForeverUnitFrames `WeaponEnchants.lua:16-17`: "Nothing here is protected, so it all works in combat"; Hekili `Auras.lua:25` reads `C_Item.GetWeaponEnchantInfo` "in combat too").
- `Forever.lua update_native` (buffs): with weapon icons shown the container anchor moves one own-size row (my_size + row_spacing) along the growth direction; the weapon count is part of the reconfigure check. Moving the container in combat follows ForeverUnitFrames `AuraContainers.lua:403-412` ("combat included (the container is a plain frame)") and the existing native buff path (configured while restricted).
- Presets: `enabled_weapons = (layout == "보통")`.

### c. Musca Auras 1.22.0

- `python -I Collection/tools/extract.py` (SOURCE.txt's later section = 1.22.0) → `Collection/upstream/MuscaAuras-1.22.0`, manifest 1.22.0. The package's hand-kept `how_to_use` is keyed by ZIP path and came back `null` (`how_to_use_filled=20`); I copied the HEAD value into the new entry and reran extract (`=21`).
- `Collection/AddOns/WeakAuras*` (5 folders): 743 files compared with the 1.22.0 extract (same file set), 78 replaced; no file removed.
- `genregistry.py` → `Registry.lua` (5 version lines). `tests/core/run.py:1117` cite → `WeakAuras.lua:1841-1884`. Install guide `:9`, feature map `:51` → 1.22.0. The 1.21.0 ZIP and its upstream extract are kept.
- `soundsMuted`: same saved variable (`WeakAurasSaved`) and same reading lines in 1.22.0; `Defaults/WeakAuras.lua` unchanged; core suite passes.

### d. Minor items

- `Layout.lua`: buffs-first branch back to `buff.offset_y` (as at cfb5d3ef); `debuffs_first` keeps the lower offset.
- `V2.lua`: the party layout's dispel keys are a fragment of their own with `intoExisting = {"layouts"}` (Presets.lua `:9-13`, `:499-509`): written only into a profile that has "데빌 파티".
- `Forever.lua UpdateNativeHighlight`: while restricted and the ring is active, a filter/highlight change marks it stale and returns true → no second Lua border; after combat the ring hides and the readable border draws.
- `Composition.lua:334-336`: a non-string `GetTextureFilePath()` (file ID) → path from `GetTexture()`. (Line numbers below `:334` move by one.)
- `phase27-game-check.md:180-181`: "끝 픽셀 제외" for the half-open ranges.
- `CLAUDE_REVIEW.md`: one non-Onyx shown button sends the whole bar to the fallback (`:351` at 893b1999); §1 row for `artwork/index.md:39` "outer" coordinates vs the border inset in code. The ZIP link and the non-reproducible PNG were already listed (§6 items 3–4) — unchanged.
- `tests/composition/run.py:10-16` docstring: the session empties the registration table, so the cases cover the prepared-surface path.
- `survey-78-auras.md:36` ElvUI focus: buffs off by default (`Profile.lua:1642`, no focus enable — wording per the Step 78 review; the ElvUI source is not in this repo, I did not re-read it); `:49` oUF_P3lim target: "둘 다 프레임에 붙음, 다른 쪽".

### e. Check list §20 (new): own buffs larger, weapon icon out of / in combat (first game check), Musca 1.22.0 (version, sounds off kept, `/wa design`).

### Tests added / changed

- `layoutv2`: `enabled_weapons` (보통 True, 대상 False); own-buff size and `new_row_size` on both layouts and all presets; offsets = base + rows formula (player incl. weapon row); revision 10; the icon/band maps now use the frame's real unit and two weapon icons on the player (Lua path) / `aura_weapon_count = 2` (native path); nearest-block check allows the player's weapon row; a profile without "데빌 파티" gets none after the V2 request (with HEAD's V2.lua this check fails: `['대상', …, '데빌 파티', …]`).
- `pitbull4runtime`: `aura_weapon_enchants_on_the_player_frame` (C_Item read, own size, restricted: icon kept and buff container `y = 0 + 24 + 1`, unreadable read keeps the icon, enchant gone → no icon and container back, off-hand with charges, weapons off, old API fallback); ring case: unit change out of combat, filter changed in combat with a readable debuff → ring only, then readable border after combat. Against HEAD's three Aura files: weapon case fails (`attempt to call global 'GetWeaponEnchantInfo'`), ring case fails (`filter changed in combat: ring only … got (True, ('…HighlightThinBorder'…`).
- `composition/parts.py`: file-ID `GetTextureFilePath` case.

## Commands (deciding lines; raw in `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s72f.dGxm/`, files `s79*`, `g79_*`)

| Command | Deciding line |
|---|---|
| `python -I Collection/tools/extract.py` (twice, see c) | rc=0 · `MuscaAuras extracted 743 files -> Collection/upstream/MuscaAuras-1.22.0` · final `how_to_use_filled=21 errors=0` |
| `python -I Collection/tools/genregistry.py` / `--check` | rc=0 `wrote … Registry.lua (55873 bytes …)` / rc=0 `up to date (55873 bytes)` |
| `python -X utf8 Collection/tools/luacheck.py` Presets fhd/qhd/uhd/V2, Aura Layout/Update/Forever, Composition.lua | rc=0 `checked=8 failed=0` |
| `python -X utf8 <scratch>/wrap/patches_run.py <wt> <wt> regenerate --package PitBull4` | rc=0 `wrote Collection/patches/PitBull4.patch (345540 bytes)` |
| `… verify` (all) | rc=0 `verify patches=8 unmodified=25 failures=0` · `OK unmodified WeakAuras … WeakAurasTemplates MuscaAuras` |
| `python -X utf8 Collection/tests/layoutv2/run.py` | rc=0 · 46 PASS |
| `… pitbull4runtime/run.py` | rc=0 `cases=22 passed=22 failed=0` |
| `… pitbull4/run.py` (upstream now extracted here, no wrapper) | rc=0 `cases=6 passed=6 failed=0` |
| `… firststart/run.py` · `… core/run.py` | rc=0 `30/30` · rc=0 `110/110` |
| `… composition/parts.py` · `… composition/run.py` | rc=0 `17/17` · rc=0 `8/8` |
| `<s76 scratch>/wrap/build_plan.py <wt> <wt> --variant pitbull4 --dry-run --out-dir <scratch>/out79` | rc=0 · `patch-verify rc=0 lines=34 fail-lines=0` · `dry-run folders=30 files=3460` |
| same `--variant fuf` | rc=0 · `fail-lines=0` · `dry-run folders=32 files=3404` · no ZIP written |
| `<scratch>/wrap/old_check79.py` (new pitbull4runtime cases against HEAD's Aura files) | both FAIL as listed above |
| layoutv2 with HEAD's V2.lua (revision 10) swapped in, then my V2.lua copied back (`cmp` equal) | rc=1 at the party-layout check |

`git status`: the files under Changes, 78 files under `Collection/AddOns/WeakAuras*`, `Collection/manifest.json/md` (now a real content change for Musca 1.22.0, not only the line-ending flag), this log.

## Decision Queue

1. Taller stacks (worst case reserved): player debuffs start 152/200/292 px above the frame (was 72/94/136). No new overlap in the screen-map test; seen in game in §20.
2. Weapon enchants in combat rest on other addons' records for this client (ForeverUnitFrames checked the old API in game; `C_Item` readable in combat per that addon and Hekili) — first game check §20.
3. While restricted, a weapon enchant change moves the native buff container (one row) in combat; ForeverUnitFrames does the same, PitBull4's buff path already configures in combat.
4. Check list §12 still says `true 7 7` for the revision line (now `true 10 10`); not changed here.
5. `survey-78-auras.md:36` wording follows the Step 78 review's ElvUI citation; not re-read here (source not local).

## Addendum R259 (order by reaction) and Addendum R260 (sizes, actual rows)

Order: master messages (R259: friendly → buffs nearest, own buffs large; hostile → debuffs nearest, own debuffs large; player friendly; party friendly, keep sizes unless it fits; restricted-state switching; revision 11; §12 line. R260: friendly → outer debuffs all large; hostile → outer buffs all large; outer block on the rows the inner block actually uses; find a native path that stacks by real size). R259 was built first and then reshaped by R260 before any gate run; the result below is the R260 shape.

### Read

- `ForeverUnitFrames/Elements/Auras.lua:15-60`, `:98-120` (`AnchorRegion`: `"OTHER"` — one group's container anchored to the other group's container, `live` → `frame.auraContainers[other].container`); `WeaponEnchants.lua:103-106`, `:129-137` (icons and containers hanging from a container; an empty container is 1 px); `AuraContainers.lua:340-445` (re-read: `Relead` in combat: `setPart` = `SetAuraGroupFilterString/MaxFrameCount/Layout/CandidateFilters/Enabled`, `SetFlowLayoutMaximumLineSize`, `ClearAllPoints`, `SetPoint` — "combat included (the container is a plain frame)").
- `Forever.lua:1-4` (header: never read back live aura data, visible button count, positions), `:138-140` (existing children may reject styling in combat), `update_group` / `update_native` (whole again); `Layout.lua:398-520`; `Utils.lua:95-107` (`SafeBoolean`).
- Blizzard's own target aura container (`TargetFrameAuraContainer` friendly check) is not in this repo — 근거 미발견 here; I used `UnitIsFriend("player", unit)` through `SafeBoolean`, the call PitBull4's aura code already uses (`Update.lua` `is_friend`, `Forever.lua update_group`), matching the Classic comment quoted in `survey-78-auras.md:70`.

### Impact map

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| `Layout.lua GetManagedLayoutDB` (order, sizes, offsets, cache key) | ★ callee | read | fix | `order = "by_reaction"`; inner/outer sizes; second offset from shown counts |
| `Layout.lua` new `StacksByShownAuras` | ★ new callee | — | fix | Update.lua counts only for such frames |
| `Update.lua UpdateAuras` + `count_kind` / `count_shown_auras` | ★ producer | read | fix | shown counts (readable state), kept when an entry is secret |
| `Forever.lua update_group` / `update_native` / `UpdateNativeBuffs` | ★ callee | read | fix | fixed-size groups (`others_large`), outer container hanging from the inner one, inner placed first |
| `Presets/{fhd,qhd,uhd}.lua` aura loop | ★ same value | read | fix | both blocks store the large size (the rule picks); offsets unchanged |
| `Presets/V2.lua` `dfAuraGeometry` (플레이어, 대상, 주시 대상 `order = "by_reaction"`), revision 10 → 11 | ★ producer | read | fix | R259 order supersedes R246 `debuffs_first` (still supported by the rule) |
| party layout "데빌 파티" | ★ same rule | read | check only (decision 3) | blocks side by side under the frame, both touching it |
| `tests/layoutv2/run.py` (order asserts, sizes, revision, band maps, pins) | ★ locking tests | read | fix | reaction both ways, holder-aware band map |
| `tests/pitbull4runtime/run.py` | ★ locking tests | read | fix (add) | reaction in combat, rows shown, counts |
| check list §20, §12 line; install guide `:66`; feature map `:47` | ★ readers / same claim | read | fix | — |
| `patches/PitBull4.patch` | generated | — | fix (regenerate) | — |

### What is built (all mine)

- **Order and sizes** (`Layout.lua`): `by_reaction` on player, target, focus. Friendly (`UnitIsFriend`, unreadable → last answer, first default hostile) → buff block nearest the frame; else debuff block nearest. Inner block: own large (`my_size`), others at `size`. Outer block: all large (`cfg.size = my_size`). Native groups get `large_size`, `small_size`, `inner`.
- **Actual rows, out of combat** (readable): `Update.lua` counts own/others for both kinds (`GetAccessibleAuraDataByIndex`; weapons count as own buffs; buffs capped as a whole like the readable list, debuffs per native group) into `frame.aura_counts`; the managed rule puts the outer block right above the rows those counts take (no counts → worst case as before). A secret entry → counts kept.
- **Actual rows, in combat** (both kinds native, nothing read): the outer container hangs from the inner container (`SetPoint` to its top edge, gap `max(2, row_spacing)`); the client sizes the inner container to the rows it shows. Basis: ForeverUnitFrames `Auras.lua:112-117` anchors one aura container to the other ("Two groups hanging from each other"), `WeaponEnchants.lua:131-137` describes a container's rows moving what hangs from it. Inner is placed before outer (`UpdateNativeBuffs` updates the debuff container first when buffs are outer), so the two are never anchored to each other at once.
- **Reaction change in combat**: no button is resized — each container keeps `mine` (large), `others` (normal) and `others_large` (large) groups and switches `others` ↔ `others_large` with `SetAuraGroupEnabled`; anchors swap with `ClearAllPoints`/`SetPoint`. These are the calls ForeverUnitFrames makes in combat (`setPart`, `Relead`). The friend/enemy icon-border restyle on a reaction change was already there (`style_signature` includes `friendly`, `pcall`, retried).
- What the user sees (expected, not seen in game): out of combat the outer block sits on the inner block's rows and moves as auras come and go; in combat the client keeps that stacking; a target switching reaction in combat swaps order and sizes at once. If the client refused the in-combat anchor change, the earlier order would stay until the next update after combat (the update after combat re-places everything).

### Numbers (uhd; fhd/qhd scale the same)

| | before (Step 79) | after |
|---|---|---|
| player buffs (inner) | own 64, others 40 | same |
| player debuffs (outer) | own 64, others 40 | all 64 |
| friendly target | debuffs first | buffs first (inner own 64 / others 40), debuffs all 64 |
| hostile target | debuffs first, buffs own 64 / others 40 | debuffs first (own 64 / others 40), buffs all 64 |
| focus (corrected in Fix round 1) | buffs first, one size 24 | order by reaction only, one size 24 (pet layout, R182) |
| outer block offset | worst-case reserve (292) | rows shown + 2 (worst case only without counts) |

### Tests

- `pitbull4runtime` (new): `aura_reaction_layout_in_combat` (hostile: debuffs at the frame, buffs hang from the debuff container, gap 2, shown groups `mine=24 others=20` / `mine=24 others_large=24`; friendly the other way; button sizes equal before/after; back to hostile; unreadable reaction keeps the last; out of combat the debuff container is at the frame), `aura_reaction_outer_block_on_shown_rows` (worst 50, none 4, 14+1 shown 75; hostile buffs above shown debuff rows), `aura_shown_counts_from_readable_auras` (`0,0,1,2`; secret keeps it). All three fail against HEAD's Aura files (old_check260: `got ('frame', 'frame')`, `got (50, 50, 50)`, `attempt to index field 'aura_counts'`).
- `layoutv2`: by_reaction on all three; stored sizes (both blocks large); revision 11; Lua and native band maps run target and focus friendly and hostile (player friendly), with a holder-aware band helper (`container_bands`) and switched-off groups skipped; friendly target nearest-block check; Grid2 pins add the friendly target bands (same column).

### Commands (raw `…/s72f.dGxm/h_*`, `r259_*`, `r260_*`)

| Command | Deciding line |
|---|---|
| `python -X utf8 Collection/tools/luacheck.py` (8 files) | rc=0 `checked=8 failed=0` |
| `<scratch>/wrap/patches_run.py <wt> <wt> regenerate --package PitBull4` | rc=0 `wrote Collection/patches/PitBull4.patch (353102 bytes)` |
| `… verify` | rc=0 `verify patches=8 unmodified=25 failures=0` |
| `layoutv2` · `pitbull4runtime` · `pitbull4` · `firststart` · `core` | rc=0 · 46 PASS · `25/25` · `6/6` · `30/30` · `110/110` |
| `composition/parts.py` · `composition/run.py` | `17/17` · `8/8` |
| `genregistry.py --check` | `up to date (55873 bytes)` |
| build dry-run pitbull4 / fuf (s76 wrapper, upstream here) | rc=0 · `fail-lines=0` · `folders=30 files=3460` / `folders=32 files=3404` · no ZIP |
| `<scratch>/wrap/old_check260.py` | three FAIL on HEAD files as above |

### Decision Queue (addenda)

1. In-combat stacking and reaction switching rest on ForeverUnitFrames' container code and comments (tier: estimate) — §20 "오라 자리(전투 중)".
2. Reaction source = `UnitIsFriend` (PitBull4's own call); Blizzard's exact check for its target container is not in this repo.
3. Party layout left as it is: its buffs and debuffs sit side by side under the frame, both touching it, at one size (24) in the 54 px gap between party frames; stacking them would need a taller gap. Say if party should change.
4. Debuff counts out of combat assume the native per-group caps; a debuff filter (Lua path, total cap) would count slightly differently (not used by the presets).

## Fix round 1 (review `audit_log-79.md`: C0 · M1 · m2; master triage `TRIAGE_phase27.md:182-192`)

Read: `audit_log-79.md:1-60` (whole), `TRIAGE_phase27.md:182-192`; `Layout.lua:445-460`, `Update.lua:870-940`, `Forever.lua:185-195`, `:305-320`; check list §20 `:186-189`; `data/feature-map.md:47`; `install/설치안내.md:66`; this log's R259/R260 numbers table.

Decisions taken from the triage (master): M1 → focus keeps its pet-size layout (R182), only the friend/enemy order applies; docs say so. m1, m2 → fix.

### Impact map

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| focus layout "주시" (`Presets/*.lua` copy of "데빌 파티", 24/24) + rule `order = "by_reaction"` (`V2.lua`) | ★ same rule | read | check only | R182 kept: with 24/24 the rule changes only the order (inner/outer groups same size) — no code change |
| check list §20 `:187-188`, `feature-map.md:47`, `설치안내.md:66` | ★ same claim | read | fix | focus = order only, pet size |
| this log, R259/R260 numbers table (focus rows) | own record of this step | read | fix (marked) | master asked; the rows now say target only, focus listed separately |
| `Update.lua` native-buff branch leftover delete (`:930-932`) | ★ callee | read | fix | reset `cooldown.noCooldownCount` like `clear_auras` (`:880-882`) |
| `Update.lua:794` (`update_auras` leftover delete) | ★ same pattern | grep | check only | upstream code, unchanged before this step; outside the finding |
| `Layout.lua:451` reaction unit | ★ callee | read | fix | `frame.best_unit or frame.unit` like `Forever.lua:191`, `:314` |
| `Update.lua count_shown_auras` (`frame.unit`) | ★ same value | read | check only | counts follow the readable list, which reads `frame.unit` (`update_auras`, `HighlightFilterIterator`); not the reaction |
| tests `pitbull4runtime` reaction cases (FRAME.unit = best_unit = "target") | ★ locking tests | read | check only | same unit on both fields; rerun |
| `patches/PitBull4.patch` | generated | — | fix (regenerate) | — |

### Changes

- `Update.lua` native-buff branch: leftover controls get `cooldown.noCooldownCount = nil` before `Delete()` (as `clear_auras`).
- `Layout.lua` by_reaction: reaction unit = `frame.best_unit or frame.unit` (the unit `Forever.lua` uses for the containers and the icon borders).
- Focus: no code change — its layout "주시" stays the pet/party size (fhd 14 · qhd 18 · uhd 24, own = others, `Presets/*.lua partyAura`), so `by_reaction` only switches the order. Check list §20 `:187`, `feature-map.md:47`, `설치안내.md:66` now say focus = order only at pet size; this log's numbers table marks the corrected focus row.
- `patches/PitBull4.patch` regenerated.

### Commands (raw `…/s72f.dGxm/f1_*`)

| Command | Deciding line |
|---|---|
| `python -X utf8 Collection/tools/luacheck.py` Aura Layout/Update/Forever | rc=0 `checked=3 failed=0` |
| `<scratch>/wrap/patches_run.py <wt> <wt> regenerate --package PitBull4` / `verify` | rc=0 `wrote … (353250 bytes)` / rc=0 `verify patches=8 unmodified=25 failures=0` |
| `layoutv2` · `pitbull4runtime` · `pitbull4` | rc=0 · 46 PASS · `25/25` · `6/6` |
| build dry-run pitbull4 / fuf (s76 wrapper) | rc=0 · `fail-lines=0` · `folders=30 files=3460` / `folders=32 files=3404` · no ZIP |

Decision Queue (fix round): the user may still want own/all-large sizes on the focus frame (R259/R260 wording) instead of R182's one size — final report.

## Fix round 2 (re-check minor items, user R258 「경미 해결」)

Read: `Update.lua:440-480` (`count_kind`, `count_shown_auras`), `:1000-1130` (`read_weapon_slot`, `read_weapon_enchants`, `UpdateWeaponEnchants`), `:46-50`, `:121-137` (`my_units`, `is_aura_mine`), `:359-418` (`set_weapon_entry`), `:604-635` (`set_aura` cooldown/text only when duration > 0); `Forever.lua:204` (native group filter `HELPFUL|PLAYER` / `HARMFUL|PLAYER`); ForeverUnitFrames `WeaponEnchants.lua:41-46` (`timeLeft` 0 → `expires = nil`, shown).

### Impact map

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| `UpdateWeaponEnchants` zero-time guard (`:1091-1096`) | ★ callee | read | fix | guard only for the old API; C_Item time 0 = shown with no expiry |
| same, change check (`mh ~= old_mh`, `nil` vs `false`) | ★ callee | read | fix | booleans normalised after the guard → no per-tick rebuild |
| `read_weapon_enchants` return list | ★ callee | read | fix | adds which API answered |
| `set_weapon_entry` (`ceil(time_left / 1000)`, duration, expiration) | ★ callee | read | check only | time 0 → duration 0, expiration 0 → no swipe/text (`set_aura` `:604`, `:617`) |
| `count_kind` own rule (`is_aura_mine` = player/pet/vehicle) | ★ same rule | read | fix | debuffs (native `|PLAYER` group) counted by caster = player; buffs keep `is_aura_mine` (the readable list's rule, `aura_is_mine`) |
| tests `pitbull4runtime` weapon and count cases | ★ locking tests | read | fix (add) | time-0 enchant shown and stable; pet-cast debuff counted as others |
| `patches/PitBull4.patch` | generated | — | fix (regenerate) | — |

### Changes

- `Update.lua read_weapon_enchants`: also returns whether the older `GetWeaponEnchantInfo()` answered.
- `Update.lua UpdateWeaponEnchants`: the zero-time guard applies only to the older function; `mh`/`oh` become booleans after the guard (an absent enchant equals the cached `false` → no rebuild every tick); a C_Item enchant with 0 ms left is shown with expiration 0 (duration 0 → no swipe, no time text in `set_aura`).
- `Update.lua count_kind`: takes the own rule; buffs keep `is_aura_mine` (the readable list's rule), debuffs use the new `is_cast_by_player` (source = player), the rule of the native `|PLAYER` group.
- Tests (`pitbull4runtime`): `aura_weapon_enchant_without_expiry_is_stable` (C_Item time 0 → shown [16], duration/expiration 0, 10 later ticks → 0 rebuilds; old API time 0 → still none, 0 rebuilds), `aura_shown_counts_use_the_native_own_rule` (player + pet debuff → `0,0,1,1`).
- `patches/PitBull4.patch` regenerated.

### Commands (raw `…/s72f.dGxm/f2_*`)

| Command | Deciding line |
|---|---|
| `python -X utf8 Collection/tools/luacheck.py` Aura Update/Layout/Forever | rc=0 `checked=3 failed=0` |
| `<scratch>/wrap/patches_run.py <wt> <wt> regenerate --package PitBull4` / `verify` | rc=0 `wrote … (355334 bytes)` / rc=0 `verify patches=8 unmodified=25 failures=0` |
| `pitbull4runtime` · `pitbull4` · `layoutv2` | rc=0 `27/27` · `6/6` · 46 PASS |
| build dry-run pitbull4 / fuf (s76 wrapper) | rc=0 · `fail-lines=0` · `folders=30 files=3460` / `folders=32 files=3404` · no ZIP |

Not done: a run of the two new cases against the pre-round code (that version is not kept apart; the failing behaviours follow from the old lines quoted in the order — time 0 → `mh = nil`, `nil ~= false` each tick).

## Fix round 3 (re-check 2: no-expiry entry keeps a cached duration)

Read: `Update.lua:359-418` (`set_weapon_entry`, duration cache `weapon_durations` by name), `:1080-1135` (change check), `:604-635` (`set_aura`: swipe when duration > 0 and expiration > 0; cooldown text when duration > 0).

### Impact map

| Place | Type | How found | Impact | Reason |
|---|---|---|---|---|
| `set_weapon_entry` duration cache (`:388-393`) | ★ callee | read | fix | no expiry (0 ms) → duration 0 and the cached duration for that name dropped |
| `UpdateWeaponEnchants` change check | ★ callee | read (while fixing) | fix | timed → 0 ms was not seen as a change (same flag and count; the expiration check only looks for a later time), so the entry kept its old expiration — the switch between timed and no expiry now counts as a change (found by me in the same lines, not in the re-check) |
| `set_aura` cooldown / text | ★ reader | read | check only | duration 0 → neither |
| test `aura_weapon_enchant_without_expiry_is_stable` | ★ locking test | read | fix (add step) | timed → 0 ms |
| `patches/PitBull4.patch` | generated | — | fix (regenerate) | — |

### Changes

- `Update.lua set_weapon_entry`: 0 ms left → `duration = 0` and `weapon_durations[name] = nil` (a later timed enchant starts from its own time).
- `Update.lua UpdateWeaponEnchants`: a switch between timed and no expiry (expiration 0 on one side only) counts as a change, for main and off hand.
- Test step in `aura_weapon_enchant_without_expiry_is_stable`: timed (duration > 0) → 0 ms (duration 0, expiration 0) → timed 600 s (duration 600). Without the cache change (scratch copy `…/pre3`) the step fails: `expected (0, 0), got (1800, 0)`.
- `patches/PitBull4.patch` regenerated.

### Commands (raw `…/s72f.dGxm/f3_*`)

| Command | Deciding line |
|---|---|
| `python -X utf8 Collection/tools/luacheck.py Collection/AddOns/PitBull4/Modules/Aura/Update.lua` | rc=0 `checked=1 failed=0` |
| `python -X utf8 Collection/tests/pitbull4runtime/run.py` | rc=0 `cases=27 passed=27 failed=0` |
| `<scratch>/wrap/pre3_check.py` | `without the cache fix: FAIL timed -> 0 ms …` |
| `<scratch>/wrap/patches_run.py <wt> <wt> regenerate --package PitBull4` / `verify` | rc=0 `wrote Collection/patches/PitBull4.patch (356993 bytes)` / rc=0 `verify patches=8 unmodified=25 failures=0` |
| build dry-run pitbull4 / fuf (s76 wrapper) | rc=0 · `fail-lines=0` · `folders=30 files=3460` / `folders=32 files=3404` · no ZIP |

## Install 03:3x (HEAD f865225e into the game, installed 2026-11-27 03:35:52 +0900)

Order: master message. Game closed (`tasklist`: no Wow.exe; the installer checks again before backup and before copying). The game was not launched. Same tools as the Step 72-fix install (`work_log-72fix.md` "Install 21:2x"): stage builder copy `<scratch>/wrap/stage_build.py`, `Collection/tools/install_local.ps1` (read whole then), read-only checkers `inventory.py`, `post_check.py`, new `wtf_hash.py`.

| Command | Deciding line |
|---|---|
| `python -X utf8 <scratch>/wrap/stage_build.py <worktree> D:/Projects/Project_WF/_local_only` | rc=0 · `stage=…\claude-p27-stage-f57a3b4f commit=f865225e clean=True version=0.1.5 variant=pitbull4 folders=30 files=3457 bytes=405271085 excluded=104 verified=True` · no Hekili folder |
| `<scratch>/wrap/inventory.py <stage>/receipt.json <scratch>/j_inv_before.json` | `folders=38` · outside the package the same 8 folders (`!BugGrabber` 4 … `Details_Vanguard` 22 entries) · `AddOns.BeforeDevilForever015-3434ca83` 1452 entries |
| `<scratch>/wrap/wtf_hash.py` (before) | `WTF files=109 digest=7a1f42e0b9c9d609` |
| `pwsh -NoProfile -File <wt>\Collection\tools\install_local.ps1 -StagedAddOns …\claude-p27-stage-f57a3b4f\AddOns -BackupRoot …\claude-p27-backup-09c1b7aa -DryRun` | rc=0 · staged 30 folders 3457 files commit f865225e · left alone the 8 folders · backup plan AddOns 4086 entries / 3579 files, WTF 117 / 109 · 30 mirror steps · robocopy /L Newer 3457, New 0, `*EXTRA` 0 · backup folder not created |
| same without `-DryRun` | rc=0 · `backup inventories equal the game folders` · `installed 30 folders, 3457 files; installation.json in …\claude-p27-backup-09c1b7aa` |
| `<scratch>/wrap/post_check.py <stage> <backup> <scratch>/j_inv_before.json` | `receipt == stage: True 3457` · `game package folders == stage: True 3457` · `backup AddOns == pre-install inventory: True 4086` · `folder list unchanged: True 38` · the 8 outside folders True each · `untouched AddOns.BeforeDevilForever015-3434ca83: True` · `installation.json: f865225e pitbull4 3457 3579` |
| WeakAuras folders, game vs stage (sha256 per file) | `WeakAuras True 564` · `WeakAurasArchive True 1` · `WeakAurasModelPaths True 2` · `WeakAurasOptions True 158` · `WeakAurasTemplates True 17` · game `WeakAuras.toc` `## Version: 1.22.0` |
| `<scratch>/wrap/wtf_hash.py` (after) | `WTF files=109 digest=7a1f42e0b9c9d609` — equal to before (WTF not written) |

Raw: `…/s72f.dGxm/j_*`. Check list line 9 now names commit f865225e, stage `claude-p27-stage-f57a3b4f`, backup `claude-p27-backup-09c1b7aa`. Restore (game closed): `robocopy "D:\Projects\Project_WF\_local_only\claude-p27-backup-09c1b7aa\AddOns" "C:\Program Files (x86)\World of Warcraft\_forever_\Interface\AddOns" /MIR /COPY:DAT`, the same for `WTF`. Old stage/backup folders left in place.
