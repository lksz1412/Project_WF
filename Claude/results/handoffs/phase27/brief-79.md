# Brief — Step 79 work A (code): R258 fixes

Work tree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557` (HEAD 4f1d8dba + uncommitted master records). Game folder = installed 30060196 at 21:38 (backup a9d11069). Do not install in this order — the master asks for install after review.

## User request R258 (quoted)
"3.내가건 버프도 크게" · "무기 버프가 왜 무기버프로 안보이냐? 문제있는거 아니냐? 바닐라에서는 버프로 뜨는데 왜 뭐가 문제라 안뜨는건데?" · "신버전 따라가" · "경미 해결."

## Items
a. **Own buffs larger.** Layouts "보통" (player) and "대상" (target) in `Collection/AddOns/!DevilForever_Core/Presets/{fhd,qhd,uhd}.lua`: buffs cast by me drawn larger, same ratio as own debuffs (uhd 64 vs 40; fhd/qhd scaled as the own-debuff value is), in their own rows (`new_row_size`). Recompute the stacked offsets (target: buff block above the debuff block; player: debuff block above the buff block) and the managed-rule heights in `PitBull4/Modules/Aura/Layout.lua` `GetManagedLayoutDB` if it assumes `my_size == size` for buffs. Check the screen map in `Collection/tests/layoutv2/run.py` for new overlaps (Grid2, quest tracker, Details, target-pet chain). Revision bump so existing setups follow once.
b. **Weapon enchant buffs.** Why they show nowhere now: HideBlizzard `aura` (`Presets/*.lua` `HideBlizzard = {global={aura=true}}`) hides the game's `TemporaryEnchantFrame`, and layouts set `enabled_weapons=false`. Make weapon enchants (poison, oil, shaman imbue) show as buffs on the player frame: `enabled_weapons=true` on "보통". Read `PitBull4/Modules/Aura/Forever.lua` buff path: out of combat the readable path shows weapons (comment near `UpdateNativeBuffs`); in combat the native container is used — find whether weapon enchants appear there (Blizzard native aura data has no weapon enchants; GetWeaponEnchantInfo is not secret?). If they would vanish in combat, keep them shown (e.g. weapon icons drawn by the readable path also while restricted, if GetWeaponEnchantInfo is readable then — show the code evidence) or record exactly what the user will see. Size = buff size (weapon is "mine").
c. **Musca Auras 1.22.0.** The master downloaded `References/forever-addons/MuscaAuras/Musca-Auras-v1.22.0.zip` (SHA256 9800f624…; SOURCE.txt updated). Switch the collection from 1.21.0 to 1.22.0 everywhere the version/ZIP is named (extract config / manifest / registry / docs / check list / release catalog if any — grep `1.21.0`, `Musca-Auras-v1.21`). Keep the 1.21.0 ZIP file (do not delete). Sounds-off default (`WeakAurasSaved.soundsMuted`, first install only) must still apply — check the saved-variable name is unchanged in 1.22.0. Run `extract.py` (local ZIPs only, as you confirmed), `genregistry --check`, `patches.py verify`.
d. **Minor items — code and doc ones** (theme-art and Codex-brief minors go to the writer, not you):
   - Step 72: `Layout.lua:472` default buffs-first branch now uses min(buff, debuff offset) — restore old behaviour for that branch; catch-up writes a "데빌 파티" Aura layout holding only dispel keys into a profile without one — write it only when the layout exists or write the full layout; filter/highlight changed during combat leaves the native ring until combat ends and a possible second Lua border — avoid the second border (hide Lua border while the ring is active); test gaps (stand-in `!H`, no unit change while ring active) — add the unit-change case.
   - Step 76: `Composition.lua:334-335` `GetTextureFilePath` returning a fileID skips `GetTexture` — accept a numeric fileID of the Onyx Normal texture or fall back to `GetTexture` when the path is not a string; `phase27-game-check.md:179` closed ranges → write half-open or say "끝 픽셀 제외"; `CLAUDE_REVIEW.md:11` say a single non-Onyx shown button sends the whole bar to the fallback; `CLAUDE_REVIEW.md` §1 add `artwork/index.md:39` "outer" wording to the stale list.
   - Step 73: `Collection/tests/composition/run.py:10-14` docstring now covers only the fallback path — fix the docstring; `final-runtime/index.md:3` ZIP link and the non-reproducible `horde_chat3_before_after.png` — note both in `CLAUDE_REVIEW.md` (Codex files are not edited).
   - Step 78: `Claude/results/handoffs/phase27/survey-78-auras.md:49` oUF_P3lim target row — "both attached" wording like the PitBull4/SpartanUI rows; ElvUI focus row — buffs off by default (`elv_profile.lua:1642` default, no focus buff enable).
e. Check list (`Collection/codex-briefs/phase27-game-check.md`): items for own buffs larger, weapon enchant icon on the player frame (in and out of combat), Musca 1.22.0.

## Before changing
Impact map in the work log for every item (all presets, V2 revision/catch-up, tests, docs, release catalog).

## Gates
layoutv2 · pitbull4runtime · pitbull4 (wrapper as before) · firststart · core · composition (parts.py, run.py) suites; luacheck on changed Lua; patches regenerate+verify; extract + genregistry --check; build dry-run both variants. New tests: own-buff size on both layouts and presets, weapons enabled on "보통", weapon path in restricted state (whatever you implement), unit change while ring active.

## Work log
New file `Claude/results/handoffs/phase27/iter_5/work_log-79.md`: read ranges, impact map, before/after numbers, commands + deciding lines, Decision Queue.

## Boundaries
Same work A as Steps 76/72-fix. No commit, no deletes, no game folder, Hekili untouched, Codex files (`References/codex-appearance/28-devil-structure/{index.md,artwork/,final-runtime/,tools/}`) not edited, `Collection/codex-briefs/appearance-29-theme-decoration.md` not yours (writer). Do not stage `Collection/manifest.*` line-ending noise.
