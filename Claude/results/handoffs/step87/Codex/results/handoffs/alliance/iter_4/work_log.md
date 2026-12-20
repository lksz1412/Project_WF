# R399 | 87.2.3 | Sword revision

All paths relative to step87 unless noted. Read sword-refs/SOURCE.md 1–26 first, then viewed the full shalamayne-bfa-model.jpg and shalamayne-whole-upper-lower.png. These show a separate short upper and long lower cutting edge, rounded throat, dark scrolled channels, angular guard and red setting. No pixel data from these two pictures enters the renderer.

Read brief.md 1–29, alliance-input/spec.json 1–821, Codex/plans/2026-12-20-alliance-plan.md 1–133 and 2026-12-20-alliance-phase87.2-rev-세부계획.md 1–15 including its impact map, Codex/results/REQUEST_LEDGER_phase87.2-rev.md 1–6, Codex/results/handoffs/alliance/TRIAGE_phase87.2-rev.md 1–4 and iter_2/repaint.py 1–382. Also read the assigned policies feedback_full_file_read_required.md 1–57 and feedback_unit_loop.md 1–73. Viewed the six complete input images and three previous output images. Inspected the upright and reflected light on the rail at enlarged scale and checked the five archived names in before.zip.

| Unit | Evidence and reason | Boundary |
|---|---|---|
| Geometry | Original UHD left has teeth and a short edge. Original right has a long edge and curled channel. Previous output repeated the right blade, losing the two-part outline. | Use the archived repaired strip. Repaint just the two sword boxes and their contact with the upright and rail. |
| Upper and lower edges | Freehand control points and raised scrolls. A shape proof caught a path that started with a curve without a starting point. Fixed the guard start, trimmed the crescent and moved scrolls off the bevel. | Cutout stays open into the slit. No screenshot or texture imports. |
| Mount | The guard has a small red inset in gold with a dark steel shoulder. The lower peak meets the rail. Directional reflections and texture vary across the two sides. | Overlap on outer side of post 14/8/3 px for UHD/QHD/FHD, old blade reflection blended within 7/5/4 rows of rail. |
| Small sizes | QHD uses the same supersampled UHD plate. FHD uses its contours with two larger scrolls, wider throat and stronger edge lights, mapped to a 47 × 27 px end above the band. | A first uniform FHD proof made the throat too tall. Restored the narrow post highlight and removed the previous arch reflection. |

Read back swords.py 1–368. Shape construction, finishing, fitting, comparisons and saved image round trips were checked in order. Inspected saved left and right end crops against #142331 at native size and #d4d0c8 at 2×, 3× and 6× respectively. The slit and separate tips remain visible and the root meets the rail. FHD deliberately omits the fine scrolls from the shorter tine. The original gold fillet, crest and panel borders are retained.

Executed in step87 using PowerShell. These are the image-writing commands and their complete standard output.

```text
python -B Codex/results/handoffs/alliance/iter_4/swords.py uhd
uhd changed 73892 opaque 172816 openings 7
whole-uhd.png 457143
python -B Codex/results/handoffs/alliance/iter_4/swords.py qhd fhd
qhd changed 26116 opaque 82840 openings 7
whole-qhd.png 320620
fhd changed 3019 opaque 52472 openings 7
whole-fhd.png 204028
```

Both commands exited 0. Local assertions compare all seven openings per size and the full inner rectangle with native inputs, require opaque outer-minus-inner, and check every pixel outside the two end and attachment rectangles against before.zip. At 45%, 59%, 71% and 78% of the outward span on each side there are two runs above alpha 127 and at least one fully transparent pixel between them. The long blade reaches the 92% column on each side. Saved pixels match the validated arrays. The handoff verifier and game were not run by the artist.

Final visual proof commands used inline Python in PowerShell, returning base64 only to the in-memory preview. Both backgrounds were checked for all three sizes.

```powershell
@'
from PIL import Image
from io import BytesIO
import base64
import sys
sys.path.insert(0,'Codex/results/handoffs/alliance/iter_4')
from swords import *
for n,zoom in [('uhd',2),('qhd',3),('fhd',6)]:
    for k,bg in [(1,'#142331'),(zoom,'#d4d0c8')]:
        out=np.array(Image.open('alliance-output/whole-'+n+'.png'))
        p=SPEC[n]
        end=p['ring']['outer'][0]+35
        t=p['ring']['outer'][1]-p['canvas']['origin_on_screen'][1]-12
        b=p['ring']['outer'][3]-p['canvas']['origin_on_screen'][1]+8
        im=Image.fromarray(np.vstack([out[t:b,-end:],out[t:b,:end]]))
        im=Image.alpha_composite(Image.new('RGBA',im.size,bg),im)
        im=im.resize(tuple(v*k for v in im.size))
        b=BytesIO()
        im.save(b,format='PNG')
        print(base64.b64encode(b.getvalue()).decode())
'@ | python -B -
```

For the six previews above, the host loop supplied n, k and bg to six separate Python calls. No preview files were written.

## 87.2.4 | Notes

Read alliance-output/NOTES.md 1–11 and Codex/plans/2026-12-20-alliance-phase87.2-rev-세부계획.md 1–15 before append, then the final NOTES.md 1–21. Retained the previous 1058 bytes and added a 1706-byte UTF-8 section. The four paragraphs distinguish the interpretation of the emblem, visual resemblance of the original parts, documented use of the UHD right edge during the first repair and the new hand drawing. The credit matches SOURCE.md. Kept the verifier and output transcript for the master.

The Python -B append used binary mode after comparing the input with the archived original. Post-write checks below were part of the inline call, with extra set to the encoded text before the append.

```python
new=p.read_bytes()
assert new==old+extra and new.count(b'## Sword: source and meaning')==1
print(len(new),len(extra))
```

Output was `2764 1706`.
