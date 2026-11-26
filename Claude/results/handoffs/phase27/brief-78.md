# Brief — Step 78: buff/debuff arrangement survey beyond Devil (R255)

User request (R255, quoted): "버프 디버프 배열 배치를 어떻게 하는지 데빌 말고 다른 사람들 다른 애드온 케이스 조사좀 시켜볼래?"

## Question
How do other people and other addons (not DevilUI) arrange buffs and debuffs on unit frames? For each case, per frame (player · target · focus · party/raid · pet where relevant):
1. Which block sits directly next to the frame (buffs or debuffs) and on which side (above / below / left / right); the other block's place.
2. Own (cast by me) auras larger or filtered separately? Sizes if stated.
3. Dispellable debuff highlight: frame border / glow / icon border / none; only dispellable-by-me or all types.
4. Is the game's top-right buff frame used (skinned) or hidden; where the player's own buffs go.
5. Any stated reason (author note, guide, community post).

## Cases (at least these; add widely used ones you find)
ElvUI (default profile) · Shadowed Unit Frames · Z-Perl / X-Perl · PitBull4 default · oUF layouts (oUF_Phanx, oUF_P3lim or similar) · Luxthos / other popular WeakAuras-era packs · SUI / other complete UI packs · Korean community packs other than Devil (e.g. Inven UI posts) · Blizzard default unit frames (Retail and Classic) · Grid2 / VuhDo / HealBot / Cell for party/raid dispel highlight.

## Sources and rules
- Prefer primary sources: addon defaults in code (GitHub / CurseForge source), official docs/wiki, author screenshots; then community posts. Every claim carries its URL (or repo file:line). If not found, say "근거 미발견" — no guessing.
- Report tier per claim: 확정 (source read) / 추정 / 미검증.
- Do not download or run executables. Text/code pages and images only. Downloads of archives only if needed to read a default profile, into a new scratch folder (no execution).
- You may spawn one `bada-a4-helper` (low) for mechanical web searches/fetches; you do the reading and judgement of the sources it finds (read the pages yourself before using a claim).

## Output
- `Claude/results/handoffs/phase27/survey-78-auras.md` (Korean): per-case table (frame · nearest block · other block · own larger · dispel highlight · top-right frame · source URLs · tier), then a tally (how many put buffs vs debuffs nearest for player and for target; own-size practice; dispel highlight practice), then "우리 배치와 맞춰 볼 점" — 3–5 points comparing with our current layout (player: buffs directly above, debuffs above them; target: debuffs directly above, buffs above them; own debuffs larger 64 vs 40 at 4K; dispel border on PitBull4 frames and Grid2; top-right game frame hidden). No implementation.
- Work log `Claude/results/handoffs/phase27/iter_5/work_log-78.md`: searches run, pages read (URL list), decisions.

## Boundaries
You are the A1 analyst of Phase 27 Step 78 (research only). Commit = master. Write only the two files above. Nothing else in the repo; no game folder. No false attribution — mark your own judgements. No deletes; scratch in a new folder. Another sub is installing the game build at the same time: do not touch Collection/, the game folder or other work files.
Memory norms (read first): `C:/Users/lksz1/.claude/BADA_HUB/feedback_confirmed_items_policy.md` (4-tier report), `feedback_full_file_read_required.md`.
