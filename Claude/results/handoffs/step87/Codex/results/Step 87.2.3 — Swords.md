# R399 · Sword ornaments · 2026-12-20T21:40:34.7190664+09:00
[Phase 87.2-rev 착수 — 마스터 플랜 재독]
## Work
Compared the supplied whole and divided sword art, original inputs, earlier repaired strip and renderer. Preserved the five previous files in iter_4/before.zip with byte comparison. The new renderer uses hand-specified curves for both tips, a circular cutout, steel scrollwork, gold and red mount, with separate light responses.
## Evidence and decisions
Read SOURCE.md 1–26, both sword illustrations in full, brief 1–29, spec 1–821, master plan 1–133, phase plan 1–15, previous renderer 1–382 and previous notes 1–11. Compared full inputs and outputs and enlarged all ends. All prior left/right alpha masks outside each post above the rail matched when reflected. In the prior UHD right shoulder 15,411 of 19,287 jointly opaque pixels still matched input exactly. Resemblance of the input blades does not prove their original source. Impact map in phase plan.
| Path | Impact | Why |
|---|---|---|
| Three strips | Revise both ends | Distinguish short upper blade and longer lower blade at every size |
| References | Visual only | No imported pixels |
| Other pixels | Preserve | Full changed extent within the two attachment areas |
## Files
Three whole PNGs, before.zip, swords.py, work log and revision records inside step87.
## Gate
Changed pixel counts FHD/QHD/UHD 3,019 / 26,116 / 73,892. Both sides show two opaque runs with one or more fully clear rows at every sampled column from 42% to 78% of each blade span. Minima 1 / 2 / 5 clear rows. No game access.
## Next
87.2.4 · Append notes and run the existing verifier.
