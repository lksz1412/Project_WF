"""Build three native Tauren fittings from the supplied painted totem artwork."""
import io
import argparse
import json
import hashlib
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
THEME = runtime.APPEARANCE / "Themes/tauren"
GEOM = json.loads((HERE / "geometry.json").read_text(encoding="utf8"))["presets"]
RAILS = Image.open(HERE / "artwork/tauren-half-log.png").convert("RGBA")
POST = Image.open(HERE / "artwork/tauren-post.png").convert("RGBA")
SIZES = runtime.hud_parts.spec(runtime.hud_parts.load_parts())
OUT = HERE / "tauren-pilot"
OUT.mkdir(exist_ok=True)
WING_FIT_STATS = {}


def old(path):
    rel = path.relative_to(ROOT).as_posix()
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", BASE + ":" + rel])
    with Image.open(io.BytesIO(data)) as im:
        return im.convert("RGBA")


def crop_art(image):
    alpha = np.asarray(image.getchannel("A")).copy()
    alpha[alpha < 8] = 0
    image = image.copy()
    image.putalpha(Image.fromarray(alpha))
    box = image.getchannel("A").point(lambda a: 255 if a >= 32 else 0).getbbox()
    assert box, "empty source artwork"
    return image.crop(box)


def mirrored_tile(patch, width, height):
    half = patch.convert("RGB").resize((width//2, height), Image.Resampling.LANCZOS)
    result = Image.new("RGB", (width, height))
    result.paste(half)
    result.paste(ImageOps.mirror(half), (width//2, 0))
    # A one-pixel source offset avoids duplicating the identical end column.
    return Image.fromarray(np.roll(np.asarray(result), 1, axis=1))


def wood_surfaces(border, status_height):
    post = crop_art(POST)
    wood = post.crop((round(post.width*.16), round(post.height*.025),
                      round(post.width*.84), round(post.height*.085)))
    period = 64
    rim = mirrored_tile(wood.transpose(Image.Transpose.ROTATE_90), period, border)
    grain = np.asarray(rim, dtype=float)
    mean = grain.mean(axis=(0, 1), keepdims=True)
    rim = Image.fromarray(np.uint8(mean + .65*(grain-mean)))
    # Preserve the full hand-painted source cell; remove only broad cylinder lighting.
    band=post.crop((round(post.width*.207),round(post.height*.748),
                    round(post.width*.793),round(post.height*.857))).convert("RGB")
    preset=next(name for name,value in GEOM.items() if value["border"]==border)
    native_width={6:14,8:18,12:26}[border]
    native_height=GEOM[preset]["status"][1]-GEOM[preset]["surface_bounds"]["split"]-2*border
    native=post.convert("RGB").resize((native_width,native_height),Image.Resampling.LANCZOS)
    colours=np.asarray(native,dtype=float)
    hsv=np.asarray(native.convert("HSV"),dtype=float)/255
    lower=np.zeros((native_height,native_width),dtype=bool)
    lower[round(native_height*.75):round(native_height*.85),1:-1]=True
    masks=(lower&(hsv[:,:,0]<.075)&(hsv[:,:,1]>.45),
           lower&(hsv[:,:,0]>.37)&(hsv[:,:,0]<.57)&(hsv[:,:,1]>.1),
           lower&(hsv[:,:,0]>.075)&(hsv[:,:,0]<.16)&(hsv[:,:,2]>.50))
    targets=[]
    for mask in masks:
        values=colours[mask]
        assert len(values), "missing native post pigment"
        median=np.median(values,axis=0)
        targets.append(values[np.linalg.norm(values-median,axis=1).argmin()])
    targets=np.asarray(targets)
    raw=np.asarray(band,dtype=float)
    luminance=raw@np.array([.299,.587,.114])
    hue=np.asarray(band.convert("HSV"),dtype=float)/255
    materials=((hue[:,:,0]<.071)&(hue[:,:,1]>.48),
               (hue[:,:,0]>.36)&(hue[:,:,0]<.60)&(hue[:,:,1]>.13),
               (hue[:,:,0]>.076)&(hue[:,:,0]<.148)&(hue[:,:,1]>.18))
    axis=np.arange(-39,40); kernel=np.exp(-axis*axis/(2*13*13)); kernel/=kernel.sum()
    lighting=[]
    for mask in materials:
        column=np.array([np.median(luminance[mask[:,x],x]) if mask[:,x].sum()>6 else np.nan for x in range(band.width)])
        valid=np.flatnonzero(np.isfinite(column))
        assert len(valid)>1, "missing material lighting samples"
        column=np.interp(np.arange(band.width),valid,column[valid])
        lighting.append(np.convolve(np.pad(column,39,mode="edge"),kernel,mode="valid"))
    distance=np.stack([np.linalg.norm(raw/np.maximum(1,luminance[:,:,None])-colour/(colour@np.array([.299,.587,.114])),axis=2) for colour in targets],axis=2)
    weights=1/np.maximum(.06,distance)**3
    weights/=weights.sum(axis=2,keepdims=True)
    painted=np.zeros_like(raw)
    for index,colour in enumerate(targets):
        gain=np.clip((colour@np.array([.299,.587,.114]))/np.maximum(1,lighting[index]),.6,1.65)
        painted+=weights[:,:,index,None]*raw*gain[None,:,None]
    feather=max(1,round(band.width*.025))
    seam=(painted[:,0]+painted[:,-1])/2
    for x in range(feather):
        weight=x/feather
        painted[:,x]=seam*(1-weight)+painted[:,x]*weight
        painted[:,-1-x]=seam*(1-weight)+painted[:,-1-x]*weight
    cell=Image.fromarray(np.uint8(np.rint(np.clip(painted,0,255))))
    count=max(1,round(256/(cell.width*status_height/cell.height)))
    atlas=Image.new("RGB",(cell.width*count,cell.height))
    for index in range(count):
        atlas.paste(ImageOps.mirror(cell) if index%2 else cell,(index*cell.width,0))
    aa=8; rail=max(2,round(status_height*.09))
    master=Image.new("RGB",(256*aa,status_height*aa))
    source_top=30; source_bottom=198
    master.paste(atlas.crop((0,0,atlas.width,source_top)).resize((256*aa,rail*aa),Image.Resampling.LANCZOS),(0,0))
    master.paste(atlas.crop((0,source_top,atlas.width,source_bottom)).resize((256*aa,(status_height-2*rail)*aa),Image.Resampling.LANCZOS),(0,rail*aa))
    master.paste(atlas.crop((0,source_bottom,atlas.width,atlas.height)).resize((256*aa,rail*aa),Image.Resampling.LANCZOS),(0,(status_height-rail)*aa))
    if preset=="uhd":
        master.save(OUT/"uhd-status-paint-master.png")
    return rim,master.resize((256,status_height),Image.Resampling.BOX)


def post_without_face():
    post=crop_art(POST)
    first_band=round(post.height*.235)
    wood_start=round(post.height*.43)
    grain=post.crop((0,wood_start,post.width,wood_start+first_band))
    original=np.asarray(post).copy(); replacement=np.asarray(grain).copy()
    blend=min(24,first_band//8)
    for row in range(blend):
        weight=(row+1)/(blend+1)
        y=first_band-blend+row
        replacement[y,:,:3]=np.uint8(replacement[y,:,:3]*(1-weight)+original[y,:,:3]*weight)
    replacement[:,:,3]=original[:first_band,:,3]
    post.paste(Image.fromarray(replacement),(0,0))
    assert post.crop((0,first_band,post.width,post.height)).tobytes()==Image.fromarray(original).crop((0,first_band,post.width,post.height)).tobytes()
    return post


def frame_parts(preset, idx):
    v = GEOM[preset]; b = v["border"]; W = v["screen"][0]
    sizes = SIZES[preset]; cap=v["part_sizes"]["cap"]
    status_y=v["status"][1]-v["surface_bounds"]["split"]
    rim, status_strip = wood_surfaces(b,v["status"][3]-v["status"][1])
    period = rim.width
    rim_px, status_px = rim.load(), status_strip.load()
    stud_size = sizes["rivet"]
    stud = RAILS.crop((round(RAILS.width*.91),round(RAILS.height*.43),
                        round(RAILS.width*.95),round(RAILS.height*.52))).resize(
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
            native=(joint_right-joint_left+1,status_y-2*b)
            original_upright=crop_art(POST).convert("RGB").resize(native,Image.Resampling.LANCZOS)
            upright=post_without_face().convert("RGB").resize(native,Image.Resampling.LANCZOS)
            preserve_from=round(native[1]*.235)
            upright.paste(original_upright.crop((0,preserve_from,native[0],native[1])),(0,preserve_from))
            assert upright.crop((0,preserve_from,*native)).tobytes()==original_upright.crop((0,preserve_from,*native)).tobytes()
        px=im.load()
        for y in range(h):
            for x in range(w):
                alpha=src.getpixel((x,y))[3]
                if name in ('deck_fill','deck_cap_left','deck_cap_right') and y>=status_y:
                    alpha=255
                if name=='deck_joint' and y>=status_y:
                    alpha=0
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
                        col=status_px[coord%status_strip.width,y-start]
                    else:
                        continue
                elif name=='deck_joint':
                    if y<b or status_y-b<=y<status_y:
                        # The cross rails continue above and below the painted post.
                        col=rim_px[(period//2+x)%period,y if y<b else status_y-1-y]
                    elif y>=status_y:
                        col=status_px[x%status_strip.width,y-status_y]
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
                        col=rim_px[0,min(xx,yy)]
                    else:
                        horiz=name.endswith(('_top','_bottom'))
                        col=rim_px[(x if horiz else y)%period,yy if horiz else xx]
                else:continue
                px[x,y]=col[:3]+(alpha,)
        if name.startswith('band_cap'):
            ribbon=h-(v["ribbon"][3]-v["ribbon"][1])
            fill=old(path.with_name("band_fill.tga"))
            im.paste(fill.crop((0,ribbon,w,h-b)),(0,ribbon))
        path.write_bytes(runtime.hud_parts.tga_bytes(im))
        errors, decoded=runtime.hud_parts.read_tga(path)
        assert not errors and decoded.tobytes()==im.tobytes(), str(path)
        after[name]=decoded
    return before,after


def rail_at_bar(side, width, height, border):
    artwork = crop_art(RAILS)
    # Crop a square socket face inside the rounded broad end and a flat bearing base.
    artwork = artwork.crop((0, 0, artwork.width-round(artwork.width*.022),
                            artwork.height-round(artwork.height*.014)))
    native_height = round(artwork.height * width / artwork.width)
    if width < 100:
        native_height = max(native_height, border*3+2)
        source_width = round(artwork.height*width/native_height)
        artwork = artwork.crop((artwork.width-source_width, 0, artwork.width, artwork.height))
    fitting = artwork.resize((width, native_height), Image.Resampling.LANCZOS)
    if side == "right":
        fitting = ImageOps.mirror(fitting)
    layer = Image.new("RGBA", (width, height+border))
    layer.alpha_composite(fitting, (0, height+1-native_height))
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
        assert len(opaque)>=b and opaque[-1]-opaque[0]+1==len(opaque), (preset,side,opaque.tolist())
        bearing=np.asarray(full.getchannel('A'))[height]
        assert np.count_nonzero(bearing>=230)>=width//2, (preset,side,'rail bearing')
        box=(0,0,supported,full.height) if left else (width-supported,0,width,full.height)
        layer=full.crop(box)
        x=0 if left else W-supported
        pos=(x,top)
        canvas=Image.new('RGBA',(1<<(supported-1).bit_length(),1<<(layer.height-1).bit_length()))
        canvas.paste(layer,(0,0))
        name='end_'+side
        path=THEME/'Ornaments'/preset/(name+'.tga');path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(runtime.hud_parts.tga_bytes(canvas))
        errors,decoded=runtime.hud_parts.read_tga(path)
        assert not errors and decoded.tobytes()==canvas.tobytes(), str(path)
        layer=decoded.crop((0,0,supported,full.height))
        entries.append(dict(anchor=name,file=path.relative_to(runtime.APPEARANCE).as_posix(),width=supported,height=layer.height,canvas=list(canvas.size),offset=[x if left else x-W,top-split]))
        layers.append((layer,pos))
        if supported<width:
            inner=full.crop((supported,0,width,full.height) if left else (0,0,width-supported,full.height))
            inner.save(OUT/(preset+'-proposal-join-'+side+'.png'))
            proposals.append((inner,(supported if left else W-width,top)))
    return entries,layers,proposals


def fit_wing_face(fitting, target_width, preset):
    width=fitting.width
    # The upright forehead walls sit at source x=.38 and .62; outer bevels stay on the wings.
    before_width=round(width*.24)
    old_left=(width-before_width)//2; old_right=old_left+before_width
    new_left=(width-target_width)//2; new_right=new_left+target_width
    support_left=round(width*.30); support_right=round(width*.70)
    destination=[0,support_left,new_left,new_right,support_right,width-1]
    source=[0,support_left,old_left,old_right,support_right,width-1]
    coordinates=np.interp(np.arange(width),destination,source)
    lo=np.floor(coordinates).astype(int); hi=np.minimum(width-1,lo+1)
    fraction=(coordinates-lo)[None,:,None]
    rgba=np.asarray(fitting,dtype=float)
    fitted=np.uint8(np.rint(rgba[:,lo]*(1-fraction)+rgba[:,hi]*fraction))
    assert np.array_equal(fitted[:,:support_left],rgba[:,:support_left])
    assert np.array_equal(fitted[:,support_right:],rgba[:,support_right:])
    WING_FIT_STATS[preset]=dict(face_before_px=before_width,face_after_px=target_width,
                               total_width_before_px=width,total_width_after_px=width,
                               face_source_fraction=[.38,.62],height_unchanged=True,
                               outer_wings_rgba_diff=0)
    return Image.fromarray(fitted)


def divider_wings(preset, idx, outer):
    v=GEOM[preset]; split=v["surface_bounds"]["split"]; b=v["border"]
    source=crop_art(Image.open(HERE/"artwork/tauren-wings.png").convert("RGBA"))
    top=outer["y2"]; max_width=(80,106,160)[idx]
    head_height=split+b-top; total_height=split+3*b-top
    alpha=np.asarray(source.getchannel("A"))
    outer_wings=alpha.copy()
    outer_wings[:,round(source.width*.4):round(source.width*.6)]=0
    wing_rows=np.flatnonzero(np.any(outer_wings>=32,axis=1))
    head_end=int(wing_rows[-1])+1
    scale=min(max_width/source.width,head_height/head_end)
    fitting=source.resize((max(1,int(source.width*scale)),max(1,int(source.height*scale))),Image.Resampling.LANCZOS)
    fitting=fit_wing_face(fitting,(14,18,26)[idx],preset)
    layer=Image.new("RGBA",(fitting.width,total_height))
    layer.alpha_composite(fitting)
    native_width=(14,18,26)[idx]
    left=(layer.width-native_width)//2
    # Only the post itself may continue below the horizontal top rail.
    pixels=np.asarray(layer).copy()
    pixels[head_height:,:left]=0
    pixels[head_height:,left+native_width:]=0
    layer=Image.fromarray(pixels)
    entries=[]; layers=[]
    for i,centre in enumerate(v["joints"],1):
        x=centre-layer.width//2
        canvas=Image.new("RGBA",(1<<(layer.width-1).bit_length(),1<<(total_height-1).bit_length()))
        canvas.paste(layer,(0,0))
        name="divider"+str(i)+"_top"
        path=THEME/"Ornaments"/preset/(name+".tga")
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_bytes(runtime.hud_parts.tga_bytes(canvas))
        errors,decoded=runtime.hud_parts.read_tga(path)
        assert not errors and decoded.tobytes()==canvas.tobytes(),str(path)
        entries.append(dict(anchor=name,file=path.relative_to(runtime.APPEARANCE).as_posix(),
                            width=layer.width,height=total_height,canvas=list(canvas.size),
                            offset=[x-centre,top-split]))
        layers.append((decoded.crop((0,0,layer.width,total_height)),(x,top)))
    return entries,layers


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
    assert (HERE/"artwork/tauren-wings.png").exists(), "missing parent-provided tauren-wings.png"
    sources = {name: dict(sha256=hashlib.sha256((HERE/"artwork"/name).read_bytes()).hexdigest(),
                         canvas=list(image.size), alpha_bbox=list(image.getchannel("A").getbbox()))
               for name,image in (("tauren-post.png",POST),("tauren-half-log.png",RAILS),("tauren-wings.png",Image.open(HERE/"artwork/tauren-wings.png").convert("RGBA")))}
    for idx,preset in enumerate(('fhd','qhd','uhd')):
        v=GEOM[preset];w,h=v['screen'];top=v['surface_bounds']['top'];split=v['surface_bounds']['split']
        before,after=frame_parts(preset,idx)
        placed,surround,plan=runtime.runtime('tauren',preset)
        placed=[item for item in placed if item['part']!='rivet']
        outer=surround['groups'][0]['outer']
        assert [outer[k] for k in ('x1','y1','x2','y2')] == v['desired_surround_outer']
        entries,layers,proposals=clamps(preset,idx,outer)
        wing_entries,wing_layers=divider_wings(preset,idx,outer)
        entries.extend(wing_entries);layers.extend(wing_layers);manifest[preset]=entries
        fixed={}
        for name,im in after.items():
            if name.startswith('band_cap'):continue
            difference=np.asarray(im.getchannel('A'))!=np.asarray(before[name].getchannel('A'))
            if name in ('deck_fill','deck_cap_left','deck_cap_right','deck_joint'):
                size=SIZES[preset][name]
                start=v['status'][1]-split
                difference[start:size['height'],:size['width']]=False
                expected=0 if name=='deck_joint' else 255
                assert im.getchannel('A').crop((0,start,size['width'],size['height'])).getextrema()==(expected,expected)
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
            image=runtime.render('tauren',preset,placed,plan['bounds'],mode).convert('RGBA')
            if mode=='light':image.save(OUT/(preset+'-without-overlay.png'))
            for piece,(x,y) in layers:image.alpha_composite(piece,(x,y-top))
            image.convert('RGB').save(OUT/(preset+'-'+mode+'.png'))
            if proposals:
                for piece,(x,y) in proposals:image.alpha_composite(piece,(x,y-top))
                image.convert('RGB').save(OUT/(preset+'-proposal-'+mode+'.png'))
        protected_render_diff={}
        base=Image.open(OUT/(preset+'-without-overlay.png')).convert('RGBA')
        final=Image.open(OUT/(preset+('-proposal-light.png' if proposals else '-light.png'))).convert('RGBA')
        for i,rect in enumerate(protected):
            x1,y1,x2,y2=map(int,rect)
            box=(x1,y1-top,x2,y2-top)
            protected_render_diff[str(i)]=int(np.count_nonzero(np.any(np.asarray(base.crop(box))!=np.asarray(final.crop(box)),axis=2)))
        assert not any(protected_render_diff.values()), protected_render_diff
        contact={}
        added_array=np.asarray(added)
        for side,column in (("left",ox-1),("right",ox2)):
            face=np.flatnonzero(added_array[oy:oy2,column]>=230)
            gap=added_array[oy2:split+1,column]
            assert len(face)>=v['border'] and np.all(gap>=230), (preset,side,"contact")
            contact[side]=dict(opaque_side_rows=len(face),gap_rows=len(gap),gap_min_alpha=int(gap.min()))
        status={}
        for name in ('deck_fill','deck_cap_left','deck_cap_right'):
            size=SIZES[preset][name]; im=after[name].crop((0,v['status'][1]-split,size['width'],size['height']))
            lum=np.asarray(im,dtype=float)[:,:,:3]@np.array([.299,.587,.114])
            status[name]=round(float(lum.max()-lum.min()),3)
        records.append(dict(preset=preset,screen=[w,h],dominos_outer=[ox,oy,ox2,oy2],protected_overlap_pixels=0,alpha_diff=fixed,upper_body_clear_fraction=clear,status_luma_spread=status,status_alpha_minimum=255,joint_status_overlay_alpha=0,tga_roundtrip_rgba_diff=0,post_opaque_width=(14,18,26)[idx],protected_render_rgba_diff=protected_render_diff,sources=sources,contact=contact,proposal_rivets_omitted=True,ornaments=len(entries),wing_face_fit=WING_FIT_STATS[preset]))
    manifest_path=OUT/'ornaments.json'
    catalogue=dict(schema='devil-forever-ornaments/1',themes={})
    catalogue['themes']['tauren']=manifest
    manifest_path.write_text(json.dumps(catalogue,indent=2)+'\n',encoding='utf8')
    (OUT/'checks.json').write_text(json.dumps(records,indent=2)+'\n',encoding='utf8')
    print('PASS tauren native presets=3 light/dark=6 protected_overlap=0 fixed_alpha_outside_status_diff=0 status_alpha=255 crest_diff=0 TGA_roundtrip_diff=0')
    for row in records:
        print('PASS',row['preset'],'body_clear='+str(round(row['upper_body_clear_fraction'],6)),'status_luma_max='+str(max(row['status_luma_spread'].values())))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--game-capture',type=Path)
    run(parser.parse_args().game_capture)
