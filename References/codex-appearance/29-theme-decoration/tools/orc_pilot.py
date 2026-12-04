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
RAILS = Image.open(HERE / "artwork/orc-pauldron-rails.png").convert("RGBA")
POST = Image.open(HERE / "artwork/orc-upright-plates.png").convert("RGBA")
SIZES = runtime.hud_parts.spec(runtime.hud_parts.load_parts())
OUT = HERE / "orc-pilot"
OUT.mkdir(exist_ok=True)


def old(path):
    rel = path.relative_to(ROOT).as_posix()
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", BASE + ":" + rel])
    with Image.open(io.BytesIO(data)) as im:
        return im.convert("RGBA")


def metal(x, y, depth, period, phase):
    # Low-frequency hammer marks and narrow brass wear along the exposed ridge.
    angle = math.tau * x / period
    relief = 5*math.sin(3*angle+phase) + 4*math.sin(11*angle+phase) + 2*math.cos(19*angle)
    t = y / max(1, depth-1)
    ridge = 85*math.exp(-((t-.23)/.17)**2) + 26*math.exp(-((t-.72)/.22)**2)
    return tuple(round(min(240,max(0, c+weight*(ridge+relief)))) for c,weight in ((42,1.15),(31,.94),(27,.80)))+(255,)


def iron_surfaces(border, status_height):
    # Unroll a section of the approved plate's worn edge and underlying face.
    # Both samples stay inside the steel, clear of the leather and brass studs.
    sheet = np.asarray(RAILS)
    columns = np.arange(232, 336)
    top = 400 + (sheet[400:500, columns, 3] >= 200).argmax(axis=0)
    swatch = Image.fromarray(sheet[top + np.arange(48)[:, None], columns, :3])

    def tile(patch, width, height):
        scaled = patch.resize((width//2,height), Image.Resampling.LANCZOS)
        result = Image.new("RGB",(width,height))
        result.paste(scaled)
        result.paste(ImageOps.mirror(scaled),(width//2,0))
        return result

    period = 64 if border == 6 else 128
    rim = tile(swatch,period,border)
    # A continuous inset iron ribbon stays below the status text's brightness.
    patina = tile(swatch.crop((0,18,swatch.width,swatch.height)),period,status_height)
    grain = np.asarray(patina.convert("L"),dtype=float)
    low, high = np.percentile(grain,[3,97])
    tone = 32 + 17*np.clip((grain-low)/max(1,high-low),0,1)
    tone[0] = 25
    tone[-2] = 27
    tone[-1] = 59
    status = np.uint8(tone[:,:,None] + [5,1,-2])
    return rim,Image.fromarray(status)


def frame_parts(preset, idx):
    v = GEOM[preset]; b = v["border"]; W = v["screen"][0]
    sizes = SIZES[preset]; cap=v["part_sizes"]["cap"]
    status_y=v["status"][1]-v["surface_bounds"]["split"]
    rim, status_strip = iron_surfaces(b,v["status"][3]-v["status"][1])
    period = rim.width
    rim_px, status_px = rim.load(), status_strip.load()
    stud_size = sizes["rivet"]
    stud = RAILS.crop((322,513,354,545)).resize(
        (stud_size["width"],stud_size["height"]),Image.Resampling.LANCZOS)
    before={}; after={}
    for path in sorted((THEME/"Parts"/preset).glob("*.tga")):
        name=path.stem; im=old(path); before[name]=im.copy()
        if name=="deck_crest":
            after[name]=im
            continue
        size=sizes[name]; w=size["width"];h=size["height"];src=im.copy()
        if name=='deck_joint':
            mask=src.getchannel("A").crop((0,b,w,b+1)).getbbox()
            joint_left, joint_right=mask[0],mask[2]-1
            bounds=POST.getchannel("A").point(lambda a: 255 if a>=192 else 0).getbbox()
            upright=POST.crop(bounds).convert("RGB").resize(
                (joint_right-joint_left+1,status_y-2*b),Image.Resampling.LANCZOS)
        px=im.load()
        for y in range(h):
            for x in range(w):
                alpha=src.getpixel((x,y))[3]
                if name in ('deck_fill','deck_cap_left','deck_cap_right') and y>=status_y:
                    alpha=255
                if name.startswith("band_") and y<h-b:
                    if name.startswith("band_cap") and y<h-(v["ribbon"][3]-v["ribbon"][1]):
                        px[x,y]=(0,0,0,0)
                    continue
                coord=x+({'band_fill':cap,'deck_fill':cap}.get(name,0))
                if name.endswith('_right') and 'cap' in name:coord=x+W-cap
                if name.startswith('band_'):
                    col=rim_px[coord%period,y-(h-b)]
                elif name.startswith(('deck_fill','deck_cap')):
                    start=v["status"][1]-v["surface_bounds"]["split"]
                    if y<b or start-b<=y<start:
                        col=rim_px[coord%period,y if y<b else start-1-y]
                    elif y<start and ('cap_left' in name and x<b or 'cap_right' in name and x>=w-b):
                        cross=x if 'left' in name else w-1-x
                        col=rim_px[y%period,cross]
                    elif start<=y<h:
                        col=status_px[coord%period,y-start]
                    else:
                        continue
                elif name=='deck_joint':
                    if y<b or status_y-b<=y<status_y:
                        # Let the cross rails read as continuous above and below the upright.
                        col=rim_px[(period//2+x)%period,y if y<b else status_y-1-y]
                    elif y>=status_y:
                        col=status_px[x%period,y-status_y]
                    elif joint_left<=x<=joint_right:
                        col=upright.getpixel((x-joint_left,y-b))
                    else:
                        continue
                elif name=='rivet':
                    col=stud.getpixel((x,y))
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


def rail_at_bar(side, width, height, border):
    # The source on the right has its broad socket on the right and fits the left bar end.
    mid = RAILS.width // 2
    x0, x1 = (mid, RAILS.width) if side == "left" else (0, mid)
    artwork = RAILS.crop((x0, 325, x1, 585))
    bounds = artwork.getchannel("A").point(lambda alpha: 255 if alpha >= 32 else 0).getbbox()
    artwork = artwork.crop(bounds)
    # Cut across the solid leather just inboard of its scalloped end. The
    # resulting vertical face butts against the surround's outermost column.
    trim = round(artwork.width * .075)
    cut = (0, 0, artwork.width-trim, artwork.height) if side == "left" else (trim, 0, artwork.width, artwork.height)
    artwork = artwork.crop(cut)
    native_height = round(artwork.height * width / artwork.width)
    fitting = artwork.resize((width, native_height), Image.Resampling.LANCZOS)
    layer = Image.new("RGBA", (width, height + border))
    layer.alpha_composite(fitting, (0, height + 1 - native_height))
    return layer


def clamps(preset,idx,outer):
    v=GEOM[preset]; W=v["screen"][0]; b=v["border"]
    split=v["surface_bounds"]["split"]
    top=outer["y1"]; height=split-top
    entries=[]; layers=[]; proposals=[]
    for side in ('left','right'):
        left=side=='left'
        width=outer["x1"] if left else W-outer["x2"]
        supported=min(width,(160,214,320)[idx])
        full=rail_at_bar(side,width,height,b)
        # Test the actual contact face at the height of the rendered surround.
        edge=np.asarray(full.getchannel('A'))[:outer["y2"]-top,-1 if left else 0]
        opaque=np.flatnonzero(edge >= 230)
        assert len(opaque)>=b and opaque[-1]-opaque[0]+1==len(opaque)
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
        before,after=frame_parts(preset,idx)
        placed,surround,plan=runtime.runtime('orc',preset)
        outer=surround['groups'][0]['outer']
        assert [outer[k] for k in ('x1','y1','x2','y2')] == v['desired_surround_outer']
        entries,layers,proposals=clamps(preset,idx,outer);manifest[preset]=entries
        fixed={}
        for name,im in after.items():
            if name.startswith('band_cap'):continue
            difference=np.asarray(im.getchannel('A'))!=np.asarray(before[name].getchannel('A'))
            if name in ('deck_fill','deck_cap_left','deck_cap_right'):
                size=SIZES[preset][name]
                start=v['status'][1]-split
                difference[start:size['height'],:size['width']]=False
                assert im.getchannel('A').crop((0,start,size['width'],size['height'])).getextrema()==(255,255)
            fixed[name]=int(np.count_nonzero(difference))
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
        records.append(dict(preset=preset,screen=[w,h],dominos_outer=[ox,oy,ox2,oy2],protected_overlap_pixels=0,alpha_diff=fixed,upper_body_clear_fraction=clear,status_luma_spread=status,status_alpha_minimum=255))
    manifest_path=HERE/'ornaments.json'
    catalogue=json.loads(manifest_path.read_text(encoding='utf8')) if manifest_path.exists() else dict(schema='devil-forever-ornaments/1',themes={})
    catalogue['themes']['orc']=manifest
    manifest_path.write_text(json.dumps(catalogue,indent=2)+'\n',encoding='utf8')
    (OUT/'checks.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
    print('PASS orc native presets=3 status_alpha=255 fixed_alpha_outside_status_diff=0 protected_overlap=0')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-capture',type=Path)
    run(parser.parse_args().game_capture)
