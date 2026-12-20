"""Extract the two horizontally aligned sword halves from the supplied sample."""
from io import BytesIO
import json
from math import ceil
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
INPUT = ROOT / 'alliance-input'
OUTPUT = ROOT / 'alliance-output'
PRESETS = json.loads((INPUT/'spec.json').read_text('utf-8'))['presets']
SAMPLE = ROOT/'sword-refs/shalamayne-whole-upper-lower.png'
BOXES = ((265,218,682,285),(265,313,682,418))
MATTE = (40,40,48,255)
# Width and first row affected by mount shading on each upright.
POSTS = {'uhd':(14,93),'qhd':(8,70),'fhd':(3,66)}


def cut(sample, box, axis):
    tile = np.array(sample.crop(box))
    delta = np.max(np.abs(tile.astype(np.int16)-MATTE),axis=2)
    flat = np.pad((delta==0).astype(np.uint8),1,constant_values=1)
    mask = Image.fromarray(flat).copy()
    ImageDraw.floodfill(mask,(0,0),255)
    outside = np.asarray(mask)[1:-1,1:-1]==255
    assert outside.any() and not outside.all()
    # Suppress a faint fringe on the exterior boundary only. Neither the
    # untouched interior nor the RGB at partial coverage is recolored.
    padded = np.pad(outside,1)
    boundary = (padded[:-2,1:-1] | padded[2:,1:-1] |
                padded[1:-1,:-2] | padded[1:-1,2:])
    boundary[0] |= delta[0]<6
    boundary[-1] |= delta[-1]<6
    edge = boundary & ~outside & (delta<12)
    tile[edge,3] = np.rint(255*delta[edge]/12).astype(np.uint8)
    tile[outside] = 0
    return np.flip(tile,axis=axis).copy()


def fit(crop, span):
    # Keep the lower boundary fixed. Fractional top padding makes the
    # source height per output pixel exactly the same as the width ratio.
    h,w = crop.shape[:2]
    if span==w:
        return crop.copy()
    factor = span/w
    rows = ceil(h*factor)
    start = ceil(1/factor)
    padded = np.pad(crop,((start,0),(0,0),(0,0)))
    rect = (0,h+start-rows/factor,w,h+start)
    assert abs((rect[3]-rect[1])/rows-w/span)<1e-10
    out = Image.fromarray(padded).convert('RGBa').resize(
        (span,rows), resample=Image.Resampling.LANCZOS, box=rect)
    tile = np.array(out.convert('RGBA'))
    tile[tile[...,3]<12] = 0
    return tile


def prior(name):
    with ZipFile(HERE/'before.zip') as z:
        return np.array(Image.open(BytesIO(z.read(PRESETS[name]['return_file']))))


def locations(name):
    p = PRESETS[name]
    y0 = p['canvas']['origin_on_screen'][1]
    span = p['ring']['outer'][0]
    top = p['ornaments'][0]['y']-y0
    base = p['ring']['inner'][3]-y0
    return y0,span,top,base


def render(name, halves):
    old = prior(name)
    ref = np.asarray(Image.open(INPUT/PRESETS[name]['return_file']))
    out = old.copy()
    _,span,top,base = locations(name)
    overlap,post_top = POSTS[name]
    for left,half in zip((True,False),halves):
        tile = fit(half,span)
        h = len(tile)
        assert base-h>=top
        wing = slice(0,span) if left else slice(-span,None)
        post = slice(span,span+overlap) if left else slice(-span-overlap,-span)
        # Only the original undecorated upright supplies the pixels formerly
        # covered by the old mount. The ring corners and rail retain their repair.
        native = ref[post_top:base,post]
        opaque = native[...,3]==255
        out[post_top:base,post][opaque] = native[opaque]
        out[top:base,wing] = 0
        out[base-h:base,wing] = tile
    return out


def check(name,out,halves):
    p = PRESETS[name]
    y0,span,top,base = locations(name)
    old = prior(name)
    ref = np.asarray(Image.open(INPUT/p['return_file']))
    assert old.shape==out.shape==ref.shape and out.dtype==np.uint8
    def zone(box):
        l,t,r,b = box
        return np.s_[t-y0:b-y0,l:r]
    for box in [p['ring']['inner'], *p['openings'].values()]:
        assert np.array_equal(ref[zone(box)],out[zone(box)])
    band = np.zeros(ref.shape[:2],bool)
    band[zone(p['ring']['outer'])] = True
    band[zone(p['ring']['inner'])] = False
    assert np.all(out[band,3]==255)
    overlap,post_top = POSTS[name]
    diff = np.any(old!=out,axis=2)
    allowed = np.zeros_like(diff)
    for i,(tile,box,axis) in enumerate(zip(halves,BOXES,(1,0))):
        wing = slice(0,span) if not i else slice(-span,None)
        post = slice(span,span+overlap) if not i else slice(-span-overlap,-span)
        allowed[top:base,wing] = True
        allowed[post_top:base,post] = True
        native = ref[post_top:base,post]
        opaque = native[...,3]==255
        restored = out[post_top:base,post]
        assert np.array_equal(restored[opaque],native[opaque])
        assert np.array_equal(restored[~opaque],old[post_top:base,post][~opaque])
        expected = fit(tile,span)
        result = out[base-len(expected):base,wing]
        assert np.array_equal(result,expected)
        assert not np.any(out[top:base-len(expected),wing])
        # At the rail the two runs are the hilt crop and the blade.
        on_rail = result[-1,:,3]>64
        starts = np.count_nonzero(np.diff(np.r_[False,on_rail].astype(int))>0)
        assert starts==2 and on_rail[int(span*.6)]
        print('last row alpha >64 transitions', (np.flatnonzero(np.diff(on_rail))+1).tolist())
        visible = result[...,3]>0
        if name=='uhd':
            src = np.flip(np.array(Image.open(SAMPLE).crop(box)),axis=axis)
            assert np.array_equal(result[visible,:3],src[visible,:3])
            assert not np.any(np.all(src[visible]==MATTE,axis=1))
        side = diff[:,:out.shape[1]//2] if not i else diff[:,out.shape[1]//2:]
        y,x = np.where(side)
        x += i*(out.shape[1]//2)
        print(name,('upper','lower')[i], 'size',span,len(result),'visible',int(visible.sum()),
              'changed',len(x),'bounds',tuple(map(int,[x.min(),y.min(),x.max()+1,y.max()+1])))
    assert not np.any(diff & ~allowed)
    assert np.array_equal(out[base:],old[base:])
    print(name,'openings',len(p['openings']),'opaque ring',int(band.sum()),
          'changed total',int(diff.sum()),'rail changes',int(diff[base:].sum()))


if __name__ == '__main__':
    sample = Image.open(SAMPLE)
    assert sample.mode=='RGBA' and sample.size==(684,446)
    halves = [cut(sample,box,axis) for box,axis in zip(BOXES,(1,0))]
    for name in sys.argv[1:]:
        image = render(name,halves)
        check(name,image,halves)
        path = OUTPUT/PRESETS[name]['return_file']
        Image.fromarray(image).save(path)
        assert np.array_equal(np.asarray(Image.open(path)),image)
        print(path.name,path.stat().st_size,'bytes')
