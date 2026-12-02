"""Fit the four captured weapon halves inside the approved Devil shoulders."""
import copy
import hashlib
import json
import subprocess

import numpy as np
from PIL import Image, ImageChops
from chat_top_rail import extend

from split_weapon_redraw import oriented_half, load_weapon, WEAPONS
from native_redraw import HERE, ROOT, GEOM, CAPTURE, actual_parts, capture, previews, save_image, write, write_json, runtime

REVISION = "d4bcae92"
STAGE = HERE / "devil2-staging"
OUT = HERE / "faction-redraw/devil2"
PRESETS = ("fhd", "qhd", "uhd")
THICKNESS = {"fhd": (4, 6), "qhd": (6, 8), "uhd": (8, 12)}


def approved(path):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", REVISION + ":" + path.relative_to(ROOT).as_posix()])


def read_image(path):
    with Image.open(path) as im:
        return im.convert("RGBA")


def native_support(preset, original, joins):
    geo = GEOM[preset]
    x1, y1, x2, _ = geo["desired_surround_outer"]
    split = geo["surface_bounds"]["split"]
    side = original["anchor"].removeprefix("end_")
    width, height = int(x1), int(split-y1)
    canvas = Image.new("RGBA", (width, height))
    part = read_image(runtime.APPEARANCE / original["file"])
    ow, oh = original["width"], original["height"]
    ox, oy = (0 if side=="left" else width-ow), height + original["offset"][1]
    canvas.paste(part.crop((0, 0, ow, oh)), (ox, oy))
    placed = [(original["file"], (ox, oy, ox+ow, oy+oh), part)]
    for join in joins:
        if join["side"] != side:
            continue
        sprite = read_image(HERE / "devil-redraw" / join["file"])
        x = int(join["x"] if side=="left" else join["x"]-x2)
        y = int(join["y"]-y1)
        canvas.paste(sprite, (x, y))
        placed.append((join["file"], (x, y, x+sprite.width, y+sprite.height), sprite))
    return canvas, placed


def inlay_options(source, name, side, preset, support):
    """Fit the original half at the inner edge of the actual painted shoulder."""
    window_h, window_w = support.shape
    lower, upper = THICKNESS[preset]
    goal = {"fhd": 48, "qhd": 112, "uhd": 181}[preset]
    options = []
    for width in range(max(24, round(goal*.65)), round(goal*1.5)+1, 2):
        scale = width/source.width
        size = (width, max(1, round(source.height*scale)))
        fitted = source.resize(size, Image.Resampling.LANCZOS)
        x0, _, x1, _ = fitted.getchannel("A").getbbox()
        x = window_w-x1 if side == "left" else -x0
        lo, hi = max(0,-x), min(width, window_w-x)
        local_x = x+lo
        art = fitted.crop((lo,0,hi,size[1]))
        a = np.asarray(art)[:,:,3]
        opaque = a>=128
        samples = []
        for col in range(art.width):
            from_outside = (col+lo)/width if side=="left" else 1-(col+lo)/width
            if not .12 < from_outside < (.65 if name=="doomhammer" else .58):
                continue
            indices = np.flatnonzero(opaque[:,col])
            for run in np.split(indices, np.flatnonzero(np.diff(indices)!=1)+1):
                if lower<=len(run)<=upper:
                    samples.append((abs(len(run)-(lower+upper)/2), abs(from_outside-.46),col,int(run[0]),int(run[-1])+1))
        if not samples:
            continue
        _,_,sx,sy0,sy1=min(samples)
        solid = a>0
        for y in range(window_h-art.height+1):
            available = support[y:y+art.height,local_x:local_x+art.width]
            if np.any(solid & (available==0)):
                continue
            score = abs(width-goal)/goal + 2*(1-art.width/width)
            options.append((score, y, local_x, art, dict(
                world_local_xy=[x,y], native_half_size=list(size), uniform_scale=scale,
                sample_x=local_x+sx, sample_rows=[y+sy0,y+sy1],
                measured_thickness=sy1-sy0, source_half="upper" if side=="left" else "lower")))
    return sorted(options, key=lambda v: v[0])


def sword_halves():
    whole, source = load_weapon("alliance")
    record = source["source_record"]["r301"]
    level = whole.rotate(record["level_angle_degrees"], Image.Resampling.BICUBIC, expand=True)
    cut = record["cut_y"]
    result = {}
    for side, half, rows, flip in (
        ("left", "upper", (0, cut), Image.Transpose.FLIP_LEFT_RIGHT),
        ("right", "lower", (cut, level.height), Image.Transpose.FLIP_TOP_BOTTOM),
    ):
        item = record["cutouts"][half]
        path = WEAPONS/item["file"]
        image = read_image(path)
        expected = level.crop((0, rows[0], level.width, rows[1]))
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"] or image.size != expected.size or image.tobytes() != expected.tobytes():
            raise ValueError(f"Levelled Shalamayne cut-out differs from the registered capture: {path.name}")
        result[side] = image.transpose(flip), path.name
    return result


def captured_inlays(preset, side, base, support, swords):
    names = ("doomhammer","shalamayne")
    half = "upper" if side == "left" else "lower"
    inputs = {"doomhammer": (oriented_half("doomhammer",side), f"doomhammer-{half}.png"),
              "shalamayne": swords[side]}
    lists = [inlay_options(inputs[name][0],name,side,preset,support) for name in names]
    best = None
    for hammer in lists[0]:
        if best and hammer[0]>best[0][0]:
            break
        for sword in lists[1]:
            cost=hammer[0]+sword[0]
            if best and cost>best[0][0]:
                break
            _,hy,hx,him,_=hammer
            _,sy,sx,sim,_=sword
            left,top=max(hx,sx),max(hy,sy)
            right,bottom=min(hx+him.width,sx+sim.width),min(hy+him.height,sy+sim.height)
            if left<right and top<bottom:
                ha=np.asarray(him)[top-hy:bottom-hy,left-hx:right-hx,3]
                sa=np.asarray(sim)[top-sy:bottom-sy,left-sx:right-sx,3]
                if np.any((ha>0)&(sa>0)):
                    continue
            score=(cost, hy>=sy, -abs((hy+him.height/2)-(sy+sim.height/2)), -sy)
            if best is None or score<best[0]:
                best=(score,(hammer,sword))
    if best is None:
        raise ValueError(f"{preset} {side}: two disjoint captured halves do not fit the approved support")
    decorated=base.copy()
    union=Image.new("L",base.size)
    measurements={}
    for name, option in zip(names,best[1]):
        _,y,x,art,facts=option
        decorated.alpha_composite(art,(x,y))
        mask=Image.new("L",base.size)
        mask.paste(art.getchannel("A"),(x,y))
        layer_name=f"{preset}-{name}-mask-{side}.png"
        save_image(OUT/layer_name,mask)
        union=ImageChops.lighter(union,mask)
        filename = inputs[name][1]
        facts.update(source=filename, weapon_mask=layer_name,
                     sha256=hashlib.sha256((WEAPONS/filename).read_bytes()).hexdigest())
        measurements[name]=facts
    save_image(OUT/f"{preset}-weapon-mask-{side}.png",union)
    return decorated, measurements


def build():
    manifest_path=HERE/"ornaments.json"
    manifest=json.loads(manifest_path.read_text(encoding="utf8"))
    entries=copy.deepcopy(manifest["themes"]["devil"])
    records=json.loads((HERE/"devil-redraw/sources.json").read_text(encoding="utf8"))
    proof={"approved_revision":REVISION,"layout_theme":"devil","staged_parts":{},"presets":{}}
    proof["proposals"] = {}
    load_weapon("horde")
    swords = sword_halves()
    for preset in PRESETS:
        folder=runtime.APPEARANCE/f"Themes/devil/Parts/{preset}"
        targets=sorted(folder.glob("*.tga"))
        if len(targets)!=16:
            raise ValueError("approved Devil part inventory changed")
        for part in targets:
            raw=approved(part)
            if raw!=part.read_bytes():
                raise ValueError(f"approved Devil mismatch at {part}")
            write(STAGE/f"Themes/devil2/Parts/{preset}"/part.name,raw)
            proof["staged_parts"][f"{preset}/{part.name}"]=hashlib.sha256(raw).hexdigest()
        parts = actual_parts("devil",preset)
        g = GEOM[preset]
        top = g["surface_bounds"]["top"]
        x1,y1,x2,_ = map(int,g["desired_surround_outer"])
        joins = next(record["proposals"] for record in records if record["preset"]==preset)
        proof["presets"][preset]={}
        proof["proposals"][preset]=[]
        for entry in entries[preset]:
            side=entry["anchor"].removeprefix("end_")
            base, tiles=native_support(preset,entry,joins)
            ox = 0 if side=="left" else x2
            full = parts.crop((ox, y1-top, ox+base.width, y1-top+base.height))
            full.alpha_composite(base)
            tile = read_image(folder/"surround_edge_bottom.tga")
            rail_base = extend(base, (ox, y1), g, tile)
            decorated, facts = captured_inlays(preset, side, rail_base, np.asarray(full)[:,:,3], swords)
            proof["presets"][preset][side]=facts
            for name,box,original in tiles:
                cropped=decorated.crop(box)
                target=original.copy()
                target.paste(cropped,(0,0))
                if name.endswith(".png") or preset=="fhd":
                    # The innermost registered sprite carries the horizontal face
                    # over the mitre. The 48 approved base textures stay byte-exact.
                    b = g["border"]
                    extended = Image.new("RGBA", (cropped.width+b, cropped.height))
                    extended.paste(cropped, (0 if side=="left" else b, 0))
                    corner_x = x1 if side=="left" else x2-b
                    phase = (np.arange(corner_x, corner_x+b)-x1-b) % g["part_sizes"]["edge"]
                    corner = Image.fromarray(np.asarray(tile)[:b, phase])
                    extended.paste(corner, (cropped.width if side=="left" else 0,
                                            int(g["desired_surround_outer"][3])-b-y1-box[1]))
                    if name.endswith(".tga"):
                        entry["width"] = extended.width
                        entry["canvas"][0] = 1 << (extended.width-1).bit_length()
                        if side=="right":
                            entry["offset"][0] -= b
                        target = Image.new("RGBA", tuple(entry["canvas"]))
                        target.paste(extended)
                    else:
                        target = extended
                        proof["proposals"][preset].append(dict(file=name, side=side, x=ox+box[0]-(b if side=="right" else 0),
                                                               y=y1+box[1], width=target.width,height=target.height))
                if name.endswith(".tga"):
                    entry["file"]=name.replace("Themes/devil/","Themes/devil2/",1)
                    write(STAGE/entry["file"],runtime.hud_parts.tga_bytes(target))
                else:
                    save_image(OUT/name,target)
    write_json(OUT/"weapon-registration.json",proof)
    manifest["themes"]["devil2"]=entries
    write_json(manifest_path,manifest)
    background=capture(CAPTURE)
    for preset in PRESETS:
        previews("devil2",preset,entries[preset],OUT,background,appearance_root=STAGE,layout_theme="devil")
    print("STAGED devil2 parts=48 native_ornaments=6 captured_halves=12")


if __name__=="__main__":
    build()
