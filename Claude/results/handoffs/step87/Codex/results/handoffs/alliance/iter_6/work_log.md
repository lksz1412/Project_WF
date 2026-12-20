# R401 | 87.2.7 and 87.2.8

Viewed both complete sword references again plus Codex/results/R401-comparison.png. In each reference the upper blade ends in its own bevel. There is no connector between that bevel and the upper guard. Reread Codex/plans/2026-12-20-alliance-phase87.2-rev-세부계획.md 1–39 including the R401 impact table, Codex/results/REQUEST_LEDGER_phase87.2-rev.md 1–8, Codex/results/handoffs/alliance/TRIAGE_phase87.2-rev.md 1–14, alliance-output/NOTES.md 1–17, iter_5/halves.py 1–444. Retained prior full reads of SOURCE.md 1–26, brief.md 1–29, spec.json 1–821 and all previous input art. Checked that the five files in iter_6/before.zip were byte-identical to the live files before changes.

| Unit | Evidence and response |
|---|---|
| Upper blade and guard | The prior mount drew a steel bridge and shared arch. The old upper contour also extended back towards the guard. Replaced these contours with a beveled free heel, a dark end facet and an independent angular guard. Reference files were visual guidance only. |
| Narrow sizes | Used the same UHD drawing with native scaling. QHD and FHD keep clear columns down to their own rail. Two low-amplitude FHD filtering changes at x 28 exceeded the local 60% boundary. Kept both original pixels and confined the update to x 29 and above. |
| Preservation | Every changed pixel lies above the rail and to the left of the upright. Compared all four channels of the complete ring, rail and remainder of the frame with iter_6/before.zip. Also checked all 21 openings and full inner rectangles against native inputs. |
| Notes | Read final NOTES.md 1–19, kept the archived first 756 bytes and replaced only the Sword section (1414 bytes, total 2170). Identified the mistaken connection, the free upper blade and the retained lower half. |

Read left.py 1–311 before removing the unused easing helper and correcting the small-size comment (304 final lines). The working directory was step87. Commands and measurements follow.

```text
python -B Codex/results/handoffs/alliance/iter_6/left.py uhd
uhd changed 3172 bounds (296, 122, 417, 188) opaque ring 172816 openings 7
full-height transparent columns (365, 365) to (345, 378)
proof area 170 pixels, alpha 255 to 0
whole-uhd.png 411397
python -B Codex/results/handoffs/alliance/iter_6/left.py qhd fhd
qhd changed 1183 bounds (154, 89, 218, 132) opaque ring 82840 openings 7
full-height transparent columns (190, 190) to (180, 199)
whole-qhd.png 303222
```

The combined call then failed the FHD x-minimum assertion before its save (28 < 28.2). Prior color/filter comparison showed only two changed pixels in column 28. After masking off that column during composition, repeated FHD only.

```text
python -B Codex/results/handoffs/alliance/iter_6/left.py fhd
fhd changed 189 bounds (29, 96, 47, 114) opaque ring 52472 openings 7
full-height transparent columns (39, 39) to (37, 42)
whole-fhd.png 201695
```

All bounds are half-open. The previous run had no full-height gap between blade and guard. The new clear widths are 33, 19 and 5 px respectively, from the very top down to but excluding the rail rows 188, 132 and 114. The UHD proof area is x [364,381), y [157,167). Saved files were opened and inspected on dark and light backgrounds at native size and enlarged (2× UHD, 3× QHD, 6× FHD). The updated composition boundary had no effect on the saved UHD or QHD outputs, confirmed with the following in-memory comparison. The handoff verifier and game were not run.

```powershell
@'
import sys
sys.path.insert(0,'Codex/results/handoffs/alliance/iter_6')
from left import *
for name in ('uhd','qhd'):
    saved=np.asarray(Image.open(ROOT/'alliance-output'/SPEC[name]['return_file']))
    print(name,np.array_equal(saved,render(name)))
'@ | python -B -
```

Both comparisons returned True.
