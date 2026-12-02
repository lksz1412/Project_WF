"""Measure the shipped dwarf redraw with the native acceptance checks."""
import json
import sys

import numpy as np
from native_paint import runs
from native_redraw import HERE, complete_layer

from native_redraw_verify import main


def check_clamps(checks, geometry, fingerprints):
    folder = HERE/"race-redraw/dwarf"
    entries = json.loads((HERE/"ornaments.json").read_text(encoding="utf8"))["themes"]["dwarf"]
    for preset, g in geometry.items():
        _, layer = complete_layer("dwarf", preset, entries[preset], folder)
        height = g["ribbon"][1]-g["surface_bounds"]["top"]
        width = int(g["desired_surround_outer"][0])
        for side, x in (("left",0), ("right",layer.width-width)):
            end = layer.crop((x,0,x+width,height))
            box = end.getbbox()
            art = np.asarray(end.crop(box)).astype(int)
            h = len(art)
            bronze = (art[:,:,0]-art[:,:,2]>22) & (art[:,:,0]-art[:,:,1]>9) & (art[:,:,3]>200)
            legs = bronze[h//2:2*h//3].mean(axis=0) > .65
            spans = [s for s in runs(legs) if len(s)>max(1,h*.045)]
            spans = sorted(sorted(spans, key=len, reverse=True)[:2], key=lambda s:s[0])
            evidence = dict(shoulder_box=[x+box[0],g["ribbon"][1]-h,x+box[2],g["ribbon"][1]],
                            leg_columns=[[int(s[0]),int(s[-1])] for s in spans])
            ok = False
            if len(spans) == 2:
                first, last = (int(np.mean(s)) for s in spans)
                crown = float(bronze[:h//3,first:last+1].mean(axis=1).max())
                open_gap = int(spans[1][0]-spans[0][-1]-1)
                aspect = float((spans[1][-1]-spans[0][0]+1)/h)
                relief = [int(np.ptp(art[round(.78*h):round(.94*h),s,0])) for s in spans]
                evidence.update(crown_bronze_coverage=crown, granite_gap_px=open_gap,
                                clamp_width_to_height=aspect, bolt_face_red_channel_ranges=relief)
                ok = crown >= .9 and open_gap >= h*.12 and .9 <= aspect <= 1.35 and min(relief)>40
            checks.add(f"{preset}-two-bolt-clamp-{side}",ok,evidence,
                       "two separated legs with faceted bolt relief, joined by a continuous bronze crown in the UHD proportions")


if __name__=="__main__":
    sys.exit(main("dwarf", additional_checks=check_clamps))
