"""Pack independent Devil paintings into frozen HUD parts and render actual Lua placements."""
import argparse
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

REFERENCE = Path(__file__).resolve().parents[1]
ROOT = REFERENCE.parents[2]
HERE = REFERENCE / "devil-redraw"
ARTWORK = REFERENCE / "artwork/devil-redraw"
sys.path.insert(0, str(REFERENCE.parent / "28-devil-structure/tools"))
import final_runtime as runtime

APPEARANCE = runtime.APPEARANCE
GEOMETRY = json.loads((REFERENCE / "geometry.json").read_text(encoding="utf8"))["presets"]
PARTS = runtime.hud_parts.load_parts()
SIZES = runtime.hud_parts.spec(PARTS)
PRESETS = ("fhd", "qhd", "uhd")
LIMITS = dict(fhd=160, qhd=214, uhd=320)
RESAMPLE = Image.Resampling.LANCZOS
CHAT_BACKGROUND = (17, 19, 20)
THEME = "devil"


def configure(theme="devil"):
    """Select independent art, masks and output without changing the default Devil entry point."""
    global THEME, HERE, ARTWORK, CHAT_BACKGROUND
    if theme not in ("devil", "horde", "alliance"):
        raise ValueError(theme)
    THEME = theme
    HERE = REFERENCE / ("devil-redraw" if theme == "devil" else "faction-redraw/" + theme)
    ARTWORK = REFERENCE / "artwork" / ("devil-redraw" if theme == "devil" else "faction-redraw/" + theme)
    CHAT_BACKGROUND = {"devil": (17, 19, 20), "horde": (26, 15, 11), "alliance": (11, 20, 34)}[theme]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def frozen_alpha(preset, name):
    path = f"Collection/AddOns/DevilForever_Appearance/Themes/{THEME}/Parts/{preset}/{name}.tga"
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", "9313a13a:" + path])
    with Image.open(io.BytesIO(data)) as source:
        return source.getchannel("A")


def write_tga(path, image):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(runtime.hud_parts.tga_bytes(image))
    errors, actual = runtime.hud_parts.read_tga(path)
    assert not errors and actual.tobytes() == image.tobytes(), str(path)


def bbox(source, box, threshold=150):
    scale = (source.width / 1536, source.height / 1024)
    box = tuple(round(v * scale[i % 2]) for i, v in enumerate(box))
    cut = source.crop(box)
    mask = cut.getchannel("A").point(lambda a: 255 if a >= threshold else 0)
    found = mask.getbbox()
    if found is None:
        raise ValueError("empty painting cell " + str(box))
    return (box[0] + found[0], box[1] + found[1], box[0] + found[2], box[1] + found[3])


def scale_to(source, axis, extent, fits, label):
    scale=extent/(source.width if axis=="x" else source.height)
    size=(max(1,round(source.width*scale)),max(1,round(source.height*scale)))
    fits.append(dict(label=label,source_size=list(source.size),uniform_scale=scale,resized_size=list(size),rounding_error=[size[0]-source.width*scale,size[1]-source.height*scale]))
    return source.resize(size,RESAMPLE)


def periodic(source, width):
    """Keep the painted transverse bevel; finish both repeat ends in the same material."""
    assert source.width>=width,(source.size,width)
    start=(source.width-width)//2
    pixels = np.array(source.convert("RGB").crop((start,0,start+width,source.height)), dtype=float)
    # A short wrap blend removes a cut in the source crop, without repeating an endpoint.
    reach = min(8, width // 4)
    edge = (pixels[:, 0] + pixels[:, -1]) / 2
    for x in range(reach):
        t = (x + .5) / reach
        weight = (1 - t) ** 2
        pixels[:, x] = pixels[:, x] * (1 - weight) + edge * weight
        pixels[:, -1-x] = pixels[:, -1-x] * (1 - weight) + edge * weight
    return np.clip(np.rint(pixels), 0, 255).astype("uint8")


def extend_post(source, width, height, fits, label):
    scaled=scale_to(source,"x",width,fits,label)
    pixels=np.array(scaled.convert("RGB"));edge=min(max(1,width//2),max(1,(len(pixels)-2)//4))
    if THEME=="alliance":
        upper=max(1,round(len(pixels)*.28));lower=max(1,round(len(pixels)*.32))
        shaft_start=round(len(pixels)*.35);shaft_end=round(len(pixels)*.65)
        if upper+lower>height or shaft_end<=shaft_start:
            raise ValueError("post end faces do not fit: "+label)
        shaft=pixels[shaft_start:shaft_end].copy().astype(float)
        reach=min(5,len(shaft)//3);joint=(shaft[0]+shaft[-1])/2
        for y in range(reach):
            weight=(1-(y+.5)/reach)**2
            shaft[y]=shaft[y]*(1-weight)+joint*weight
            shaft[-1-y]=shaft[-1-y]*(1-weight)+joint*weight
        shaft=np.clip(np.rint(shaft),0,255).astype("uint8")
        middle=shaft[np.arange(height-upper-lower)%len(shaft)]
        fits[-1]["preserved_end_rows"]=[upper,lower]
        fits[-1]["repeated_shaft_rows"]=[shaft_start,shaft_end]
        return np.concatenate((pixels[:upper],middle,pixels[-lower:]))
    if height<=len(pixels):
        # Preserve both original end faces and cut only the intervening shaft length.
        middle=max(0,height-2*edge)
        return np.concatenate((pixels[:edge],pixels[edge:edge+middle],pixels[-edge:]))[:height]
    shaft=pixels[edge:-edge].copy().astype(float)
    reach=min(5,len(shaft)//3);joint=(shaft[0]+shaft[-1])/2
    for y in range(reach):
        weight=(1-(y+.5)/reach)**2
        shaft[y]=shaft[y]*(1-weight)+joint*weight;shaft[-1-y]=shaft[-1-y]*(1-weight)+joint*weight
    shaft=np.clip(np.rint(shaft),0,255).astype("uint8")
    middle=shaft[np.arange(height-2*edge)%len(shaft)]
    return np.concatenate((pixels[:edge],middle,pixels[-edge:]))


def support(source, cell, native_width, native_height):
    box = bbox(source, cell, 220)
    art = source.crop(box)
    alpha = np.array(art.getchannel("A"))
    alpha[alpha < 8] = 0
    art.putalpha(Image.fromarray(alpha))
    scaled_height = round(art.height * native_width / art.width)
    art = art.resize((native_width, scaled_height), RESAMPLE)
    # Only the small top margin is finished; the painting is never warped to the target box.
    trim = max(0, scaled_height - native_height)
    if trim > 4:
        raise ValueError(f"support needs excessive trim: {scaled_height} -> {native_height}")
    if trim:
        art = art.crop((0, trim, native_width, scaled_height))
    clean=np.array(art);clean[clean[:,:,3]==0]=0;art=Image.fromarray(clean)
    return art, dict(source_box=list(box), uniform_scale=native_width/(box[2]-box[0]),
                     scaled_size=[native_width, scaled_height], top_edge_trim=trim, size=list(art.size))


def materials(source, preset):
    b = GEOMETRY[preset]["border"]
    boxes = {"rail": bbox(source, (45,535,1000,670)), "status": bbox(source,(45,690,1000,880)),
             "post": bbox(source,(1030,540,1210,970))}
    if THEME != "alliance":
        boxes["stud"] = bbox(source,(1240,550,1495,900))
    r = boxes["rail"]
    fits=[]
    rail = source.crop((r[0]+8, r[1]+2, r[2]-8, r[3]-2))
    scaled_rail = scale_to(rail,"y",b,fits,"rail")
    rail_lighting = None
    if THEME == "alliance":
        # Remove only the broad lengthwise light spot; retain the painted bevel and grain.
        colour=np.array(scaled_rail.convert("RGB"),dtype=float)
        luminance=colour@np.array([.299,.587,.114])
        smooth=np.stack([np.convolve(np.pad(row,(4,4),mode="reflect"),np.ones(9)/9,mode="valid") for row in luminance])
        grain=np.clip(luminance-smooth,-6,6)
        grain-=grain.mean(axis=1,keepdims=True)
        correction=luminance.mean(axis=1,keepdims=True)+grain-luminance
        colour=np.clip(np.rint(colour+correction[:,:,None]),0,255).astype("uint8")
        scaled_rail=Image.fromarray(colour)
        rail_lighting=[float(correction.min()),float(correction.max())]
    rim = periodic(scaled_rail,64)
    s = boxes["status"]
    status_source = source.crop((s[0]+30,s[1]+5,s[2]-30,s[3]-5))
    v=GEOMETRY[preset]; status_h=v["status"][3]-v["status"][1]
    status = periodic(scale_to(status_source,"y",status_h,fits,"status"),64)
    luminance = status @ np.array([.299,.587,.114])
    colour_range = float(luminance.max()-luminance.min())
    compression = min(1., 38/max(1.,colour_range))
    if compression < 1:
        centre = np.median(status.reshape(-1,3),axis=0)
        status = np.clip(np.rint(centre + (status.astype(float)-centre)*compression),0,255).astype("uint8")
    pixels=np.array(status_source.convert("RGB")).reshape(-1,3)
    median=np.median(pixels,axis=0)
    flat=pixels[np.abs(pixels.astype(float)-median).sum(axis=1).argmin()]
    p=boxes["post"]
    post=source.crop((p[0]+2,p[1]+2,p[2]-2,p[3]-2)).convert("RGB")
    stud = None
    if THEME != "alliance":
        stud=source.crop(boxes["stud"]).convert("RGB")
        square=min(stud.size);cx=(stud.width-square)//2;cy=(stud.height-square)//2;stud=stud.crop((cx,cy,cx+square,cy+square))
    record=dict(crops={k:list(v) for k,v in boxes.items()},status_contrast_scale=compression,fits=fits)
    if rail_lighting is not None:
        record["rail_low_frequency_lighting_correction"]=rail_lighting
    return rim,status,flat,post,stud,record


def produce(preset, appearance, output):
    if THEME == "alliance":
        import alliance_native_pack
        return alliance_native_pack.produce(preset, appearance, output, sys.modules[__name__])
    source_path=ARTWORK/f"{preset}-paint.png"
    source=Image.open(source_path).convert("RGBA")
    v=GEOMETRY[preset]; sizes=v["part_sizes"]; b=sizes["border"]; cap=sizes["cap"]
    width=v["screen"][0]; top=v["surface_bounds"]["top"];split=v["surface_bounds"]["split"]
    band=sizes["band"]; status_y=v["status"][1]-split
    native_width=int(v["desired_surround_outer"][0]);target_h=split-int(v["desired_surround_outer"][1])
    rim,status,flat,post,stud,material_record=materials(source,preset)
    full_support={};support_records={}
    for side,cell in (("left",(0,0,768,515)),("right",(768,0,1536,515))):
        full_support[side],support_records[side]=support(source,cell,native_width,target_h)
        full_support[side].save(output/f"{preset}-support-{side}.png")
    post_width=2*b+2
    fits=material_record["fits"]
    post_pixels=extend_post(post,post_width,status_y-2*b,fits,"divider-post")
    foot_source=post.crop((0,post.height*3//4,post.width,post.height)) if THEME!="alliance" else post.crop((0,round(post.height*.35),post.width,round(post.height*.65)))
    foot_pixels=extend_post(foot_source,post_width,sizes["deck"]-status_y,fits,"divider-foot")
    wall_pixels=extend_post(post,b,status_y-2*b,fits,"outer-wall")
    stud_pixels = None if THEME == "alliance" else np.array(scale_to(stud,"x",sizes["rivet"],fits,"round-stud"))
    seam_columns=[(x-b-2)%64 for x in v["joints"]]+[(x+b+1)%64 for x in v["joints"]]
    joint_phase=min(range(64),key=lambda k:max(float(np.abs(rim[:,k].astype(float)-rim[:,x].astype(float)).mean()) for x in seam_columns))
    if THEME == "horde":
        approved = json.loads((REFERENCE/"devil-redraw/sources.json").read_text(encoding="utf8"))
        joint_phase = next(record["joint_rim_phase"] for record in approved if record["preset"]==preset)
    joint_profile=rim[:,joint_phase]
    if THEME=="alliance":
        faces=rim[:,seam_columns].transpose(1,0,2).astype(float)
        distance=np.abs(faces[:,None]-faces[None,:]).mean(axis=(2,3))
        first,last=np.unravel_index(distance.argmax(),distance.shape)
        joint_profile=np.rint((faces[first]+faces[last])/2).astype("uint8")
        material_record["joint_rim_blend_phases"]=[seam_columns[first],seam_columns[last]]
    cap_ownership={}
    for name in PARTS["required"]:
        spec=SIZES[preset][name];w,h=spec["width"],spec["height"]
        alpha=frozen_alpha(preset,name)
        pixels=np.zeros((alpha.height,alpha.width,4),dtype="uint8");pixels[:,:,3]=np.array(alpha)
        if THEME == "alliance" and name == "rivet":
            pixels[:] = 0
        if THEME == "devil" and name in ("deck_fill","deck_cap_left","deck_cap_right"):
            pixels[status_y:h,:w,3]=255
        if name.startswith("band_"):
            pixels[:,:,3]=0
            pixels[h-b-4:h-b,:w,3]=88;pixels[h-b:h,:w,3]=255
        for y in range(h):
            for x in range(w):
                if not pixels[y,x,3]:continue
                sx=x+(cap if name in ("band_fill","deck_fill") else width-cap if name.endswith("cap_right") else 0)
                colour=flat
                if name.startswith("band_"):
                    colour=rim[y-(h-b),sx%64] if y>=h-b else flat
                elif name.startswith(("deck_fill","deck_cap")):
                    if pixels[y,x,3]==92:
                        colour=CHAT_BACKGROUND
                    if y<b:colour=rim[y,sx%64]
                    elif status_y-b<=y<status_y:colour=rim[status_y-1-y,sx%64]
                    elif y>=status_y:colour=status[y-status_y,sx%64]
                    elif (name=="deck_cap_left" and x<b) or (name=="deck_cap_right" and x>=w-b):colour=wall_pixels[y-b,x%b]
                elif name=="deck_joint":
                    if y<b:colour=joint_profile[y]
                    elif status_y-b<=y<status_y:colour=joint_profile[status_y-1-y]
                    elif y>=status_y:colour=foot_pixels[y-status_y,x-(w-post_width)//2]
                    else:colour=post_pixels[y-b,x-(w-post_width)//2]
                elif name=="rivet":colour=stud_pixels[y,x]
                elif name.startswith("surround_"):
                    xx=w-1-x if name.endswith(("_right","_tr","_br")) else x
                    yy=h-1-y if name.endswith(("_bottom","_bl","_br")) else y
                    if "corner" in name:
                        phase=0
                        if THEME=="alliance":
                            outer=v["desired_surround_outer"]
                            horizontal=int(outer[2]-outer[0]-2*b-1)%64 if name.endswith(("_tr","_br")) else 0
                            vertical=int(outer[3]-outer[1]-2*b-1)%64 if name.endswith(("_bl","_br")) else 0
                            phase=horizontal if xx>=yy else vertical
                        colour=rim[min(xx,yy),phase]
                    elif name.endswith(("_top","_bottom")):colour=rim[yy,x%64]
                    else:colour=rim[xx,y%64]
                pixels[y,x,:3]=colour
        image=Image.fromarray(pixels)
        if name.startswith("band_cap"):
            side="right" if name.endswith("right") else "left";art=full_support[side]
            x0=0 if side=="left" else native_width-cap
            crop=art.crop((x0,0,x0+cap,art.height))
            own=Image.new("RGBA",art.size)
            free_height=max(0,art.height-b-4)
            own.paste(crop.crop((0,0,cap,free_height)),(x0,0))
            cap_ownership[side]=own
            image.alpha_composite(crop.crop((0,0,cap,free_height)),(0,band-art.height))
        write_tga(appearance/f"Themes/{THEME}/Parts/{preset}/{name}.tga",image)
    if THEME != "devil":
        relative = f"Collection/AddOns/DevilForever_Appearance/Themes/{THEME}/Parts/{preset}/deck_crest.tga"
        original = subprocess.check_output(["git", "-C", str(ROOT), "show", "9313a13a:" + relative])
        current = (ROOT / relative).read_bytes()
        assert current == original, "crest changed from fixed original: " + relative
        target = appearance / f"Themes/{THEME}/Parts/{preset}/deck_crest.tga"
        target.write_bytes(current)
    entries=[];proposals=[]
    for side in ("left","right"):
        art=full_support[side];owned=np.array(cap_ownership[side].getchannel("A"))>0
        remaining=np.array(art).copy();remaining[owned]=0
        limit=min(native_width,LIMITS[preset]);x0=0 if side=="left" else native_width-limit
        official=Image.fromarray(remaining).crop((x0,0,x0+limit,art.height))
        canvas=Image.new("RGBA",(1<<(limit-1).bit_length(),1<<(art.height-1).bit_length()))
        canvas.paste(official)
        path=appearance/f"Themes/{THEME}/Ornaments/{preset}/end_{side}.tga";write_tga(path,canvas)
        entries.append(dict(anchor="end_"+side,file=path.relative_to(appearance).as_posix(),width=limit,height=art.height,
                            canvas=list(canvas.size),offset=[0 if side=="left" else -limit,-art.height]))
        extra=native_width-limit
        if extra:
            start=limit if side=="left" else 0
            proposal=Image.fromarray(remaining).crop((start,0,start+extra,art.height))
            filename=f"{preset}-proposal-join-{side}.png";proposal.save(output/filename)
            proposals.append(dict(file=filename,x=limit if side=="left" else width-native_width,
                                  y=split-art.height,width=extra,height=art.height,side=side))
    return entries,dict(preset=preset,source=source_path.relative_to(ROOT).as_posix(),source_sha256=digest(source_path.read_bytes()),
                        supports=support_records,materials=material_record,proposals=proposals,joint_rim_phase=joint_phase,
                        chat_background_rgba=list(CHAT_BACKGROUND)+[92],status_background_alpha=255 if THEME=="devil" else 162)


def actual_layer(preset, appearance=APPEARANCE):
    placed,surround,plan=runtime.runtime(THEME,preset)
    v=GEOMETRY[preset];top=v["surface_bounds"]["top"]
    result=Image.new("RGBA",(v["screen"][0],v["screen"][1]-top))
    ordered=sorted(placed,key=lambda p:(p["frame"]=="DevilForever_CompositionSurround",{"BACKGROUND":0,"BORDER":1,"ARTWORK":2}[p["layer"]],p["sublevel"]))
    for p in ordered:
        errors,art=runtime.hud_parts.read_tga(appearance/f"Themes/{THEME}/Parts/{preset}/{p['part']}.tga")
        assert not errors
        assert abs(p["width"]-(p["coords"][1]-p["coords"][0])*art.width)<1e-6
        assert abs(p["height"]-(p["coords"][3]-p["coords"][2])*art.height)<1e-6
        result.alpha_composite(art.crop((0,0,int(p["width"]),int(p["height"]))),(int(p["x"]),int(p["y"])-top))
    return result,placed,surround,plan


def render_scene(preset, mode="complete", background=None, appearance=APPEARANCE, output=None, buttons=True):
    """Return a footer RGBA image; background may be a full-screen or footer-sized PIL image."""
    output = HERE if output is None else output
    v=GEOMETRY[preset];top=v["surface_bounds"]["top"];split=v["surface_bounds"]["split"]
    layer,placed,surround,plan=actual_layer(preset,appearance)
    if background is None:background=Image.new("RGBA",layer.size,"#33373a")
    background=background.convert("RGBA")
    if background.size==tuple(v["screen"]):background=background.crop((0,top,*v["screen"]))
    assert background.size==layer.size
    result=background.copy();result.alpha_composite(layer)
    if buttons:
        normal=Image.open(runtime.ONYX).convert("RGBA").crop((8,8,120,120))
        p=runtime.parts.GEOMETRY[preset]["pixels"];normal=normal.resize((p,p),Image.Resampling.BILINEAR)
        draw=ImageDraw.Draw(result)
        for row in runtime.parts.GEOMETRY[preset]["visible"]:
            for index in range(12):
                x,y=int(row["x1"]+index*(p+2)),int(row["y1"])-top
                draw.rectangle((x,y,x+p-1,y+p-1),fill=(43,48,53,255));result.alpha_composite(normal,(x,y))
    if mode in ("official","complete"):
        manifest=json.loads((output/"ornaments.json").read_text(encoding="utf8"))
        for e in manifest["themes"][THEME][preset]:
            errors,art=runtime.hud_parts.read_tga(appearance/e["file"]);assert not errors
            x=e["offset"][0]+(v["screen"][0] if e["anchor"].endswith("right") else 0)
            result.alpha_composite(art.crop((0,0,e["width"],e["height"])),(x,split+e["offset"][1]-top))
    if mode=="complete":
        record=next(r for r in json.loads((output/"sources.json").read_text(encoding="utf8")) if r["preset"]==preset)
        for e in record["proposals"]:result.alpha_composite(Image.open(output/e["file"]).convert("RGBA"),(e["x"],e["y"]-top))
    assert mode in ("parts","official","complete")
    return result


def previews(appearance,output):
    records=[]
    for preset in ("uhd","fhd","qhd"):
        actual,placed,surround,plan=actual_layer(preset,appearance);actual.save(output/f"{preset}-actual-parts-rgba.png")
        records.append(dict(preset=preset,placed=placed,surround=surround,plan=plan))
        for light,colour in (("dark","#33373a"),("light","#a2a4a6")):
            for mode in ("parts","official","complete"):
                render_scene(preset,mode,Image.new("RGBA",actual.size,colour),appearance,output).convert("RGB").save(output/f"{preset}-{mode}-{light}.png")
        base=Image.open(output/f"{preset}-complete-dark.png")
        if THEME=="alliance" and preset=="uhd":
            split=GEOMETRY[preset]["surface_bounds"]["split"]-GEOMETRY[preset]["surface_bounds"]["top"]
            border=GEOMETRY[preset]["border"]
            base.crop((1600,split-border-4,2240,split+border)).save(output/"uhd-rail-center-1x.png")
        width=GEOMETRY[preset]["screen"][0];outer=int(GEOMETRY[preset]["desired_surround_outer"][0]);cropw=max(320,outer+125)
        font=ImageFont.truetype("C:/Windows/Fonts/malgun.ttf",18)
        mobile=Image.new("RGB",(cropw,2*(min(240,base.height)+35)),"#33373a");draw=ImageDraw.Draw(mobile)
        for i,side in enumerate(("left","right")):
            label="공식 end" if preset=="fhd" else "제안 포함"
            y=i*(min(240,base.height)+35);draw.text((8,y+5),preset.upper()+" · "+("왼쪽" if side=="left" else "오른쪽")+" · "+label+" · 1:1",fill="white",font=font)
            x=0 if side=="left" else width-cropw
            mobile.paste(base.crop((x,0,x+cropw,min(240,base.height))),(0,y+35))
        mobile.save(output/f"{preset}-mobile-complete-1x.png")
        print(f"PREVIEW {output / (preset+'-complete-dark.png')}",flush=True)
    save_json(output/"runtime.json",records)


def boundary_snapshot(owned=None):
    targets=[p for p in APPEARANCE.rglob("*") if p.is_file() and (p.suffix==".lua" or "/Themes/" in p.as_posix())]
    targets+=list((ROOT/"Collection/AddOns/!DevilForever_Core/Presets").glob("*.lua"))
    if owned is None:
        owned = (THEME,) if THEME == "devil" else ("horde", "alliance")
    return {p.relative_to(ROOT).as_posix():digest(p.read_bytes()) for p in targets
            if p.name == "deck_crest.tga" or not any(s in p.as_posix() for theme in owned
                for s in (f"/Themes/{theme}/Parts/",f"/Themes/{theme}/Ornaments/"))}


def build():
    HERE.mkdir(parents=True,exist_ok=True);stages=HERE/"stages";stages.mkdir(exist_ok=True)
    output=Path(tempfile.mkdtemp(prefix="paint-",dir=stages));appearance=output/"appearance"
    save_json(output/"boundary-before.json",boundary_snapshot())
    manifest=json.loads((REFERENCE/"ornaments.json").read_text(encoding="utf8"))
    save_json(output/"manifest-before.json",manifest)
    new_manifest=dict(schema="devil-forever-ornaments/1",themes={THEME:{}});records=[]
    for preset in PRESETS:
        entries,record=produce(preset,appearance,output);new_manifest["themes"][THEME][preset]=entries;records.append(record)
    save_json(output/"sources.json",records);save_json(output/"ornaments.json",new_manifest)
    save_json(output/"generated-tga-sha256.json",{p.relative_to(appearance).as_posix():digest(p.read_bytes()) for p in appearance.rglob("*.tga")})
    files,problems=runtime.hud_parts.check(str(appearance),PARTS,False)
    save_json(output/"stage-parts-check.json",dict(files=files,problems=problems))
    assert files==(48 if THEME=="devil" else 51) and not problems,problems
    previews(appearance,output)
    print("STAGE",output,flush=True)


def install(stage):
    spec=importlib.util.spec_from_file_location("devil_redraw_verify",Path(__file__).with_name("devil_redraw_verify.py"))
    verify=importlib.util.module_from_spec(spec);spec.loader.exec_module(verify)
    verify.draw.configure(THEME)
    verify.verify(stage,stage/"appearance")
    backup=Path(tempfile.mkdtemp(prefix="before-install-",dir=HERE/"stages"))
    sources=list((stage/f"appearance/Themes/{THEME}").rglob("*.tga"))
    for source in sources:
        relative=source.relative_to(stage/"appearance");target=APPEARANCE/relative
        assert target.is_file(),"expected existing product: "+str(target)
        dest=backup/relative;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(target,dest)
    shared=REFERENCE/"ornaments.json";shutil.copy2(shared,backup/"ornaments.json")
    protected_before=boundary_snapshot((THEME,))
    save_json(backup/"install-boundary-before.json",protected_before)
    manifest_before=json.loads(shared.read_text(encoding="utf8"))
    try:
        for source in sources:shutil.copy2(source,APPEARANCE/source.relative_to(stage/"appearance"))
        manifest=json.loads(shared.read_text(encoding="utf8"));new=json.loads((stage/"ornaments.json").read_text(encoding="utf8"))
        manifest["themes"][THEME]=new["themes"][THEME];save_json(shared,manifest)
        for name in ("sources.json","ornaments.json","boundary-before.json","manifest-before.json","generated-tga-sha256.json"):
            shutil.copy2(stage/name,HERE/name)
        for source in stage.glob("*.png"):shutil.copy2(source,HERE/source.name)
        previews(APPEARANCE,HERE)
        verify.verify(HERE,APPEARANCE)
        protected_after=boundary_snapshot((THEME,))
        changed=[p for p in set(protected_before)|set(protected_after) if protected_before.get(p)!=protected_after.get(p)]
        manifest_after=json.loads(shared.read_text(encoding="utf8"))
        manifest_unchanged={k:v for k,v in manifest_before["themes"].items() if k!=THEME}=={k:v for k,v in manifest_after["themes"].items() if k!=THEME}
        save_json(HERE/"install-scope.json",dict(theme=THEME,protected_files=len(protected_before),changed=changed,other_manifest_rows_unchanged=manifest_unchanged,backup=str(backup)))
        assert not changed and manifest_unchanged,"installation changed a non-target file or manifest row"
    except Exception:
        for source in sources:shutil.copy2(backup/source.relative_to(stage/"appearance"),APPEARANCE/source.relative_to(stage/"appearance"))
        shutil.copy2(backup/"ornaments.json",shared)
        save_json(HERE/"installation.json",dict(stage=str(stage),backup=str(backup),product_restored_after_error=True))
        raise
    save_json(HERE/"installation.json",dict(stage=str(stage),backup=str(backup),source_sha256=digest((stage/"sources.json").read_bytes()),product_restored_after_error=False))
    print(f"INSTALLED {THEME} Parts={48 if THEME=='devil' else 51} Ornaments=6; other themes/Lua untouched; game_observed=False",flush=True)


def main():
    global HERE
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--install",type=Path)
    parser.add_argument("--theme",choices=("devil","horde","alliance"),default="devil")
    parser.add_argument("--output",type=Path,help="isolated build root; never changes the paint inputs")
    args=parser.parse_args();configure(args.theme)
    if args.output:
        if args.install:
            parser.error("--output is for isolated builds; install uses the theme's regular output")
        HERE=args.output.resolve()
    if args.install:install(args.install.resolve())
    else:build()


if __name__=="__main__":main()
