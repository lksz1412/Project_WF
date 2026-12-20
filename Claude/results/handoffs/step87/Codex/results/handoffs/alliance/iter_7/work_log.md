# R402 | 87.2.9–10

Inspected sword-refs/shalamayne-whole-upper-lower.png in full, all three prior whole images and their native post pixels. Read Codex/plans/2026-12-20-alliance-plan.md 1–148, 2026-12-20-alliance-phase87.2-rev-세부계획.md 1–52 including the R402 impact table, Codex/results/REQUEST_LEDGER_phase87.2-rev.md 1–9, Codex/results/handoffs/alliance/TRIAGE_phase87.2-rev.md 1–16, and alliance-output/NOTES.md 1–19. Retained reads of brief.md 1–29, spec.json 1–821, SOURCE.md 1–26, iter_5/halves.py 1–444 and iter_6/left.py 1–311 before helper cleanup, and the six native inputs. Verified all five files in iter_7/before.zip against the live files before edits.

| Unit | Basis and decision |
|---|---|
| Source | The user superseded the shape-only restriction for this sample. Used its actual RGBA upper and lower strips, excluding the trace of the lower blade in the next rows after the upper strip. Both crops end at the same horizontal position. No BFA model pixels. |
| Matte | Native 684 × 446 sample has flat RGBA (40,40,48,255) outside. Identify only exterior-connected exact matte, then reduce alpha of nearly matching pixels along its boundary. Leave foreground RGB unchanged. The upper blade tapers above the last crop rows in places, which leaves a narrow original sliver of air. |
| Placement | Turn upper left by horizontal reflection and lower right by vertical reflection. Trim both at common source x [265,682). Grip, pommel and most of the backward hook remain behind the frame. The resulting tiny gold root on the right is part of the capture. |
| Seating | Initial UHD proof y [218,287) included two tapering rows. A pale background revealed slits below parts of the short blade. The final crop ends at y 285 exclusive, tucking rows 285–286 behind the rail. The upper strip retains y [218,285) and lower y [313,418). No filler or retouch. |
| Transfer | The UHD cut is native 417×67 upper and 417×105 lower. QHD and FHD use those same arrays with 218/417 and 47/417 in both axes. Fractional crop over transparent top padding prevents stretching to the height rounded up for storage. Premultiplied Lanczos, edge specks below alpha 12 discarded only after reduction. |
| Prior mount | Original RGB and opaque alpha from the matching native whole input restored over the earlier mount at the outside of each upright. Widths 14, 8, 3 px for UHD, QHD, FHD respectively, rows [103,188), [73,132), [71,114). The repair of the corners, inner collar, rail, panes and crest remains intact. |
| Description | Read back cut.py 1–158 and final NOTES.md 1–19. The first 1077 bytes including the sword history remained identical to the archive. The rest of the Sword section now identifies the actual sample and both source rectangles, cut and fit. Total 2308 bytes. |

Executed in step87. The initial command `python -B Codex/results/handoffs/alliance/iter_7/cut.py uhd` produced a 387350-byte proof before the final upper-edge trim. Rechecked the corrected placement then generated the smaller images. Final commands and output follow.

```text
python -B Codex/results/handoffs/alliance/iter_7/cut.py uhd
last row alpha >64 transitions [110, 339, 400]
uhd upper size 417 67 visible 8312 changed 11987 bounds (101, 103, 431, 188)
last row alpha >64 transitions [15, 82]
uhd lower size 417 105 visible 21033 changed 25351 bounds (3409, 94, 3840, 188)
uhd openings 7 opaque ring 172816 changed total 37338 rail changes 0
whole-uhd.png 386675 bytes
python -B Codex/results/handoffs/alliance/iter_7/cut.py qhd fhd
last row alpha >64 transitions [58, 178, 209]
qhd upper size 218 36 visible 2369 changed 4051 bounds (54, 73, 226, 132)
last row alpha >64 transitions [8, 43]
qhd lower size 218 55 visible 5857 changed 8534 bounds (2334, 71, 2560, 132)
qhd openings 7 opaque ring 82840 changed total 12585 rail changes 0
whole-qhd.png 293133 bytes
last row alpha >64 transitions [13, 39, 45]
fhd upper size 47 8 visible 128 changed 505 bounds (11, 71, 50, 114)
last row alpha >64 transitions [2, 9]
fhd lower size 47 12 visible 296 changed 898 bounds (1870, 71, 1920, 114)
fhd openings 7 opaque ring 52472 changed total 1403 rail changes 0
whole-fhd.png 198416 bytes
```

The six contact lines each have one blade run and one separate guard run. Bounds above are half-open changed pixel boxes compared with iter_7/before.zip. All 29345 visible UHD sword pixels matched RGB from the corresponding reflected sample crops exactly. For QHD and FHD the placed arrays matched resampling the same native arrays. Output checks also covered the original inner rectangle, all seven native openings per strip, the entire rectangular band, every pixel outside the affected rectangles, both posts, and saved PNG round trips. Inspected both ends of all saved images at native size on #142331 and enlarged on #d4d0c8 (2× UHD, 3× QHD, 6× FHD). The blade does not cross the open gap to the left guard. The unchanged verifier is for the master. No game test.

## Review follow-up | Exposed post highlight

The first post restoration ended at the first fully opaque source row. It left some earlier hand shading on the upper turn of the upright. Read and compared the complete overlap from ring top through two rows below that seam on both sides at all three sizes. Confirmed discontinuities at UHD x423 y102–103 (red 62 to 110), QHD x222 y72–73 (79 to 100), FHD x49 y70–71 (93 to 81) and FHD x1870 y70–71 (93 to 69). Extended restoration only into the affected upper rows, taking pixels directly from the native whole strip where alpha was 255. The already repaired nonopaque areas retain all four channels.

| Size | Added post rows | Changed from pre-fix R402 | Sample red after | Total changed from iter_7/before.zip | Final bytes |
|---|---|---:|---|---:|---:|
| UHD | [93,103) | 223 | x423 119 to 110 | 37561 | 386811 |
| QHD | [70,73) | 31 | x222 102 to 100 | 12616 | 293128 |
| FHD | [66,71) | 30 | x49 79 to 81, x1870 66 to 69 | 1433 | 198402 |

Final changed bounds against before.zip are UHD [101,93,431,188) and [3409,93,3840,188), QHD [54,70,226,132) and [2334,70,2560,132), FHD [11,66,50,114) and [1870,66,1920,114). Compared the two full pre-fix and post-fix sword strips in memory for each size, including all transparent pixels. Zero differences. All output checks and save round trips passed. Visually checked all six uprights at native scale and 7×, 9×, 10× respectively. The crop, notes, rail, openings and source RGB were unchanged. Follow-up command in step87:

```powershell
@'
import sys
sys.path.insert(0,'Codex/results/handoffs/alliance/iter_7')
from cut import *
sample=Image.open(SAMPLE)
halves=[cut(sample,box,axis) for box,axis in zip(BOXES,(1,0))]
for n,end,offset in [('uhd',103,6),('qhd',73,4),('fhd',71,2)]:
    p=PRESETS[n]
    path=OUTPUT/p['return_file']
    before=np.array(Image.open(path))
    ref=np.array(Image.open(INPUT/p['return_file']))
    _,span,top,base=locations(n)
    w,start=POSTS[n]
    after=render(n,halves)
    check(n,after,halves)
    changed=np.any(after!=before,axis=2)
    allowed=np.zeros_like(changed)
    for sl in [slice(span,span+w),slice(-span-w,-span)]:
        allowed[start:end,sl]=ref[start:end,sl,3]==255
    assert not np.any(changed & ~allowed)
    assert np.array_equal(before[:,:span],after[:,:span])
    assert np.array_equal(before[:,-span:],after[:,-span:])
    print('frame only',n,changed.sum(),'sword changes',0)
    for xx in [span+offset,after.shape[1]-span-1-offset]:
        print(xx,before[end-1:end+1,xx,0].tolist(),after[end-1:end+1,xx,0].tolist())
    if changed.any():
        Image.fromarray(after).save(path)
    assert np.array_equal(np.asarray(Image.open(path)),after)
    print(path.name,path.stat().st_size)
'@ | python -B -
```
