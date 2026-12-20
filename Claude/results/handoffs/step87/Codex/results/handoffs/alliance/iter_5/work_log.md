# R5 | Step 87.2.5

Reopened sword-refs/SOURCE.md 1–26 and visually inspected both complete references shalamayne-bfa-model.jpg and shalamayne-whole-upper-lower.png before drawing. Reopened Codex/plans/2026-12-20-alliance-plan.md 1–134, 2026-12-20-alliance-phase87.2-rev-세부계획.md 1–27 including the R5 map, Codex/results/REQUEST_LEDGER_phase87.2-rev.md 1–7 and Codex/results/handoffs/alliance/TRIAGE_phase87.2-rev.md 1–9. Retained prior reads from this session of brief.md 1–29, alliance-input/spec.json 1–821, iter_2/repaint.py 1–382, iter_4/swords.py 1–368, six input strips and the previous outputs, plus assigned feedback_full_file_read_required.md 1–57 and feedback_unit_loop.md 1–73. Confirmed the five files in iter_5/before.zip matched the live outputs before changes.

| Unit | Reason and scope |
|---|---|
| Centerline | R5 overrides the paired blade interpretation. Use the grip axis as the top of the repaired rail. Fold the long lower half upward and point the short upper half left. Both contours share the same upright and axis anchors. |
| Left | Reshaped the previous hand-drawn upper contour to the shorter notched profile and angular steel backguard. Filled a thin void behind the circular bevel. |
| Right | Turned the long engraved profile up from the same baseline and drew a compact backward gold hook and three spurs. Neither end exposes the grip, pommel or a whole jewel. |
| Finishing | The two guards tuck into the outer edges, with a shared brush, steel shader and bevel widths. The arch and the guard meet on both sides. A preview showed a remaining QHD column of old gold at the outer edge of the patch. Extended post repaint across the entire overlap on all three sizes. |
| Fitting | Generated UHD first, reused its supersampled geometry for QHD, then used one mapping for both FHD ends with simplified engraving and widened throat. No reference pixels entered the renderer. |

Read halves.py 1–444 after writing. Checked saved left and right ends on a dark background at native scale, then on a pale one at 2× UHD, 3× QHD and 6× FHD. All six show single tips, level contact and unequal reach. The short upper tooth at local x 168–173 in UHD has an intentional undercut. An initial straightness check started at 40% of the span and caught this tooth. After inspecting the six columns, checked the straight section from 43% out to the tip on both sides and separately checked connectivity across the whole width.

The first successful UHD proof was 414732 bytes. Final runs after the post fix, in step87, exited 0.

```text
python -B Codex/results/handoffs/alliance/iter_5/halves.py uhd
uhd upper/lower [315, 415]
uhd changed 70681 opaque 172816 openings 7
whole-uhd.png 414518
python -B Codex/results/handoffs/alliance/iter_5/halves.py qhd fhd
qhd upper/lower [164, 217]
qhd changed 24841 opaque 82840 openings 7
whole-qhd.png 304377
fhd upper/lower [35, 47]
fhd changed 2363 opaque 52472 openings 7
whole-fhd.png 202023
```

Both sides use canvas rows [74,195) at UHD, [58,137) at QHD and [71,118) at FHD for the actual changed extents, measured against iter_5/before.zip. Horizontal extents follow outward distance from the outer upright, respectively [−14,417), [−8,218), [−3,47). The rail contact lines are at 188, 132 and 114. Height below these lines is limited to the local reflection. Checked the full inner rectangle, seven openings per size, and entire ring against original inputs. Checked no change outside the end and transition rectangles, the cut edges, one elevated gold hook on the right only, lengths at alpha >127, and decoded output equality. The following independent local check measured bounds and found zero disconnected foreground pixels (eight-neighbor reachability at alpha >127) in all six shoulders. No game or handoff verifier run.

```powershell
@'
import sys
sys.path.insert(0,'Codex/results/handoffs/alliance/iter_5')
from halves import *
for n in ['uhd','qhd','fhd']:
    p=SPEC[n]
    a=np.array(Image.open(ROOT/'alliance-output'/p['return_file']))
    diff=np.any(a!=prior(n),axis=2)
    span=p['ring']['outer'][0]
    base=p['ring']['inner'][3]-p['canvas']['origin_on_screen'][1]
    for left,side in [(True,a[:,::-1]),(False,a)]:
        y,x=np.where((diff[:,::-1] if left else diff)[:,-span-16:])
        print(n,left,x.min()-16,x.max()-15,y.min(),y.max()+1)
        body=side[:base+1,-span-2:,3]>127
        connected=np.zeros_like(body)
        connected[-1]=True
        while True:
            more=np.pad(connected,1)
            linked=body & np.logical_or.reduce([more[j:j+body.shape[0],i:i+body.shape[1]] for j in range(3) for i in range(3)])
            if np.array_equal(connected,linked): break
            connected=linked
        print('disconnected',np.sum(body & ~connected))
'@ | python -B -
```

## 87.2.6 | Sword explanation

Read prior NOTES.md 1–21 and revised detailed plan 1–27 before changes and final NOTES.md 1–17 afterwards. Checked the starting 2764 bytes against iter_5/before.zip. Kept the title, lower rail and opacity paragraphs, first general fitting sentence and protected-area paragraph byte-identical. Replaced the opening mirror claim, old 47 px claim and prior sword section with one three-paragraph Korean Sword section. User-provided history and royal symbolism are distinguished from the visual references. File credits follow SOURCE.md. The final text describes a single level sword, the lengthwise cut, orientation and hidden grip, and how the three image sizes relate.

Inline Python -B readback assertions checked retained paragraphs and one complete new section. Final sizes were 1827 bytes total and 1071 bytes for the section. No image edits, verifier or game run in this step.
