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
