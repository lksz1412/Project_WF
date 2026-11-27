"""Build one Devil metal design and its Horde/Alliance colour variants at native sizes."""
import argparse
import hashlib
import io
import json
from functools import lru_cache
from pathlib import Path
import subprocess
import sys

import numpy as np
from PIL import Image, ImageChops, ImageFilter, ImageOps

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parents[2]
OUT = HERE / "faction-pilot"
sys.path.insert(0, str(HERE.parent / "28-devil-structure/tools"))
import final_runtime as runtime

THEMES = ("devil", "horde", "alliance")
GEOM = json.loads((HERE / "geometry.json").read_text(encoding="utf8"))["presets"]
SIZES = runtime.hud_parts.spec(runtime.hud_parts.load_parts())
LUMA = np.array([.299, .587, .114])
ART_REF = "477eb062"
PALETTE_REF = "2c1e73df"


@lru_cache(None)
def git_image(ref, relative):
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", ref + ":" + relative])
    return Image.open(io.BytesIO(data)).convert("RGBA")


def original(theme):
    return git_image(ART_REF, f"References/codex-appearance/22/racial-masters/{theme}-whole.png")


def source_part(theme, preset, name):
    return git_image("9313a13a", f"Collection/AddOns/DevilForever_Appearance/Themes/{theme}/Parts/{preset}/{name}.tga").copy()


def actual_palette(pixels, quantiles=(15, 50, 90)):
    values = np.asarray(pixels, dtype=float).reshape(-1, 3)
    light = values @ LUMA
    return np.array([values[np.abs(light - np.percentile(light, q)).argmin()] for q in quantiles])


@lru_cache(None)
def palettes():
    prefix = "Collection/AddOns/DevilForever_Appearance/Themes/orc/Parts/uhd/"
    metal = np.asarray(git_image(PALETTE_REF, prefix + "deck_fill.tga"))[:12, :256, :3]
    joint = np.asarray(git_image(PALETTE_REF, prefix + "deck_joint.tga"))[12:292, 3:29, :3].astype(float)
    light = joint @ LUMA
    leather = joint[(joint[:, :, 0] > joint[:, :, 1] * 1.5) & (joint[:, :, 1] > joint[:, :, 2] * 1.2) & (light > 20) & (light < 140)]
    alliance = original("alliance")
    gold_area = alliance.crop((850, 246, 1950, 264)).convert("RGB")
    rgb = np.asarray(gold_area)
    hsv = np.asarray(gold_area.convert("HSV"), dtype=float) / 255
    gold = rgb[(hsv[:, :, 0] > .08) & (hsv[:, :, 0] < .18) & (hsv[:, :, 1] > .3) & (rgb @ LUMA > 60)]
    silver = np.concatenate((np.asarray(alliance.crop((850,270,1900,309)).convert("RGB")).reshape(-1,3),
                             np.asarray(alliance.crop((850,310,1900,334)).convert("RGB")).reshape(-1,3)))
    navy = np.asarray(alliance.crop((850, 410, 1040, 630)).convert("RGB"))
    neutral = np.asarray(original("devil").crop((850, 410, 1040, 630)).convert("RGB"))
    return dict(orc_metal=actual_palette(metal), orc_leather=actual_palette(leather),
                alliance_gold=actual_palette(gold), alliance_silver=actual_palette(silver), alliance_navy=actual_palette(navy),
                devil_fill=actual_palette(neutral))


def chroma_map(rgb, palette):
    values = np.asarray(rgb, dtype=float)
    light = values @ LUMA
    levels = palette @ LUMA
    ratios = palette / np.maximum(1, levels[:, None])
    mapped = np.stack([light * np.interp(light, levels, ratios[:, channel]) for channel in range(3)], axis=2)
    return np.uint8(np.rint(np.clip(mapped, 0, 255)))


def tint(rgb, theme, kind="metal", gold=None, gold_strength=1):
    pixels = np.asarray(rgb, dtype=np.uint8).copy()
    palette = palettes()
    if theme == "horde":
        pixels = chroma_map(pixels, palette["orc_leather" if kind == "fill" else "orc_metal"])
    elif theme == "alliance":
        if kind == "fill":
            pixels = chroma_map(pixels, palette["alliance_navy"])
        else:
            pixels = chroma_map(pixels, palette["alliance_silver"])
        if kind != "fill" and gold is not None and np.any(gold):
            light = pixels @ LUMA
            centre = max(1, float(np.median(light[gold])))
            shade = np.clip(light / centre, .65, 1.3)
            coloured = palette["alliance_gold"][1] * shade[:, :, None]
            pixels[gold] = np.uint8(np.rint(np.clip(pixels[gold] * (1-gold_strength) + coloured[gold] * gold_strength, 0, 255)))
    return Image.fromarray(pixels)


def repeat_patch(patch, width, height):
    half = patch.convert("RGB").resize((width//2, height), Image.Resampling.LANCZOS)
    tile = Image.new("RGB", (width, height))
    tile.paste(half)
    tile.paste(ImageOps.mirror(half), (width//2, 0))
    return Image.fromarray(np.roll(np.asarray(tile), 1, axis=1))


def surfaces(theme, preset):
    v = GEOM[preset]; b = v["border"]
    master = original("devil")
    rim = repeat_patch(master.crop((300, 663, 500, 684)), 64, b)
    gold = np.zeros((b, 64), bool); gold[-1] = True
    rim = tint(np.asarray(rim), theme, gold=gold, gold_strength=min(1, b/12))
    status = repeat_patch(master.crop((850, 687, 1050, 704)), 64, v["status"][3]-v["status"][1])
    status = tint(np.asarray(status), theme, "fill")
    return rim, status


def write_tga(path, image):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = runtime.hud_parts.tga_bytes(image)
    path.write_bytes(data)
    errors, actual = runtime.hud_parts.read_tga(path)
    assert not errors and actual.tobytes() == image.tobytes(), str(path)
    return actual


def frame_parts(theme, preset):
    v = GEOM[preset]; b = v["border"]; width = v["screen"][0]
    sizes = SIZES[preset]; cap = v["part_sizes"]["cap"]
    status_y = v["status"][1]-v["surface_bounds"]["split"]
    rim, status = surfaces(theme, preset)
    rim_pixels = np.asarray(rim); status_pixels = np.asarray(status)
    common = original("devil")
    native_post = (14, 18, 26)[("fhd", "qhd", "uhd").index(preset)]
    post = common.crop((534, 350, 552, 665)).convert("RGB").resize((native_post, status_y-2*b), Image.Resampling.LANCZOS)
    post_gold = np.zeros((post.height, post.width), bool)
    inset = max(1, b//4); post_gold[:, inset] = True; post_gold[:, -1-inset] = True
    post = np.asarray(tint(np.asarray(post), theme, gold=post_gold, gold_strength=min(1, b/12)))
    body_palette = palettes()[{"devil":"devil_fill", "horde":"orc_leather", "alliance":"alliance_navy"}[theme]]
    body = tuple(np.uint8(body_palette[0 if theme == "horde" else 1]))
    ribbon = tuple(np.uint8(body_palette[1]))
    before = {}; after = {}
    for name, size in sizes.items():
        path = runtime.APPEARANCE / "Themes" / theme / "Parts" / preset / (name + ".tga")
        if not path.exists():
            continue
        previous = source_part(theme, preset, name); before[name] = previous
        if name == "deck_crest":
            errors, image = runtime.hud_parts.read_tga(path); assert not errors
            after[name] = image
            continue
        image = source_part("devil", preset, name)
        w, h = size["width"], size["height"]
        alpha = np.asarray(image.getchannel("A"))
        if name.startswith("band_cap"):
            ribbon_start = h-(v["ribbon"][3]-v["ribbon"][1])
            image.paste((0,0,0,0), (0,0,w,ribbon_start))
            fill = source_part("devil", preset, "band_fill")
            image.paste(fill.crop((0,ribbon_start,w,h)),(0,ribbon_start))
        a = np.asarray(image).copy()
        for y in range(h):
            for x in range(w):
                if not a[y,x,3]:
                    continue
                absolute_x = x + (cap if name in ("band_fill", "deck_fill") else width-cap if name.endswith("cap_right") else 0)
                if name.startswith("band_"):
                    if y >= h-b: colour = rim_pixels[y-(h-b), absolute_x%rim.width]
                    else: colour = ribbon
                elif name.startswith(("deck_fill", "deck_cap")):
                    if y < b or status_y-b <= y < status_y:
                        colour = rim_pixels[y if y<b else status_y-1-y, absolute_x%rim.width]
                    elif y >= status_y: colour = status_pixels[y-status_y, absolute_x%status.width]
                    elif name == "deck_cap_left" and x < b: colour = rim_pixels[x, y%rim.width]
                    elif name == "deck_cap_right" and x >= w-b: colour = rim_pixels[w-1-x, y%rim.width]
                    else: colour = body
                elif name == "deck_joint":
                    left = (w-native_post)//2
                    if y < b or status_y-b <= y < status_y:
                        colour = rim_pixels[y if y<b else status_y-1-y, x%rim.width]
                    elif y >= status_y: colour = status_pixels[y-status_y, x%status.width]
                    elif left <= x < left+native_post: colour = post[y-b, x-left]
                    else: continue
                elif name == "rivet":
                    colour = rim_pixels[min(b-1,y*b//h), x%rim.width]
                elif name.startswith("surround_"):
                    xx = w-1-x if name.endswith(("_right","_tr","_br")) else x
                    yy = h-1-y if name.endswith(("_bottom","_bl","_br")) else y
                    if "corner" in name: colour = rim_pixels[min(xx,yy),0]
                    else:
                        horizontal = name.endswith(("_top","_bottom"))
                        colour = rim_pixels[yy if horizontal else xx,(x if horizontal else y)%rim.width]
                else: continue
                a[y,x,:3] = colour
        image=Image.fromarray(a)
        if name.startswith("band_cap"):
            finish=cap_finish(theme,preset)
            if name.endswith("right"):
                finish=ImageOps.mirror(finish)
            visible=finish.crop((0,0,finish.width,max(0,finish.height-b)))
            image.alpha_composite(visible,(0,h-finish.height))
        after[name] = write_tga(path, image)
    return before, after


def corner_colour(common,theme):
    rgba=np.asarray(common).copy()
    solid=common.getchannel("A").point(lambda a:255 if a>=64 else 0)
    eroded=solid.filter(ImageFilter.MinFilter(3))
    edge=(np.asarray(solid)>0)&(np.asarray(eroded)==0)&(rgba[:,:,:3]@LUMA>75)
    rgba[:,:,:3]=np.asarray(tint(rgba[:,:,:3],theme,gold=edge,gold_strength=.8))
    return Image.fromarray(rgba)


def corner_source():
    source=Image.open(OUT/"inputs/devil-corner.png").convert("RGBA")
    alpha=np.asarray(source.getchannel("A")).copy();alpha[alpha<8]=0
    source.putalpha(Image.fromarray(alpha))
    box=source.getchannel("A").point(lambda a:255 if a>=32 else 0).getbbox()
    source=source.crop(box)
    return source


def corner_art(theme,preset,width):
    source=corner_source()
    height=round(source.height*width/source.width)
    return corner_colour(source.resize((width,height),Image.Resampling.LANCZOS),theme)


def cap_finish(theme,preset):
    source=corner_source()
    tip=source.crop((0,0,round(source.width*.18),source.height))
    box=tip.getchannel("A").point(lambda a:255 if a>=32 else 0).getbbox()
    tip=tip.crop(box)
    cap=GEOM[preset]["part_sizes"]["cap"]
    height=max(1,round(tip.height*cap/tip.width))
    finish=corner_colour(tip.resize((cap,height),Image.Resampling.LANCZOS),theme)
    pixels=np.asarray(finish).copy();fade=min(cap,GEOM[preset]["border"])
    pixels[:,-fade:,3]=np.rint(pixels[:,-fade:,3]*np.linspace(1,0,fade)[None,:]).astype(np.uint8)
    return Image.fromarray(pixels)


def ornaments(theme,preset):
    v=GEOM[preset];screen_width=v["screen"][0];split=v["surface_bounds"]["split"]
    idx=("fhd","qhd","uhd").index(preset)
    corridor=int(v["desired_surround_outer"][0])
    supported=min(corridor,(160,214,320)[idx])
    full=corner_art(theme,preset,supported);top=split+1-full.height
    assert top>=v["surface_bounds"]["top"]
    entries=[];layers=[];proposals=[]
    for side in ("left","right"):
        left=side=="left";piece=full if left else ImageOps.mirror(full)
        canvas=Image.new("RGBA",(1<<(supported-1).bit_length(),1<<(piece.height-1).bit_length()))
        canvas.paste(piece,(0,0));x=0 if left else screen_width-supported
        name="end_"+side;path=runtime.APPEARANCE/"Themes"/theme/"Ornaments"/preset/(name+".tga")
        actual=write_tga(path,canvas).crop((0,0,supported,piece.height))
        entries.append(dict(anchor=name,file=path.relative_to(runtime.APPEARANCE).as_posix(),width=supported,height=piece.height,canvas=list(canvas.size),offset=[x if left else x-screen_width,top-split]))
        layers.append((actual,(x,top)))
        if supported<corridor:
            proposed=corner_art(theme,preset,corridor)
            if not left:proposed=ImageOps.mirror(proposed)
            proposed.save(OUT/theme/(preset+"-proposal-end-"+side+".png"))
            proposals.append((proposed,(0 if left else screen_width-corridor,split+1-proposed.height)))
    return entries,layers,proposals


def render(theme,preset,placed,plan,layers,proposals):
    v=GEOM[preset];top=v["surface_bounds"]["top"]
    protected=[v["desired_surround_outer"],v["aux"],v["status"]]+[p["inner"] for p in v["panels"].values()]
    for mode in ("light","dark"):
        base=runtime.render(theme,preset,placed,plan["bounds"],mode).convert("RGBA")
        base.convert("RGB").save(OUT/theme/(preset+"-parts-"+mode+".png"))
        supported=base.copy()
        for piece,(x,y) in layers:supported.alpha_composite(piece,(x,y-top))
        supported.convert("RGB").save(OUT/theme/(preset+"-supported-"+mode+".png"))
        supported.convert("RGB").save(OUT/theme/(preset+"-preview-"+mode+".png"))
        complete=base.copy()
        for piece,(x,y) in proposals or layers:complete.alpha_composite(piece,(x,y-top))
        complete.convert("RGB").save(OUT/theme/(preset+"-complete-"+mode+".png"))
        for result in (supported,complete):
            difference=ImageChops.difference(base.convert("RGB"),result.convert("RGB"))
            for x1,y1,x2,y2 in protected:
                assert not difference.crop((int(x1),int(y1)-top,int(x2),int(y2)-top)).getbbox(),(theme,preset,mode,"protected RGB")
        if preset=="uhd":
            supported.convert("RGB").crop((0,0,600,supported.height)).save(OUT/theme/("uhd-left-corner-"+mode+"-1x.png"))
            if mode=="light":supported.convert("RGB").crop((0,0,600,supported.height)).save(OUT/theme/"uhd-left-corner-1x.png")


def run(themes):
    OUT.mkdir(exist_ok=True)
    runtime.background = lambda size,mode: Image.new("RGBA",size,"#a2a4a6" if mode=="light" else "#33373a")
    catalogue = dict(schema="devil-forever-ornaments/1",themes={}); records=[]; alpha_shapes={}
    for theme in themes:
        (OUT/theme).mkdir(exist_ok=True); catalogue["themes"][theme]={}
        for preset,v in GEOM.items():
            before,after = frame_parts(theme,preset)
            placed,surround,plan = runtime.runtime(theme,preset)
            outer = surround["groups"][0]["outer"]
            assert [outer[k] for k in ("x1","y1","x2","y2")] == v["desired_surround_outer"]
            entries,layers,proposals = ornaments(theme,preset); catalogue["themes"][theme][preset]=entries
            differences={}
            for name,image in after.items():
                if name.startswith("band_cap"): continue
                differences[name]=int(np.count_nonzero(np.asarray(image.getchannel("A"))!=np.asarray(before[name].getchannel("A"))))
            assert not any(differences.values()),(theme,preset,differences)
            for name,image in after.items():
                if name=="deck_crest":continue
                key=(preset,name); digest=hashlib.sha256(image.getchannel("A").tobytes()).hexdigest()
                if key in alpha_shapes:assert alpha_shapes[key]==digest,(theme,key)
                alpha_shapes[key]=digest
            w,h = v["screen"]; added=Image.new("L",(w,h))
            for piece,(x,y) in layers+proposals:
                mask=piece.getchannel("A"); box=(x,y,x+piece.width,y+piece.height)
                added.paste(ImageChops.lighter(added.crop(box),mask),(x,y))
            for p in placed:
                if p["part"].startswith("band_cap"):
                    mask=after[p["part"]].getchannel("A").crop((0,0,int(p["width"]),int(p["height"])))
                    x,y=int(p["x"]),int(p["y"]);box=(x,y,x+mask.width,y+mask.height)
                    added.paste(ImageChops.lighter(added.crop(box),mask),(x,y))
            for entry,(piece,_) in zip(entries,layers):
                expected=corner_art(theme,preset,entry["width"])
                if entry["anchor"]=="end_right":expected=ImageOps.mirror(expected)
                assert piece.tobytes()==expected.tobytes()
                key=(preset,entry["anchor"]);digest=hashlib.sha256(piece.getchannel("A").tobytes()).hexdigest()
                if key in alpha_shapes:assert alpha_shapes[key]==digest
                alpha_shapes[key]=digest
            protected=[v["desired_surround_outer"],v["aux"],v["status"]]+[p["inner"] for p in v["panels"].values()]
            assert all(not added.crop(tuple(map(int,box))).getbbox() for box in protected),(theme,preset,"protected")
            top=v["surface_bounds"]["top"]; end=v["ribbon"][1]; ox,oy,ox2,oy2=map(int,v["desired_surround_outer"])
            area=w*(end-top)-(ox2-ox)*max(0,min(end,oy2)-max(top,oy))
            clear=1-np.count_nonzero(np.asarray(added.crop((0,top,w,end))))/area
            assert clear>=.75
            render(theme,preset,placed,plan,layers,proposals)
            if theme!="devil":
                relative=f"Collection/AddOns/DevilForever_Appearance/Themes/{theme}/Parts/{preset}/deck_crest.tga"
                baseline=json.loads((OUT/"inputs/baseline-hashes.json").read_text())["sha256"][relative]
                assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==baseline
            status={}; start=v["status"][1]-v["surface_bounds"]["split"]
            for name in ("deck_fill","deck_cap_left","deck_cap_right"):
                size=SIZES[preset][name]; pixels=np.asarray(after[name].crop((0,start,size["width"],size["height"])))[:,:,:3]
                status[name]=round(float(np.ptp(pixels@LUMA)),3)
            assert max(status.values())<=40,(theme,preset,status)
            records.append(dict(theme=theme,preset=preset,protected_overlap_pixels=0,protected_render_RGB_diff=0,complete_source_scaled=True,fixed_alpha_diff=differences,common_design_alpha_equal=True,body_clear_fraction=clear,status_luma_spread=status,crest_preserved=theme!="devil",actual_parts_lua_rendered=True,ornaments_in_product_lua=False,proposal_only_expansion=bool(proposals),official_end_to_dominos_gap=max(0,int(v["desired_surround_outer"][0])-entries[0]["width"]),parts_cap_finish="low source tip; no duplicate full upright",representative_preview="supported"))
            print("PASS",theme,preset,"protected=0 body_clear="+str(round(clear,6)),flush=True)
    (OUT/"ornaments.json").write_text(json.dumps(catalogue,indent=2)+"\n",encoding="utf8")
    (OUT/"checks.json").write_text(json.dumps(records,indent=2)+"\n",encoding="utf8")
    (OUT/"palette.json").write_text(json.dumps({key:value.astype(int).tolist() for key,value in palettes().items()},indent=2)+"\n",encoding="utf8")
    print("PASS faction combinations="+str(len(records))+" common_design=True roundtrip_RGBA_diff=0",flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--themes",nargs="+",choices=THEMES,default=list(THEMES))
    run(parser.parse_args().themes)
