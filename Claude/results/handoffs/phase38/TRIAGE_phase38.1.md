# Triage — Phase 38.1

## Already decided (cumulative)
- Aggro from any mob is red for a damage dealer.
- Pets and members without a role are not possible tanks; a pet taking the target is a tank's loss.
- Partial fill between 79.9 and 80 for secret values is accepted.
- Threat is shown divided by 100. Difference hides first when space is short.
- The panel's global name and the slash command globals stay.
- A readable "not tanking" answer beats target-of-target (M2).
- A tank stance is kept as the tank role for 10 s after leaving it in combat (M3).

## Review 1 (3 rounds, one reviewer): critical 1, medium 4, minor 5

| Id | Place | Master check | Decision and reason |
|---|---|---|---|
| C1 | Diag.lua:174, 202, 206-207 | Read in the file. `a and b or c` truth-tests the secret; the call has no protection in the pass | Fix. Decide by kind, never by value; a diagnostic error must not stop the warning |
| M1 | Judge.lua:165-170 | Read in the file; returns before the any-mob rule and resets every pass | Fix. A corpse closes only the target rules; reset once per corpse |
| M2 | Reader.lua:247-250 | Read in the file | Fix. Target-of-target only when neither isTanking nor status is readable |
| M3 | Reader.lua:398, Main.lua:129 | Read in the file | Fix. 10 s grace in combat, so stance dancing is not a role change and a damage dealer's short defensive stance does not last the whole fight |
| M4 | Meter.lua:444 | Read in the file | Fix. Use a kind flag for the name |
| minor 1 | Meter.lua:448 | 79.5 shows as 80% | List |
| minor 2 | Judge.lua:189 | orange sound under a secret red | List |
| minor 3 | Reader.lua:102 | roster change empties samples | List |
| minor 4 | Judge.lua:130 | constant orange with a close off-tank | List |
| minor 5 | Judge.lua:99 | healer targeting a friend gets no 80% stage | List; the client hides target-of-target values |

## Impact map

| Place | Type | Found by | Effect | Reason |
|---|---|---|---|---|
| Diag.lua countUnit, Sample; Main.lua Pass (Diag call) | same cause | read | change | C1 |
| Reader.lua readIdentity, clearIdentity (nameSecret); Meter.lua paint | producer and reader | read | change | M4 |
| Alert.lua (dangerSecret, redFlag) | same cause | read | check | passes by mode, no nil test |
| Judge.lua Evaluate, Main.lua Reset | flow | read | change | M1 |
| Reader.HolderOf users: Judge otherHolder, judgeDamage, judgeTank, Meter collect, holderIndex | callers | read | check | M2 changes the answer they get |
| Reader.PlayerRole, Main.lua Pass, Judge Reset("role") | callers | read | change | M3 |
| tests/threatmeter/run.py | locking test | read | change | the static scan looked only at the first use |
| Twin copies | none | the addon exists once | none | — |

## Re-check 1 (same reviewer): critical 0, medium 1, minor 3

C1, M1-M4 confirmed gone.

| Id | Place | Master check | Decision and reason |
|---|---|---|---|
| N1 | Reader.lua:392-404 | Read in the file with Main.lua:125-214: the remembered time is never cleared and no pass runs between fights, so a stance left out of combat still counts as tank for up to 10 s of the next fight | Fix. The grace belongs to one fight: forget it when combat ends and on entering the world |
| minor 6 | Judge.lua:174 | the strong pulse and sound start again on the first pass of a corpse while another mob keeps red | List |
| minor 7 | Meter.lua:540 | the meter is empty for any dead target | Intended; the row missing from the first map is added below |
| minor 8 | tests/threatmeter/run.py | the secret-flow scan does not follow renamed locals | List |

### Impact map for N1

| Place | Type | Found by | Effect | Reason |
|---|---|---|---|---|
| Reader.lua derivedRole, derivedTankAt | cause | read | change | clear the remembered time |
| Main.lua PLAYER_REGEN_ENABLED, PLAYER_ENTERING_WORLD | caller | read | change | the only places where a fight ends or the world reloads |
| Main.lua PLAYER_REGEN_DISABLED, Pass role reset | flow | read | check | the first pass of a new fight must take the current form |
| Judge.lua held list | flow | read | check | already cleared by the combat reset |
| Meter.lua Draw, dead target | missing from the first map | reviewer | check | shows nothing for a corpse, as decided |
| tests/threatmeter/run.py check_stance_grace | locking test | reviewer | change | must run a real second fight |

## Re-check 2 (same reviewer, N1 only): critical 0, medium 0, minor 2

N1 confirmed gone; the new test fails on the old code. The grace belongs to one fight (decided).

| Id | Place | Decision |
|---|---|---|
| minor 9 | tests: leaving a fight by death is not run | List; same code path as combat end |
| minor 10 | Reader.lua:390 comment is true only together with the next line | List |

The visual target of the Test Plan (warning screen, 10 rounds) went to the same reviewer after this. 2026-12-22T10:21:45+09:00

## Visual review (10 rounds, same reviewer, computed compositions): critical 0, medium 2, minor 5

| Id | Place | Master check | Decision and reason |
|---|---|---|---|
| V1 | Alert.lua:8-21 | Read in the file: 5.7 % against 7 %, and a secret RED never pulses strongly | Fix. DANGER grows to 4 % only; RED gets a pale line on its inner border. A shape cue works in the faint and the secret case too |
| V2 | Alert.lua:96 | Read in the file: HIGH is above the bars | Fix. Strata BACKGROUND: the warning colours the game view and never covers a button. The bottom band may be hidden by the panel; three edges and the tint remain |
| minor 1 | Main.lua:77 | test RED ends with the strong pulse | Fix with V1: the faint phase is what Step 119 must judge. RED 5 s in test mode |
| minor 2 | strength 25 % nearly invisible, 200 % opaque | List; the user's choice |
| minor 3 | bands on the panel resemble the theme colours | Mostly gone with V2 |
| minor 4 | red edge on a mid-tone view has little brightness contrast | Covered by the pale line |
| minor 5 | hiding the interface hides the warning | List; expected of any addon frame |

### Impact map for V1 and V2

| Place | Type | Found by | Effect | Reason |
|---|---|---|---|---|
| Alert.lua constants, build, layout, settings, hideRed | cause | read | change | line, thickness, strata, caption frame |
| Main.lua testPass | caller | read | change | phase lengths |
| tests/threatmeter/run.py:1386, 1389 and the test-mode timing | locking tests | search | change | strata HIGH, share .06, 2 s phases |
| brief.md, Drawing | rule | read | changed by master | same values |
| Master plan, warning table | rule | read | check | names no thickness or strata |
| DevilForever_Appearance Appearance.lua:37, Composition.lua:191; StatusStrip.lua:297 | neighbours | search | check | panels at BACKGROUND, strip at LOW: order against the warning is for the screen check |
| Meter.lua, Options.lua strata | neighbours | search | none | own frames |

## Visual re-check (same reviewer): critical 0, medium 0, minor 5

| Id | Place | Decision |
|---|---|---|
| minor 1 | tests: combat start ended test mode in the safe phase, nothing left to clear | Restored by the master: the check runs in the DANGER phase again |
| minor 2 | the collection's panel backgrounds (level 0) lie under the warning, buttons and text above it | Screen check in Step 119; the earlier note that the panel hides the bottom band is wrong for these panels |
| minor 3 | on a bright view the pale line fades at each low of the strong pulse | List |
| minor 4 | where a frame hides the bottom band, 80 % shows as 13-26 px edges and the tint | Screen check |
| minor 5 | the line may be blurred at fractional pixel widths | Screen check |
