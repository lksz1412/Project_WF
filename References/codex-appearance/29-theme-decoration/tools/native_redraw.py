"""Pack original same-preset ImageGen atlases into frozen parts and preview Lua Apply."""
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

from native_paint import Atlas
from chat_top_rail import extend, horizontal_corners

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


def atlas_path(theme, preset):
    family = "faction-redraw" if theme in ("horde", "alliance") else "race-redraw"
    return HERE / "artwork" / family / theme / ("round1-"+preset+"-paint.png")


def baseline_image(theme, preset, name, revision="9313a13a"):
    path=f"Collection/AddOns/DevilForever_Appearance/Themes/{theme}/Parts/{preset}/{name}.tga"
    raw=subprocess.check_output(["git","-C",str(ROOT),"show",revision+":"+path])
    return Image.open(io.BytesIO(raw)).convert("RGBA")


def parts_from_atlas(theme, preset, chat, atlas, corners):
    g=GEOM[preset]
    b=g["border"]
    width=g["screen"][0]
    cap=g["part_sizes"]["cap"]
    sy=g["status"][1]-g["surface_bounds"]["split"]
    rim=atlas.strip("rail",b,64)
    strip=atlas.strip("status",g["status"][3]-g["status"][1],256,join_status=theme not in ("horde","alliance"))
    rgb=ImageColor.getrgb(chat) if isinstance(chat,str) else tuple(chat)
    post=atlas.upright(2*b+2,sy-2*b)
    stud=atlas.rivet(g["part_sizes"]["rivet"])
    phases=[(x-b-2)%64 for x in g["joints"]]+[(x+b+1)%64 for x in g["joints"]]
    phase=min(range(64),key=lambda k:max(float(np.abs(rim[:,k].astype(float)-rim[:,x]).mean()) for x in phases))
    atlas.record["joint_rim_phase"]=phase
    sample=rim.astype(float)
    joint_width=2*b+2
    joint_face=np.repeat(rim[:,phase:phase+1],joint_width,axis=1)
    variation=np.abs(sample-np.roll(sample,1,axis=1)).mean(axis=(0,2))
    boundary_error=max(np.abs(sample[:,phase]-sample[:,x]).mean() for x in phases)
    if boundary_error > 2*np.median(variation)+8:
        # One joint is displayed at four different phases. Fit its two edges
        # separately when a single texel column cannot continue all four rails.
        edges=[]
        for offsets in (phases[:4],phases[4:]):
            neighbours=sample[:,offsets]
            candidates=(neighbours.mean(axis=1),np.median(neighbours,axis=1),
                        (neighbours.min(axis=1)+neighbours.max(axis=1))/2)
            edges.append(min(candidates,key=lambda edge:np.abs(neighbours-edge[:,None]).mean(axis=(0,2)).max()))
        mix=np.linspace(0,1,joint_width)[None,:,None]
        joint_face=np.rint(edges[0][:,None]*(1-mix)+edges[1][:,None]*mix).astype("uint8")
        atlas.record["joint_rim_edges"]={"left_phases":phases[:4],"right_phases":phases[4:]}
    images={}
    for name,size in SIZES[preset].items():
        if name=="deck_crest":
            images[name]=baseline_image(theme,preset,name)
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
            pixels[ribbon_y:h-b,:,:3]=rim[-1,world_x[ribbon_y:h-b]%64]
            pixels[h-b:,:,:3]=rim[ys[h-b:]-h+b,world_x[h-b:]%64]
        elif name.startswith(("deck_fill","deck_cap")):
            pixels[:,:,:3]=rgb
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
            pad=(w-(2*b+2))//2
            pixels[:b,pad:pad+joint_width,:3]=joint_face
            pixels[sy-b:sy,pad:pad+joint_width,:3]=joint_face[::-1]
            pixels[b:sy-b,pad:pad+2*b+2,:3]=post
            pixels[sy:]=0
        elif name=="rivet":
            pixels[:,:,:3]=stud
        elif name.startswith("surround"):
            u=w-1-xs if name.endswith(("right","tr","br")) else xs
            v=h-1-ys if name.endswith(("bottom","bl","br")) else ys
            if "corner" in name:
                outer=g["desired_surround_outer"]
                horizontal=int(outer[2]-outer[0]-2*b-1)%64 if name.endswith(("tr","br")) else 0
                vertical=int(outer[3]-outer[1]-2*b-1)%64 if name.endswith(("bl","br")) else 0
                pixels[:,:,:3]=rim[np.minimum(u,v),np.where(u>=v,horizontal,vertical)]
            elif name.endswith(("top","bottom")):
                pixels[:,:,:3]=rim[v,xs%64]
            else:
                pixels[:,:,:3]=rim[u,ys%64]
        paint[paint[:,:,3]==0]=0
        image=Image.fromarray(paint)
        if name.startswith("band_cap"):
            side=name.removeprefix("band_cap_")
            art=corners[side]
            origin=0 if side=="left" else art.width-cap
            hh=g["ribbon"][1]-(g["surface_bounds"]["split"]-art.height)
            image.alpha_composite(art.crop((origin,0,origin+cap,hh)),(0,h-art.height))
        images[name]=image
    return images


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


def packed_ornament(theme,preset,name,image,offset):
    w,h=image.size
    canvas=Image.new("RGBA",(1<<(w-1).bit_length(),1<<(h-1).bit_length()))
    canvas.paste(image)
    entry=dict(anchor=name,file=f"Themes/{theme}/Ornaments/{preset}/{name}.tga",width=w,height=h,canvas=list(canvas.size),offset=offset)
    return entry,canvas


def ornaments_from_atlas(theme,preset,corners,atlas,dividers=True,deck_fill=None):
    g=GEOM[preset]
    b,cap=g["border"],g["part_sizes"]["cap"]
    split=g["surface_bounds"]["split"]
    y0=split-corners["left"].height
    entries,images,proposals=[],{},{}
    registrations=[]
    for side,source in corners.items():
        local=np.array(source)
        w,h=source.size
        col=0 if side=="left" else w-cap
        local[:g["ribbon"][1]-y0,col:col+cap]=0
        image=Image.fromarray(local)
        limit=min(w,LIMITS[preset])
        edge=0 if side=="left" else w-limit
        entry,canvas=packed_ornament(theme,preset,"end_"+side,image.crop((edge,0,edge+limit,h)),[0 if side=="left" else -limit,y0-split])
        entries.append(entry)
        images[entry["anchor"]]=canvas
        if w>limit:
            bounds=(limit,0,w,h) if side=="left" else (0,0,w-limit,h)
            filename=f"{preset}-proposal-join-{side}.png"
            proposals[filename]=image.crop(bounds)
            registrations.append(dict(file=filename,side=side,x=limit if side=="left" else int(g["desired_surround_outer"][2]),y=y0,width=w-limit,height=h))
    if dividers:
        for i in range(4):
            for loc in ("top","foot"):
                w=6*b
                if loc=="top" and deck_fill is not None:
                    w, h = 2*b+2, 3*b
                    y, offset = split, 0
                    head = Image.new("RGBA", (w,h))
                    phase = (np.arange(w)+g["joints"][i]-w//2-cap) % g["part_sizes"]["fill"]
                    head.paste(Image.fromarray(np.asarray(deck_fill)[:b,phase]), (0,0))
                    head.paste(atlas.finial(loc,w,h-b), (0,b))
                    pixels = np.array(head)
                elif loc=="top":
                    y=int(g["desired_surround_outer"][3])
                    h=split+b+max(3,b//2)-y
                    offset=y-split
                else:
                    h=2*b
                    y=g["status"][1]-h
                    offset=-h
                if loc!="top" or deck_fill is None:
                    pixels=np.array(atlas.finial(loc,w,h))
                start=(w-(2*b+2))//2
                restricted=slice(split+b-y,h) if loc=="top" else slice(0,h-b)
                pixels[restricted,:start]=0
                pixels[restricted,start+2*b+2:]=0
                name=f"divider{i+1}_{loc}"
                entry,canvas=packed_ornament(theme,preset,name,Image.fromarray(pixels),[-w//2,offset])
                entries.append(entry)
                images[name]=canvas
    atlas.record["proposals"]=registrations
    atlas.record["native_ornament_placements"]=[dict(anchor=e["anchor"],position=list(product_position(e,g)),drawn=[e["width"],e["height"]]) for e in entries]
    return entries,images,proposals


def pack_imagegen_preset(theme,preset,chat,source=None,shoulder_source=None,atlas=None,corners=None):
    atlas=Atlas(source or atlas_path(theme,preset),preset,cells=("left","right") if theme=="alliance" else None) if atlas is None else atlas
    g=GEOM[preset]
    w=int(g["desired_surround_outer"][0])
    h=g["surface_bounds"]["split"]-int(g["desired_surround_outer"][1])
    if corners is None:
        automatic_shoulders=atlas_path(theme,preset).with_name(f"round1-{preset}-shoulders.png")
        if shoulder_source is None and automatic_shoulders.is_file():
            shoulder_source=automatic_shoulders
        shoulders=Atlas(shoulder_source,preset,cells=("left","right")) if shoulder_source is not None else atlas
        if theme in ("horde","alliance"):
            corners={side:shoulders.shoulder(side,w,h,g["border"],solid_socket=theme=="alliance") for side in ("left","right")}
        else:
            top = g["surface_bounds"]["top"]
            corners = {}
            for side in ("left","right"):
                artwork=shoulders.shoulder(side,w,g["ribbon"][1]-top,g["border"],seat_socket=True,
                                           keep_inner_detail=theme!="human")
                canvas=Image.new("RGBA",(w,g["surface_bounds"]["split"]-top))
                canvas.paste(artwork)
                corners[side]=canvas
        if shoulder_source is not None:
            atlas.record["shoulder_source"]=shoulders.record
    if theme=="alliance":
        images={name:baseline_image(theme,preset,name,"2ed5e5f5") for name in SIZES[preset]}
        before={name:np.array(image) for name,image in images.items()}
        rgb=ImageColor.getrgb(chat) if isinstance(chat,str) else tuple(chat)
        for name,image in list(images.items()):
            pixels=np.array(image)
            if name in ("deck_fill","deck_cap_left","deck_cap_right"):
                pixels[pixels[:,:,3]==92,:3]=rgb
            if name.startswith("band_cap"):
                ribbon_y=g["ribbon"][1]-g["surface_bounds"]["top"]
                pixels[:ribbon_y]=0
            images[name]=Image.fromarray(pixels)
        for side,art in corners.items():
            cap=g["part_sizes"]["cap"]
            x=0 if side=="left" else art.width-cap
            hh=g["ribbon"][1]-int(g["desired_surround_outer"][1])
            images["band_cap_"+side].alpha_composite(art.crop((x,0,x+cap,hh)),(0,g["part_sizes"]["band"]-art.height))
        preserved={}
        for name,image in images.items():
            allowed=np.zeros(before[name].shape[:2],dtype=bool)
            if name in ("deck_fill","deck_cap_left","deck_cap_right"):
                allowed=before[name][:,:,3]==92
            elif name.startswith("band_cap"):
                allowed[:g["ribbon"][1]-g["surface_bounds"]["top"],:g["part_sizes"]["cap"]]=True
            different=np.any(np.asarray(image)!=before[name],axis=2)
            outside=int(np.count_nonzero(different & ~allowed))
            if outside:
                raise ValueError(f"Alliance {preset} {name}: {outside} changed pixels outside shoulder/pane ownership")
            preserved[name]=dict(changed_pixels=int(different.sum()),changed_outside_allowed_pixels=outside)
        atlas.record["alliance_preservation"]=preserved
        entries,ornaments,proposals=ornaments_from_atlas(theme,preset,corners,atlas,dividers=False)
        atlas.record["preserved_product_revision"]="2ed5e5f5"
    else:
        images=parts_from_atlas(theme,preset,chat,atlas,corners)
        if theme!="horde":
            horizontal_corners(images,g)
            corners={side:extend(canvas,(0 if side=="left" else int(g["desired_surround_outer"][2]),
                                         g["surface_bounds"]["split"]-canvas.height),g,images["surround_edge_bottom"])
                     for side,canvas in corners.items()}
        entries,ornaments,proposals=ornaments_from_atlas(theme,preset,corners,atlas,
                                                        deck_fill=images["deck_fill"] if theme!="horde" else None)
    atlas.record["chat_background_rgba"]=list(ImageColor.getrgb(chat) if isinstance(chat,str) else chat)+[92]
    return dict(parts=images,entries=entries,ornaments=ornaments,proposals=proposals,corners=corners,record=atlas.record)


def actual_parts(theme,preset,appearance_root=None,layout_theme=None):
    g=GEOM[preset]
    top=g["surface_bounds"]["top"]
    w,h=g["screen"]
    layer=Image.new("RGBA",(w,h-top))
    placed,_,_=runtime.runtime(layout_theme or theme,preset)
    appearance_root=runtime.APPEARANCE if appearance_root is None else appearance_root
    def order(item):
        return (item["frame"]=="DevilForever_CompositionSurround",
                {"BACKGROUND":0,"BORDER":1,"ARTWORK":2}[item["layer"]],item["sublevel"])
    @lru_cache(maxsize=None)
    def piece(name):
        errors,im=runtime.hud_parts.read_tga(appearance_root/f"Themes/{theme}/Parts/{preset}/{name}.tga")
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


def complete_layer(theme,preset,entries,out,appearance_root=None,layout_theme=None):
    g=GEOM[preset]
    top=g["surface_bounds"]["top"]
    appearance_root=runtime.APPEARANCE if appearance_root is None else appearance_root
    actual=actual_parts(theme,preset,appearance_root,layout_theme)
    layer=actual.copy()
    for entry in entries:
        errors,im=runtime.hud_parts.read_tga(appearance_root/entry["file"])
        if errors: raise ValueError(errors)
        x,y=product_position(entry,g)
        layer.alpha_composite(im.crop((0,0,entry["width"],entry["height"])),(x,y-top))
    if preset!="fhd":
        for side in ("left","right"):
            im=Image.open(out/f"{preset}-proposal-join-{side}.png").convert("RGBA")
            mounts = out/"round2-sources.json"
            if theme in ("alliance","horde") and (mounts.is_file() or theme=="alliance"):
                source_file = mounts if mounts.is_file() else out/"sources.json"
                source=next(s for s in json.loads(source_file.read_text(encoding="utf8")) if s["preset"]==preset)
                pos=next(p for p in source["proposals"] if p["side"]==side)
                x,y=pos["x"],pos["y"]
            elif theme=="devil2":
                records=json.loads((out/"weapon-registration.json").read_text(encoding="utf8"))["proposals"][preset]
                pos=next(p for p in records if p["side"]==side)
                x,y=pos["x"],pos["y"]
            elif (out/"native-sources.json").is_file():
                records=json.loads((out/"native-sources.json").read_text(encoding="utf8"))
                pos=next(p for rec in records if rec["preset"]==preset for p in rec["proposals"] if p["side"]==side)
                x,y=pos["x"],pos["y"]
            else:
                x=LIMITS[preset] if side=="left" else g["desired_surround_outer"][2]
                y=g["desired_surround_outer"][1]
            layer.alpha_composite(im,(int(x),int(y)-top))
    return actual,layer


def previews(theme,preset,entries,out,source,guide=None,appearance_root=None,layout_theme=None):
    g=GEOM[preset]
    top,split=g["surface_bounds"]["top"],g["surface_bounds"]["split"]
    b=g["border"]
    actual,layer=complete_layer(theme,preset,entries,out,appearance_root,layout_theme)
    if guide is not None:
        board=guide.convert("RGBA")
        board.alpha_composite(layer)
        save_image(out/f"{preset}-native-paint.png",board.convert("RGB"))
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
        crop_top = y1-2*b
        if theme == "horde":
            end_top = min(product_position(e,g)[1] for e in entries if e["anchor"].startswith("end_"))
            crop_top = min(crop_top, end_top-b)
        elif theme not in ("alliance","devil2","devil"):
            for start, end in ((0,x1), (x2,g["screen"][0])):
                visible = layer.getchannel("A").crop((start,0,end,split-top)).getbbox()
                if visible:
                    crop_top = max(top, min(crop_top, top+visible[1]-b))
        for side,left,right in (("left",0,x1+12*b),("right",x2-12*b,g["screen"][0])):
            save_image(out/f"uhd-corner-{side}-1x.png",frame.crop((left,crop_top-top,right,split-top+6*b)))
        cx=g["joints"][0]
        save_image(out/"uhd-divider-1x.png",frame.crop((cx-7*b,g["ribbon"][1]-top,cx+7*b,g["status"][3]-top)))


def capture(path):
    if hashlib.sha256(path.read_bytes()).hexdigest()!=gameplay.CAPTURE_HASH:
        raise ValueError(f"background does not match the registered gameplay capture: {path}")
    return Image.open(path).convert("RGB")


def build_imagegen(theme,chat,*,output=None,appearance=None,presets=("fhd","qhd","uhd"),capture_path=None,render=True,shoulder_sources=None,pack_preset=None,source_record_name="native-sources.json"):
    if theme in ("devil","orc","tauren") or theme not in runtime.hud_parts.THEMES:
        raise ValueError("protected or unknown theme: "+theme)
    out=Path(output) if output is not None else output_for(theme)
    destination=Path(appearance) if appearance is not None else (out/"appearance" if output is not None else runtime.APPEARANCE)
    packed={preset:pack_imagegen_preset(theme,preset,chat,shoulder_source=shoulder_sources.get(preset) if shoulder_sources is not None else None) if pack_preset is None else pack_preset(theme,preset,chat) for preset in presets}
    shared=HERE/"ornaments.json"
    manifest=json.loads(shared.read_text(encoding="utf8"))
    entries=dict(manifest["themes"].get(theme,{}))
    records=[]
    for preset,pack in packed.items():
        for name,image in pack["parts"].items():
            path=destination/f"Themes/{theme}/Parts/{preset}/{name}.tga"
            touchup = (preset=="fhd" and name=="deck_joint") or (preset in ("fhd","qhd") and name in ("surround_edge_left","surround_edge_right"))
            if name=="deck_crest" or (theme=="alliance" and not touchup and name not in ("band_cap_left","band_cap_right","deck_fill","deck_cap_left","deck_cap_right","surround_corner_bl","surround_corner_br")):
                relative=f"Collection/AddOns/DevilForever_Appearance/Themes/{theme}/Parts/{preset}/{name}.tga"
                revision="2ed5e5f5" if theme=="alliance" else "9313a13a"
                write(path,subprocess.check_output(["git","-C",str(ROOT),"show",revision+":"+relative]))
            else:
                write(path,runtime.hud_parts.tga_bytes(image))
        for name,image in pack["ornaments"].items():
            write(destination/f"Themes/{theme}/Ornaments/{preset}/{name}.tga",runtime.hud_parts.tga_bytes(image))
        for name,image in pack["proposals"].items():
            save_image(out/name,image)
        for side,image in pack["corners"].items():
            save_image(out/f"{preset}-registered-shoulder-{side}.png",image)
        entries[preset]=pack["entries"]
        records.append(pack["record"])
        save_image(out/f"{preset}-guide.png",native_guide(preset))
    write_json(out/source_record_name,records)
    if theme=="alliance":
        legacy=json.loads((output_for(theme)/"sources.json").read_text(encoding="utf8"))
        for record in records:
            target=next(row for row in legacy if row["preset"]==record["preset"])
            target["proposals"]=record["proposals"]
            target[record.get("registration_name","round1_shoulders")]=dict(source=record["source"],source_sha256=record["source_sha256"],provenance=source_record_name)
        write_json(out/"sources.json",legacy)
    if theme=="horde" and output is None and destination==runtime.APPEARANCE:
        manifest=json.loads(shared.read_text(encoding="utf8"))
    manifest["themes"][theme]=entries
    write_json(shared if output is None and destination==runtime.APPEARANCE else out/"ornaments.json",manifest)
    if render:
        background=capture(Path(capture_path) if capture_path is not None else CAPTURE)
        original=runtime.APPEARANCE
        try:
            runtime.APPEARANCE=destination
            for preset in presets:
                previews(theme,preset,entries[preset],out,background,native_guide(preset))
        finally:
            runtime.APPEARANCE=original
    print(f"PACKED {theme} presets={len(packed)} original_ImageGen=True procedural_decoration=False")
    return dict(output=out,appearance=destination,records=records,entries=entries)


def build(style):
    return build_imagegen(style.THEME,style.CHAT)
