"""Build native Devil product parts from the original painting and frozen masks."""
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageOps, ImageFont

HERE = Path(__file__).resolve().parents[1]/"devil-native-fit"
ROOT = HERE.parents[3]
sys.path.insert(0,str(HERE.parents[1]/"28-devil-structure/tools"))
import final_runtime as runtime

GEOMETRY = json.loads((HERE.parent/"geometry.json").read_text(encoding="utf8"))["presets"]
PARTS = runtime.hud_parts.load_parts()
SIZES = runtime.hud_parts.spec(PARTS)
RESAMPLE = Image.Resampling.LANCZOS
APPEARANCE = runtime.APPEARANCE


def frozen(ref,path):
    return Image.open(io.BytesIO(subprocess.check_output(["git","-C",str(ROOT),"show",ref+":"+path]))).convert("RGBA")


def baseline(preset,name):
    return frozen("9313a13a",f"Collection/AddOns/DevilForever_Appearance/Themes/devil/Parts/{preset}/{name}.tga")


def master():
    return frozen("477eb062","References/codex-appearance/22/racial-masters/devil-whole.png")


def tile(source,box,height):
    half = source.crop(box).convert("RGB").resize((32,height),RESAMPLE)
    image = Image.new("RGB",(64,height));image.paste(half);image.paste(ImageOps.mirror(half),(32,0))
    return np.roll(np.asarray(image),1,axis=1)


def put(path,image):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_bytes(runtime.hud_parts.tga_bytes(image))
    errors,actual = runtime.hud_parts.read_tga(path)
    assert not errors and actual.tobytes()==image.tobytes(),path


def produce(preset,source):
    v = GEOMETRY[preset]; b = v["border"]; width = v["screen"][0];cap = v["part_sizes"]["cap"]
    status_y = v["status"][1]-v["surface_bounds"]["split"]
    status_h = v["status"][3]-v["status"][1]
    rim = tile(source,(300,265,500,337),b)
    seam_columns=[(centre-b-2)%64 for centre in v["joints"]]+[(centre+b+1)%64 for centre in v["joints"]]
    joint_phase=min(range(64),key=lambda k:max(float(np.abs(rim[:,k].astype(float)-rim[:,x].astype(float)).mean()) for x in seam_columns))
    lip_h=min(b,round(26*cap/260));lip=tile(source,(850,100,1050,126),lip_h)
    lip_y=round(v["desired_surround_outer"][1])-v["surface_bounds"]["top"]
    status = tile(source,(850,687,1050,704),status_h)
    body = np.asarray(source.crop((850,410,1040,630)).convert("RGB")).reshape(-1,3)
    body_colour = body[np.abs(body.astype(float)-np.median(body,axis=0)).sum(axis=1).argmin()]
    ribbon = np.asarray(source.convert("RGB"))[190,900]
    post_width = 2*b+2
    post = np.asarray(source.crop((534,350,552,665)).convert("RGB").resize((post_width,status_y-2*b),RESAMPLE))
    feet = np.asarray(source.crop((534,684,552,724)).convert("RGB").resize((post_width,status_h),RESAMPLE))
    walls = {"left":np.asarray(source.crop((3,370,18,645)).convert("RGB").resize((b,status_y-2*b),RESAMPLE)),
             "right":np.asarray(source.crop((2154,370,2169,645)).convert("RGB").resize((b,status_y-2*b),RESAMPLE))}
    source_frame = source.copy()
    ImageDraw.Draw(source_frame).rounded_rectangle((177,126,1995,244),radius=14,fill=(0,0,0,0))
    curves = {}
    for name in PARTS["required"]:
        spec = SIZES[preset][name];w,h = spec["width"],spec["height"]
        before = baseline(preset,name); pixels = np.asarray(before).copy()
        for y in range(h):
            for x in range(w):
                if not pixels[y,x,3]:continue
                sx = x+(cap if name in ("band_fill","deck_fill") else width-cap if name.endswith("cap_right") else 0)
                colour = body_colour
                if name.startswith("band_"):
                    colour = rim[y-(h-b),sx%64] if y>=h-b else ribbon
                elif name.startswith(("deck_fill","deck_cap")):
                    if y<b:colour=rim[y,sx%64]
                    elif status_y-b<=y<status_y:colour=rim[status_y-1-y,sx%64]
                    elif y>=status_y:colour=status[y-status_y,sx%64]
                    elif name=="deck_cap_left" and x<b:colour=walls["left"][y-b,x]
                    elif name=="deck_cap_right" and x>=w-b:colour=walls["right"][y-b,x-(w-b)]
                elif name=="deck_joint":
                    if y<b:colour=rim[y,joint_phase]
                    elif status_y-b<=y<status_y:colour=rim[status_y-1-y,joint_phase]
                    elif y>=status_y:colour=feet[y-status_y,x-(w-post_width)//2]
                    else:colour=post[y-b,x-(w-post_width)//2]
                elif name=="rivet":
                    colour=np.asarray(source.crop((534,664,550,680)).convert("RGB").resize((w,h),RESAMPLE))[y,x]
                elif name.startswith("surround_"):
                    xx=w-1-x if name.endswith(("_right","_tr","_br")) else x
                    yy=h-1-y if name.endswith(("_bottom","_bl","_br")) else y
                    if "corner" in name:colour=rim[min(xx,yy),0]
                    elif name.endswith(("_top","_bottom")):colour=rim[yy,x%64]
                    else:colour=rim[xx,y%64]
                pixels[y,x,:3]=colour
        image=Image.fromarray(pixels)
        if name=="band_fill":
            for y in range(lip_h):
                for x in range(w):image.putpixel((x,lip_y+y),tuple(lip[y,(x+cap)%64])+(255,))
        if name.startswith("band_cap"):
            image=Image.new("RGBA",before.size)
            fill=baseline(preset,"band_fill")
            image.paste(fill.crop((0,h-b-4,w,h)),(0,h-b-4))
            for y in range(h-b-4,h):
                for x in range(w):image.putpixel((x,y),tuple(rim[y-(h-b),(x+(width-cap if name.endswith("right") else 0))%64])+(255,) if y>=h-b else tuple(ribbon)+(88,))
            cap_base=image.copy()
            right=name.endswith("right"); box=(1912,100,2172,340) if right else (0,100,260,340)
            art=source_frame.crop(box);a=np.asarray(art.getchannel("A")).copy();a[a<8]=0;art.putalpha(Image.fromarray(a))
            ch=round(240*w/260);art=art.resize((w,ch),RESAMPLE)
            bridge_y=lip_y+ch
            if bridge_y<h-b:
                foot=source.crop((260,310,520,340) if not right else (1652,310,1912,340)).convert("RGB").resize((w,h-b-bridge_y),RESAMPLE).convert("RGBA")
                image.alpha_composite(foot,(0,bridge_y))
            image.alpha_composite(art,(0,lip_y));curves[name]=dict(size=[w,ch],top=lip_y,source_box=list(box),lower_source_bridge_height=max(0,h-b-bridge_y))
            lower_y=lip_y+round(144*w/260)
            for step in range(w-w*2//3):
                x=w*2//3+step if not right else w-1-(w*2//3+step)
                t=step/max(1,w-w*2//3-1);ease=t*t*(3-2*t)
                dest_y=lower_y+round((h-b-lower_y)*ease)
                column=image.crop((x,lower_y,x+1,h-b))
                image.paste(cap_base.crop((x,lower_y,x+1,h-b)),(x,lower_y))
                if dest_y<h-b:image.alpha_composite(column.resize((1,h-b-dest_y),RESAMPLE),(x,dest_y))
            image.paste(Image.fromarray(pixels).crop((0,h-b,w,h)),(0,h-b))
        put(APPEARANCE/f"Themes/devil/Parts/{preset}/{name}.tga",image)
    entries=[]
    for side in ("left","right"):
        spec=SIZES[preset]["deck_cap_"+side]
        end=Image.new("RGBA",(spec["canvasWidth"],1<<(b-1).bit_length()))
        box=(20,300,50,310) if side=="left" else (2122,300,2152,310)
        art=source.crop(box).convert("RGB").resize((cap//2,max(1,b-2)),RESAMPLE).convert("RGBA")
        end.paste(art,(cap//4,1))
        path=APPEARANCE/f"Themes/devil/Ornaments/{preset}/end_{side}.tga";put(path,end)
        entries.append(dict(anchor="end_"+side,file=path.relative_to(APPEARANCE).as_posix(),width=cap,height=b,
            canvas=list(end.size),offset=[0 if side=="left" else -cap,0]))
    return curves,entries


def layer(preset,placed):
    v=GEOMETRY[preset];top=v["surface_bounds"]["top"]
    canvas=Image.new("RGBA",(v["screen"][0],v["screen"][1]-top))
    ordered=sorted(placed,key=lambda p:(p["frame"]=="DevilForever_CompositionSurround",{"BACKGROUND":0,"BORDER":1,"ARTWORK":2}[p["layer"]],p["sublevel"]))
    for p in ordered:
        errors,art=runtime.hud_parts.read_tga(APPEARANCE/f"Themes/devil/Parts/{preset}/{p['part']}.tga");assert not errors
        assert abs(p["width"]-(p["coords"][1]-p["coords"][0])*art.width)<1e-6
        assert abs(p["height"]-(p["coords"][3]-p["coords"][2])*art.height)<1e-6
        canvas.alpha_composite(art.crop((0,0,int(p["width"]),int(p["height"]))),(int(p["x"]),int(p["y"])-top))
    return canvas


def previews(preset,placed,plan,entries):
    v=GEOMETRY[preset];top=v["surface_bounds"]["top"];split=v["surface_bounds"]["split"]
    actual=layer(preset,placed);actual.save(HERE/f"{preset}-actual-parts-rgba.png")
    for mode in ("dark","light"):
        base=runtime.render("devil",preset,placed,plan["bounds"],mode).convert("RGBA")
        if mode=="dark":base.convert("RGB").save(HERE/f"{preset}-parts-dark.png")
        for e in entries:
            errors,art=runtime.hud_parts.read_tga(APPEARANCE/e["file"]);assert not errors
            x=e["offset"][0]+(v["screen"][0] if e["anchor"].endswith("right") else 0)
            base.alpha_composite(art.crop((0,0,e["width"],e["height"])),(x,split+e["offset"][1]-top))
        base.convert("RGB").save(HERE/f"{preset}-with-end-{mode}.png")
    base=Image.open(HERE/f"{preset}-parts-dark.png").convert("RGB")
    mobile=Image.new("RGB",(640,430),(32,35,38));draw=ImageDraw.Draw(mobile);font=ImageFont.truetype("C:/Windows/Fonts/malgun.ttf",18)
    draw.text((12,8),preset.upper()+" · 기본 부품 · Lua 배치 합성 · 원배율",font=font,fill="white")
    mobile.paste(base.crop((0,0,620,min(380,base.height))),(10,42));mobile.save(HERE/f"{preset}-mobile-1x.png")


def main():
    source=master();manifest=dict(schema="devil-forever-ornaments/1",themes={"devil":{}});records=[]
    runtime.background=lambda size,mode:Image.new("RGBA",size,"#a2a4a6" if mode=="light" else "#33373a")
    for preset in ("uhd","fhd","qhd"):
        curves,entries=produce(preset,source)
        manifest["themes"]["devil"][preset]=entries
        placed,surround,plan=runtime.runtime("devil",preset)
        previews(preset,placed,plan,entries)
        records.append(dict(preset=preset,curve_parts=curves,placed=placed,surround=surround,plan=plan))
        print("GENERATED devil",preset,"actual Lua Apply + product TGA",flush=True)
    (HERE/"ornaments.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf8")
    (HERE/"runtime.json").write_text(json.dumps(records,indent=2)+"\n",encoding="utf8")


if __name__=="__main__":
    main()
