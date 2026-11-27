"""Build the first three native Orc fittings against the frozen 9313a13a layout."""
import io
import argparse
import json
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageChops, ImageOps

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "28-devil-structure/tools"))
import final_runtime as runtime

BASE = "9313a13a"
THEME = runtime.APPEARANCE / "Themes/orc"
GEOM = json.loads((HERE / "geometry.json").read_text(encoding="utf8"))["presets"]
ATLAS = Image.open(HERE / "artwork/orc-horn-bindings.png").convert("RGBA")
RAILS = Image.open(HERE / "artwork/orc-pauldron-rails.png").convert("RGBA")
SIZES = runtime.hud_parts.spec(runtime.hud_parts.load_parts())
OUT = HERE / "orc-pilot"
OUT.mkdir(exist_ok=True)


def old(path):
    rel = path.relative_to(ROOT).as_posix()
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", BASE + ":" + rel])
    with Image.open(io.BytesIO(data)) as im:
        return im.convert("RGBA")


def paint_cell(row, column):
    w, h = ATLAS.size
    im = ATLAS.crop((column*w//2, row*h//3, (column+1)*w//2, (row+1)*h//3))
    im.putalpha(im.getchannel("A").point(lambda n: n if n >= 12 else 0))
    return im.crop(im.getbbox())


def metal(x, y, depth, period, phase):
    # Low-frequency hammer marks and narrow brass wear along the exposed ridge.
    angle = math.tau * x / period
    relief = 5*math.sin(3*angle+phase) + 4*math.sin(11*angle+phase) + 2*math.cos(19*angle)
    t = y / max(1, depth-1)
    ridge = 85*math.exp(-((t-.23)/.17)**2) + 26*math.exp(-((t-.72)/.22)**2)
    return tuple(round(min(240,max(0, c+weight*(ridge+relief)))) for c,weight in ((42,1.15),(31,.94),(27,.80)))+(255,)


def frame_parts(preset, idx):
    v = GEOM[preset]; b = v["border"]; W = v["screen"][0]
    sizes = SIZES[preset]; cap=v["part_sizes"]["cap"]
    before={}; after={}
    for path in sorted((THEME/"Parts"/preset).glob("*.tga")):
        name=path.stem; im=old(path); before[name]=im.copy()
        if name=="deck_crest":
            after[name]=im
            continue
        size=sizes[name]; w=size["width"];h=size["height"];src=im.copy()
        px=im.load()
        for y in range(h):
            for x in range(w):
                alpha=src.getpixel((x,y))[3]
                if name.startswith("band_") and y<h-b:
                    if name.startswith("band_cap") and y<h-(v["ribbon"][3]-v["ribbon"][1]):
                        px[x,y]=(0,0,0,0)
                    continue
                coord=x+({'band_fill':cap,'deck_fill':cap}.get(name,0))
                if name.endswith('_right') and 'cap' in name:coord=x+W-cap
                if name.startswith('band_'):
                    col=metal(coord,y-(h-b),b,256,idx)
                elif name.startswith(('deck_fill','deck_cap')):
                    start=v["status"][1]-v["surface_bounds"]["split"]
                    if y<b or start-b<=y<start:
                        col=metal(coord,y if y<b else start-1-y,b,256,idx)
                    elif y<start and ('cap_left' in name and x<b or 'cap_right' in name and x>=w-b):
                        cross=x if 'left' in name else w-1-x
                        # The red leather at the socket continues down the outside rail.
                        value=14*math.sin((y+cross*.9)*.12)+42*math.sin(math.pi*(cross+.5)/b)
                        col=(round(74+value),round(30+value*.50),round(23+value*.39),255)
                    elif start<=y<h:
                        val=round(4*math.cos(math.tau*coord/32+idx))
                        col=(36+val,27+val,23+val,255)
                    else:continue
                elif name=='deck_joint':
                    edge=min(x,w-1-x)
                    val=round(21*math.sin(math.pi*x/max(1,w-1)) + 6*math.cos(y*.07+idx))
                    col=(60+val+edge,44+val,36+val,255)
                elif name=='rivet':
                    r,g,blue,_=src.getpixel((x,y))
                    col=(min(255,round(r*1.09+10)),min(255,round(g*.95+6)),round(blue*.75),255)
                elif name.startswith('surround_'):
                    xx=w-1-x if name.endswith(('_right','_tr','_br')) else x
                    yy=h-1-y if name.endswith(('_bottom','_bl','_br')) else y
                    if 'corner' in name:
                        col=metal(0,min(xx,yy),b,64,idx)
                    else:
                        horiz=name.endswith(('_top','_bottom'))
                        col=metal(x if horiz else y, yy if horiz else xx,b,64,idx)
                else:continue
                px[x,y]=col[:3]+(alpha,)
        if name.startswith('band_cap'):
            ribbon=h-(v["ribbon"][3]-v["ribbon"][1])
            fill=old(path.with_name("band_fill.tga"))
            im.paste(fill.crop((0,ribbon,w,h-b)),(0,ribbon))
        path.write_bytes(runtime.hud_parts.tga_bytes(im));after[name]=im
    return before,after


def sloped_rail(idx,side,width,height,border):
    # Three independent paintings. Sample each at uniform scale before laying it along
    # the descending rail; retain the native pixel thickness of each painted column.
    right=side=='right'
    mid=RAILS.width//2
    bounds=(0,325,585,RAILS.height)
    cell=RAILS.crop((0 if right else mid,bounds[idx],mid if right else RAILS.width,bounds[idx+1]))
    cell.putalpha(cell.getchannel('A').point(lambda a:a if a>=16 else 0))
    cell=cell.crop(cell.getbbox())
    if right:cell=ImageOps.mirror(cell)
    # Keep a substantial iron socket at 1080p instead of shrinking five plates into 55px.
    if idx==0:cell=cell.crop((round(.46*cell.width),0,cell.width,cell.height))
    scale=3
    sw,sh=width*scale,height*scale
    # End at the socket just inside its round tip so its cut face mates to the bar.
    cell=cell.crop((0,0,round(cell.width*.978),cell.height))
    strip=cell.resize((sw,round(cell.height*sw/cell.width)),Image.Resampling.LANCZOS)
    out=Image.new("RGBA",(sw,(height+border)*scale))
    opaque=np.asarray(strip.getchannel('A'))>=128
    occupied=np.flatnonzero(opaque.any(axis=0))
    contour=np.interp(np.arange(sw),occupied,opaque[:,occupied].argmax(axis=0))
    radius=max(scale,round(sw*.027))
    weights=np.hanning(2*radius+1)
    contour=np.convolve(np.pad(contour,radius,mode='edge'),weights/weights.sum(),mode='valid')
    for x in range(sw):
        t=x/max(1,sw-1)
        # Follow the datum of the painted bevel instead of registering each scratch
        # to the outline. This preserves the overlapping plates and rounded fasteners.
        y=round((sh-3*scale)*(1-t)**1.7+2*scale-contour[x])
        out.alpha_composite(strip.crop((x,0,x+1,strip.height)),(x,y))
    tusk=paint_cell(idx,0 if right else 1)
    if right:tusk=ImageOps.mirror(tusk)
    tusk=tusk.crop((0,0,tusk.width,round(tusk.height*.56))).rotate(-33,Image.Resampling.BICUBIC,expand=True)
    tusk=tusk.crop(tusk.getbbox())
    tusk=ImageOps.contain(tusk,((28,65,94)[idx]*scale,(25,42,57)[idx]*scale),Image.Resampling.LANCZOS)
    out.alpha_composite(tusk,((1,4,8)[idx]*scale,sh+scale-tusk.height))
    out=out.resize((width,height+border),Image.Resampling.LANCZOS)
    return ImageOps.mirror(out) if right else out


def clamps(preset,idx,after):
    v=GEOM[preset]; W=v["screen"][0]; b=v["border"]
    split=v["surface_bounds"]["split"]; outer=v["desired_surround_outer"]
    width=int(outer[0]); top=int(outer[1]); height=split-top
    supported=min(width,(160,214,320)[idx])
    entries=[]; layers=[]; proposals=[]
    for side in ('left','right'):
        full=sloped_rail(idx,side,width,height,b)
        left=side=='left'
        box=(0,0,supported,full.height) if left else (width-supported,0,width,full.height)
        layer=full.crop(box)
        x=0 if left else W-supported
        pos=(x,top)
        canvas=Image.new('RGBA',(1<<(supported-1).bit_length(),1<<(layer.height-1).bit_length()))
        canvas.paste(layer,(0,0))
        name='end_'+side
        path=THEME/'Ornaments'/preset/(name+'.tga');path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(runtime.hud_parts.tga_bytes(canvas))
        entries.append(dict(anchor=name,file=path.relative_to(runtime.APPEARANCE).as_posix(),width=supported,height=layer.height,canvas=list(canvas.size),offset=[x if left else x-W,top-split]))
        layers.append((layer,pos))
        if supported<width:
            inner=full.crop((supported,0,width,full.height) if left else (0,0,width-supported,full.height))
            inner.save(OUT/(preset+'-proposal-join-'+side+'.png'))
            proposals.append((inner,(supported if left else W-width,top)))
    return entries,layers,proposals


def run(capture=None):
    scene=None
    if capture:
        with Image.open(capture) as original:
            width,height=original.size
            scene=original.crop((int(.10*width),int(.08*height),int(.87*width),int(.38*height))).convert("RGBA")
    def preview_background(size, mode):
        if mode=="scene":
            return ImageOps.fit(scene,size,Image.Resampling.LANCZOS)
        return Image.new("RGBA",size,"#33383a" if mode=="dark" else "#a4a6a4")
    runtime.background=preview_background
    records=[]; manifest={}
    for idx,preset in enumerate(('fhd','qhd','uhd')):
        v=GEOM[preset];w,h=v['screen'];top=v['surface_bounds']['top'];split=v['surface_bounds']['split']
        before,after=frame_parts(preset,idx); entries,layers,proposals=clamps(preset,idx,after);manifest[preset]=entries
        placed,surround,plan=runtime.runtime('orc',preset)
        fixed={}
        for name,im in after.items():
            if name.startswith('band_cap'):continue
            fixed[name]=int(np.count_nonzero(np.asarray(im.getchannel('A'))!=np.asarray(before[name].getchannel('A'))))
        assert not any(fixed.values())
        assert after['deck_crest'].tobytes()==before['deck_crest'].tobytes()
        protected=[v['desired_surround_outer'],v['aux'],v['status']]+[p['inner'] for p in v['panels'].values()]
        added=Image.new('L',(w,h))
        def accumulate(mask,pos):
            x,y=pos
            box=(x,y,x+mask.width,y+mask.height)
            added.paste(ImageChops.lighter(added.crop(box),mask),pos)
        for layer,pos in layers+proposals:accumulate(layer.getchannel('A'),pos)
        for side in ('left','right'):
            cap=after['band_cap_'+side];ow=v['part_sizes']['cap'];hh=split-top
            a=cap.getchannel('A').crop((0,0,ow,hh-v['border']))
            accumulate(a,(0 if side=='left' else w-ow,top))
        assert all(not added.crop(tuple(map(int,rect))).getbbox() for rect in protected)
        body=added.crop((0,top,w,v['ribbon'][1]))
        ox,oy,ox2,oy2=map(int,v['desired_surround_outer'])
        area=w*(v['ribbon'][1]-top)-(ox2-ox)*max(0,min(v['ribbon'][1],oy2)-max(oy,top))
        clear=1-np.count_nonzero(np.asarray(body))/area
        assert clear>=.75
        for mode in (('dark','light','scene') if scene is not None else ('dark','light')):
            image=runtime.render('orc',preset,placed,plan['bounds'],mode).convert('RGBA')
            if mode=='light':image.save(OUT/(preset+'-without-overlay.png'))
            for piece,(x,y) in layers:image.alpha_composite(piece,(x,y-top))
            image.convert('RGB').save(OUT/(preset+'-'+mode+'.png'))
            if proposals:
                for piece,(x,y) in proposals:image.alpha_composite(piece,(x,y-top))
                image.convert('RGB').save(OUT/(preset+'-proposal-'+mode+'.png'))
        status={}
        for name in ('deck_fill','deck_cap_left','deck_cap_right'):
            size=SIZES[preset][name]; im=after[name].crop((0,v['status'][1]-split,size['width'],size['height']))
            lum=np.asarray(im,dtype=float)[:,:,:3]@np.array([.299,.587,.114])
            status[name]=round(float(lum.max()-lum.min()),3)
        assert max(status.values())<=40
        records.append(dict(preset=preset,screen=[w,h],dominos_outer=[ox,oy,ox2,oy2],protected_overlap_pixels=0,alpha_diff=fixed,upper_body_clear_fraction=clear,status_luma_spread=status))
    (HERE/'ornaments.json').write_text(json.dumps(dict(schema='devil-forever-ornaments/1',themes={'orc':manifest}),indent=2)+'\n',encoding='utf8')
    (OUT/'checks.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-capture',type=Path)
    run(parser.parse_args().game_capture)
