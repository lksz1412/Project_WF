# R401 · Upper guard · 2026-12-20T22:05:21.4213777+09:00

## Work
Saved two comparison sheets in Codex/results. The angular guard exists. Its bridge to the short blade is absent from both supplied references. Removed the extra connection and shared arc at the left end only.
## Evidence and decisions
Read SOURCE 1–26, brief 1–29, whole original and updated UHD, both references, prior halves.py 1–444, new left.py in full, phase plan and R401 impact table. Prior halves.py lines 203–207 deliberately joined the short blade. For the amber mask, replayed the prior upper and mount paths in memory with those four drawing calls in white and all other strokes black, reusing the renderer's scale and reflection. Threshold 128 of 255 gives 418 pixels within x [337,381), y [141,173). Separate arch on lines 212–220. This is stroke coverage, not the total changed area.
| Unit | Impact | Reason |
|---|---|---|
| R401-comparison.png | New proof | UHD [301,97,444,190), BFA [283,170,426,263), split sheet [225,197,368,290). Reference crops flipped horizontally for display only |
| R401-detail.png | New proof | UHD before/after plus earlier bridge mask. Background indicates transparency |
| Three strips | Changed only left | Added bridge and attached arch contradicted the two sources |
| All other art | Check only | Entire right, ring and rail unchanged from iter_6/before.zip |
## Files
Two PNG comparisons, three strips, iter_6 backup, source and records.
## Gate
Source boxes and marker coordinates use native half-open bounds. Test patch x [364,381), y [157,167) now 170/170 alpha 0, previously all 255. BFA background x [346,363), y [230,240). Upper cut-out x [288,305), y [257,267) is uniform (40,40,48,255). Measured clear vertical strips above the rail at x 345–377 / 180–198 / 37–41 inclusive (UHD/QHD/FHD). No right or rail changes.
## Next
Verify and review the corrected outputs and Sword text.
