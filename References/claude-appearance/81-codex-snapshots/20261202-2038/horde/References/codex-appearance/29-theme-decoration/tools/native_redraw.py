"""Paint the current preset on its frozen guide, pack native TGA parts, then preview Lua Apply."""
import argparse
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageOps

from native_paint import Painting, seed_for

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE.parent / "28-devil-structure/tools"))
import final_runtime as runtime
import preview_devil_gameplay as gameplay

GEOM = json.loads((HERE / "geometry.json").read_text(encoding="utf8"))["presets"]
SIZES = runtime.hud_parts.spec(runtime.hud_parts.load_parts())
ART = HERE / "artwork/native-redraw"
CAPTURE = ROOT.parents[1] / "outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp"
LIMITS = {"fhd":160, "qhd":214, "uhd":320}


def output_for(theme):
    return HERE / ("faction-redraw" if theme in ("horde","alliance") else "race-redraw") / theme


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.is_file() or path.read_bytes() != data:
        path.write_bytes(data)


def save_image(path, image):
    data = io.BytesIO()
    image.save(data, format="PNG")
    write(path, data.getvalue())


def write_json(path, value):
    write(path, (json.dumps(value,ensure_ascii=False,indent=2) + "\n").encode("utf-8"))


def native_guide(preset):
    g = GEOM[preset]
    width, height = g["screen"]
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    guide=Image.new("RGB",(width,height-top),"#242424")
    pen=ImageDraw.Draw(guide)
    def box(coords, fill=None, outline=None):
        x1,y1,x2,y2=map(int,coords)
        pen.rectangle((x1,y1-top,x2-1,y2-top-1),fill=fill,outline=outline)
    box(g["ribbon"],"#777777")
    for panel in g["panels"].values():
        box(panel["outer"],"#858585")
        box(panel["inner"],"#404040")
    box(g["status"],"#575757")
    box(g["aux"],None,"#505050")
    box(g["desired_surround_outer"],"#9b9b9b")
    box(g["desired_surround_inner"],"#363636")
    extent = LIMITS[preset]
    for x in (0,width-extent):
        box((x,top,x+extent,split+3*g["border"]),None,"#666666")
    for x in g["joints"]:
        half={"fhd":40,"qhd":53,"uhd":80}[preset]
        box((x-half,g["ribbon"][1],x+half,split+3*g["border"]),None,"#5c5c5c")
        box((x-half,g["status"][1]-3*g["border"],x+half,g["status"][1]),None,"#5c5c5c")
    return guide


def original_alpha(theme,preset,name):
    path=f"Collection/AddOns/DevilForever_Appearance/Themes/{theme}/Parts/{preset}/{name}.tga"
    raw=subprocess.check_output(["git","-C",str(ROOT),"show","9313a13a:"+path])
    with Image.open(io.BytesIO(raw)) as source:
        return np.array(source.getchannel("A"))


def palette(colour):
    return np.array(ImageColor.getrgb(colour),dtype=float)


def rail(style, preset):
    """Periodic lengthwise grain, with the cross-section shared by long rails and mitres."""
    b=GEOM[preset]["border"]
    y,x=np.mgrid[:b,:64]
    t=(y+.5)/b
    cross=np.array([palette(c) for c in style.RAIL])
    stops=np.array([0,.16,.34,.62,.81,1.])
    face=np.stack([np.interp(t,stops,cross[:,channel]) for channel in range(3)],axis=-1)
    seed=seed_for(style.THEME,preset,"rail")/2**32*6.28
    grain=2*np.sin(x*np.pi/8 + seed + t*3)+1.4*np.sin(x*np.pi/2+t*6)+1.8*np.cos(x*np.pi/16+2*t)
    return np.uint8(np.clip(np.rint(face+grain[:,:,None]),0,255))


def status(style,preset):
    g=GEOM[preset]
    height=g["status"][3]-g["status"][1]
    y,x=np.mgrid[:height,:256]
    base,kind=style.STATUS
    seed=seed_for(style.THEME,preset,"status")
    rng=np.random.default_rng(seed)
    phase=rng.uniform(0,6.28)
    angle=x*(2*np.pi/256)
    broad=2.8*np.cos(5*angle+y*.21+phase)+2*np.sin(17*angle-y*.37)
    if kind=="wood":
        broad+=2.8*np.cos(y*.94+np.sin(4*angle+phase)*1.5)
    elif kind=="cloth":
        broad+=1.5*np.cos(x*np.pi+y*.7)+1.6*np.sin(y*1.7)
    elif kind=="stone":
        broad+=1.5*np.cos(13*angle+y*.9+np.sin(5*angle))
    else:
        broad+=2*np.sin(7*angle+y*.64)
    rgb=palette(base)+ (broad+rng.normal(0,.9,x.shape))[...,None]
    style.status_detail(rgb,x,y,height,preset)
    return np.uint8(np.clip(np.rint(rgb),0,255))


def new_paint(style,preset,size,name,right=False):
    return Painting(*size,preset,seed_for(style.THEME,preset,name),style.COLOURS,right=right)


def stud(style,preset,side):
    y,x=np.mgrid[:side,:side]
    u=(x+.5-side/2)/(side/2)
    v=(y+.5-side/2)/(side/2)
    z=np.sqrt(np.clip(1-u*u-v*v,0,1))
    normal=np.clip(-.52*u-.65*v+.53*z,-1,1)
    colour=palette(style.STUD)
    body=colour*(.46+.68*(normal+1)/2)[:,:,None]
    body+=(np.maximum(0,normal)**10*80 - (u*u+v*v)**3*27)[:,:,None]
    return np.uint8(np.clip(body,0,255))


def corner_art(style,preset,side):
    g=GEOM[preset]
    x,y,right,_=map(int,g["desired_surround_outer"])
    w=x if side=="left" else g["screen"][0]-right
    h=g["surface_bounds"]["split"]-y
    p=new_paint(style,preset,(w,h),"end_"+side,right=side=="right")
    style.corner(p)
    return p.image


def parts(style, preset, corners):
    theme=style.THEME
    g=GEOM[preset]
    b=g["border"]
    width=g["screen"][0]
    split=g["surface_bounds"]["split"]
    cap=g["part_sizes"]["cap"]
    sy=g["status"][1]-split
    rim=rail(style,preset)
    strip=status(style,preset)
    post_width=2*b+2
    p=new_paint(style,preset,(post_width,sy-2*b),"post")
    style.post(p)
    post=np.array(p.image.convert("RGB"))
    directory=runtime.APPEARANCE/"Themes"/theme/"Parts"/preset
    for name,size in SIZES[preset].items():
        if name=="deck_crest":
            continue
        w,h=size["width"],size["height"]
        alpha=original_alpha(theme,preset,name)
        paint=np.zeros((*alpha.shape,4),dtype="uint8")
        pixels=paint[:h,:w]
        pixels[:,:,3]=alpha[:h,:w]
        ys,xs=np.mgrid[:h,:w]
        world_x=xs+(cap if name.endswith("fill") else width-cap if name.endswith("cap_right") else 0)
        if name.startswith("band_"):
            ribbon_y=g["ribbon"][1]-g["surface_bounds"]["top"]
            pixels[:ribbon_y,:,3]=0
            pixels[ribbon_y:h-b,:,3]=88
            pixels[h-b:,:,3]=255
            pixels[ribbon_y:h-b,:,:3]=palette(style.RAIL[3])
            pixels[h-b:,:,:3]=rim[ys[h-b:]-h+b,world_x[h-b:]%64]
        elif name.startswith(("deck_fill","deck_cap")):
            pixels[:,:,:3]=palette(style.CHAT)
            pixels[:b,:,:3]=rim[ys[:b],world_x[:b]%64]
            pixels[sy-b:sy,:,:3]=rim[sy-1-ys[sy-b:sy],world_x[sy-b:sy]%64]
            if name!="deck_fill":
                left=name.endswith("left")
                wall=slice(0,b) if left else slice(w-b,w)
                cross=xs[b:sy-b,wall] if left else w-1-xs[b:sy-b,wall]
                pixels[b:sy-b,wall,:3]=rim[cross,ys[b:sy-b,wall]%64]
            pixels[sy:,:,3]=255
            pixels[sy:,:,:3]=strip[ys[sy:]-sy,world_x[sy:]%256]
        elif name=="deck_joint":
            pad=(w-post_width)//2
            pixels[:b,:,:3]=rim[ys[:b],0]
            pixels[sy-b:sy,:,:3]=rim[sy-1-ys[sy-b:sy],0]
            pixels[b:sy-b,pad:pad+post_width,:3]=post
            pixels[sy:]=0
        elif name=="rivet":
            pixels[:,:,:3]=stud(style,preset,w)
        elif name.startswith("surround"):
            u=w-1-xs if name.endswith(("right","tr","br")) else xs
            v=h-1-ys if name.endswith(("bottom","bl","br")) else ys
            if "corner" in name:
                pixels[:,:,:3]=rim[np.minimum(u,v),0]
            elif name.endswith(("top","bottom")):
                pixels[:,:,:3]=rim[v,xs%64]
            else:
                pixels[:,:,:3]=rim[u,ys%64]
        paint[paint[:,:,3]==0]=0
        image=Image.fromarray(paint)
        if name.startswith("band_cap"):
            side=name.removeprefix("band_cap_")
            source=corners[side]
            origin=0 if side=="left" else source.width-cap
            hh=g["ribbon"][1]-g["desired_surround_outer"][1]
            image.alpha_composite(source.crop((origin,0,origin+cap,hh)),(0,h-source.height))
        write(directory/(name+".tga"),runtime.hud_parts.tga_bytes(image))


def product_position(entry,g):
    anchor=entry["anchor"]
    dx,dy=entry["offset"]
    if anchor.startswith("end_"):
        x=g["screen"][0] if anchor.endswith("right") else 0
        y=g["surface_bounds"]["split"]
    else:
        i=int(re.fullmatch(r"divider([1-4])_(?:top|foot)",anchor)[1])-1
        x=g["joints"][i]
        y=g["status"][1] if anchor.endswith("_foot") else g["surface_bounds"]["split"]
    return int(x+dx),int(y+dy)


def ornament(theme,preset,name,image,offset):
    w,h=image.size
    canvas=Image.new("RGBA",(1<<(w-1).bit_length(),1<<(h-1).bit_length()))
    canvas.paste(image)
    path=Path("Themes")/theme/"Ornaments"/preset/(name+".tga")
    write(runtime.APPEARANCE/path,runtime.hud_parts.tga_bytes(canvas))
    return dict(anchor=name,file=path.as_posix(),width=w,height=h,canvas=list(canvas.size),offset=offset)


def ornaments(style,preset,corners,out):
    g=GEOM[preset]
    b=g["border"]
    cap=g["part_sizes"]["cap"]
    split=g["surface_bounds"]["split"]
    y0=int(g["desired_surround_outer"][1])
    entries=[]
    for side,source in corners.items():
        local=np.array(source)
        w,h=source.size
        col=0 if side=="left" else w-cap
        local[:g["ribbon"][1]-y0,col:col+cap]=0
        image=Image.fromarray(local)
        limit=min(w,LIMITS[preset])
        edge=0 if side=="left" else w-limit
        name="end_"+side
        entries.append(ornament(style.THEME,preset,name,image.crop((edge,0,edge+limit,h)),
                                [0 if side=="left" else -limit,y0-split]))
        if w>limit:
            bounds=(limit,0,w,h) if side=="left" else (0,0,w-limit,h)
            save_image(out/f"{preset}-proposal-join-{side}.png",image.crop(bounds))
    for i in range(4):
        for loc in ("top","foot"):
            w=2*round(style.DIVIDER_SPAN*b/2)
            if loc=="top":
                y=int(g["desired_surround_outer"][3])
                h=split+b+max(3,b//2)-y
                offset=y-split
            else:
                h=2*b
                y=g["status"][1]-h
                offset=-h
            name=f"divider{i+1}_{loc}"
            p=new_paint(style,preset,(w,h),name)
            style.trim(p,loc)
            pixels=np.array(p.image)
            # The shaft may project into the joint, only the moulding can
            # spread sideways below the bar or along the lower rail.
            start=(w-(2*b+2))//2
            restricted=slice(split+b-y,h) if loc=="top" else slice(0,h-b)
            pixels[restricted,:start]=0
            pixels[restricted,start+2*b+2:]=0
            entries.append(ornament(style.THEME,preset,name,Image.fromarray(pixels),[-w//2,offset]))
    return entries


def actual_parts(theme,preset):
    g=GEOM[preset]
    top=g["surface_bounds"]["top"]
    w,h=g["screen"]
    layer=Image.new("RGBA",(w,h-top))
    placed,_,_=runtime.runtime(theme,preset)
    def order(item):
        return (item["frame"]=="DevilForever_CompositionSurround",
                {"BACKGROUND":0,"BORDER":1,"ARTWORK":2}[item["layer"]],item["sublevel"])
    @lru_cache(maxsize=None)
    def piece(name):
        errors,im=runtime.hud_parts.read_tga(runtime.APPEARANCE/f"Themes/{theme}/Parts/{preset}/{name}.tga")
        if errors: raise ValueError(errors)
        return im
    for item in sorted(placed,key=order):
        im=piece(item["part"])
        u0,u1,v0,v1=item["coords"]
        box=tuple(round(k) for k in (u0*im.width,v0*im.height,u1*im.width,v1*im.height))
        if (box[2]-box[0],box[3]-box[1])!=(item["width"],item["height"]):
            raise ValueError(f"non-native Lua placement: {item}")
        layer.alpha_composite(im.crop(box),(int(item["x"]),int(item["y"])-top))
    return layer


def complete_layer(theme,preset,entries,out):
    g=GEOM[preset]
    top=g["surface_bounds"]["top"]
    actual=actual_parts(theme,preset)
    layer=actual.copy()
    for entry in entries:
        errors,im=runtime.hud_parts.read_tga(runtime.APPEARANCE/entry["file"])
        if errors: raise ValueError(errors)
        x,y=product_position(entry,g)
        layer.alpha_composite(im.crop((0,0,entry["width"],entry["height"])),(x,y-top))
    if preset!="fhd":
        for side in ("left","right"):
            im=Image.open(out/f"{preset}-proposal-join-{side}.png").convert("RGBA")
            if theme=="alliance":
                source=next(s for s in json.loads((out/"sources.json").read_text(encoding="utf8")) if s["preset"]==preset)
                pos=next(p for p in source["proposals"] if p["side"]==side)
                x,y=pos["x"],pos["y"]
            else:
                x=LIMITS[preset] if side=="left" else g["desired_surround_outer"][2]
                y=g["desired_surround_outer"][1]
            layer.alpha_composite(im,(int(x),int(y)-top))
    return actual,layer


def previews(theme,preset,entries,out,source,guide=None):
    g=GEOM[preset]
    top,split=g["surface_bounds"]["top"],g["surface_bounds"]["split"]
    b=g["border"]
    actual,layer=complete_layer(theme,preset,entries,out)
    if guide is not None:
        board=guide.convert("RGBA")
        board.alpha_composite(layer)
        save_image(ART/theme/f"{preset}-paint.png",board.convert("RGB"))
    if preset=="uhd":
        base=Image.new("RGBA",actual.size,"#33373a")
        base.alpha_composite(actual)
        save_image(out/"uhd-parts-dark.png",base.convert("RGB"))
    frame=ImageOps.fit(source.crop(gameplay.WALL),layer.size,Image.Resampling.LANCZOS).convert("RGBA")
    frame.alpha_composite(layer)
    normal=Image.open(runtime.ONYX).convert("RGBA").crop((8,8,120,120))
    size=runtime.parts.GEOMETRY[preset]["pixels"]
    normal=normal.resize((size,size),Image.Resampling.BILINEAR)
    pen=ImageDraw.Draw(frame)
    for row in runtime.parts.GEOMETRY[preset]["visible"]:
        for n in range(12):
            x,y=int(row["x1"]+n*(size+2)),int(row["y1"])-top
            pen.rectangle((x,y,x+size-1,y+size-1),fill="#2b3035")
            frame.alpha_composite(normal,(x,y))
    frame=frame.convert("RGB")
    gameplay.add_demo_content(frame,source,g,preset,Path("C:/Windows/Fonts/malgun.ttf"))
    save_image(out/f"{preset}-gameplay-sample.png",frame)
    if preset=="uhd":
        x1,y1,x2,_=map(int,g["desired_surround_outer"])
        for side,left,right in (("left",0,x1+12*b),("right",x2-12*b,g["screen"][0])):
            save_image(out/f"uhd-corner-{side}-1x.png",frame.crop((left,y1-top-2*b,right,split-top+6*b)))
        cx=g["joints"][0]
        save_image(out/"uhd-divider-1x.png",frame.crop((cx-7*b,g["ribbon"][1]-top,cx+7*b,g["status"][3]-top)))


def capture(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=gameplay.CAPTURE_HASH:
        raise ValueError(f"background does not match the registered gameplay capture: {path}")
    return Image.open(path).convert("RGB")


def build(style):
    parser=argparse.ArgumentParser(description=style.__doc__)
    parser.add_argument("--capture",type=Path,default=CAPTURE)
    args=parser.parse_args()
    source=capture(args.capture)
    theme=style.THEME
    if theme in ("devil","orc","tauren","alliance") or theme not in runtime.hud_parts.THEMES:
        raise ValueError(theme)
    shared=HERE/"ornaments.json"
    manifest=json.loads(shared.read_text(encoding="utf8"))
    out=output_for(theme)
    entries={}
    for preset in ("fhd","qhd","uhd"):
        guide=native_guide(preset)
        save_image(ART/f"{preset}-guide.png",guide)
        corners={side:corner_art(style,preset,side) for side in ("left","right")}
        parts(style,preset,corners)
        entries[preset]=ornaments(style,preset,corners,out)
        previews(theme,preset,entries[preset],out,source,guide)
        print(f"{theme} {preset}: 16 native parts, {len(entries[preset])} ornaments, native guide and gameplay preview")
    manifest["themes"][theme]=entries
    write_json(shared,manifest)
