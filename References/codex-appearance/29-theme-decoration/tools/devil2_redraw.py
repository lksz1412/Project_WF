"""Fit Doomhammer on the left Devil shoulder and Shalamayne on the right."""
import copy
import hashlib
import json
import subprocess

import numpy as np
from PIL import Image
from chat_top_rail import extend

from split_weapon_redraw import load_weapon, WEAPONS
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


def fit_inlay(source, name, side, preset, support):
    """Fit the original half at the inner edge of the actual painted shoulder."""
    window_h, window_w = support.shape
    lower, upper = THICKNESS[preset]
    goal = {"fhd": 48, "qhd": 112, "uhd": 181}[preset]
    g = GEOM[preset]
    rail_y = int(g["ribbon"][1] - g["desired_surround_outer"][1])
    widths = range(max(24, round(goal*.65)), round(goal*1.5)+1)
    for width in sorted(widths, key=lambda w: abs(w-goal)):
        scale = width/source.width
        size = (width, max(1, round(source.height*scale)))
        fitted = source.resize(size, Image.Resampling.LANCZOS)
        x0, _, x1, _ = fitted.getchannel("A").getbbox()
        if x1-x0 > window_w:
            continue
        x = window_w-x1 if side == "left" else -x0
        local_x = x+x0
        art = fitted.crop((x0,0,x1,size[1]))
        a = np.asarray(art)[:,:,3]
        opaque = a>=128
        samples = []
        for col in range(art.width):
            from_outside = (col+x0)/width if side=="left" else 1-(col+x0)/width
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
        rows = range(window_h-art.height+1)
        for y in sorted(rows, key=lambda row: abs(row+art.height-rail_y)):
            available = support[y:y+art.height,local_x:local_x+art.width]
            if np.any(solid & (available<230)):
                continue
            facts = dict(world_local_xy=[x,y], native_half_size=list(size), uniform_scale=scale,
                         sample_x=local_x+sx, sample_rows=[y+sy0,y+sy1],
                         measured_thickness=sy1-sy0, source_half="upper" if side=="left" else "lower")
            return (local_x, y), art, facts
    raise ValueError(f"{preset} {side}: {name} does not fit the approved Devil shoulder")


def shoulder_weapons():
    _, hammer = load_weapon("horde")
    hammer_path = WEAPONS / hammer["source_record"]["upper"]
    whole, source = load_weapon("alliance")
    record = source["source_record"]["r301"]
    level = whole.rotate(record["level_angle_degrees"], Image.Resampling.BICUBIC, expand=True)
    lower = record["cutouts"]["lower"]
    sword_path = WEAPONS / lower["file"]
    sword = read_image(sword_path)
    expected = level.crop((0, record["cut_y"], level.width, level.height))
    if (hashlib.sha256(sword_path.read_bytes()).hexdigest() != lower["sha256"]
            or sword.size != expected.size or sword.tobytes() != expected.tobytes()):
        raise ValueError(f"Levelled Shalamayne cut-out differs from the registered capture: {sword_path.name}")
    return {
        "left": ("doomhammer", hammer_path, "identity", read_image(hammer_path)),
        "right": ("shalamayne", sword_path, "flip-top-bottom", sword.transpose(Image.Transpose.FLIP_TOP_BOTTOM)),
    }


def captured_inlay(preset, side, base, support, weapon):
    name, path, transform, source = weapon
    xy, art, facts = fit_inlay(source, name, side, preset, support)
    decorated = base.copy()
    decorated.alpha_composite(art, xy)
    mask = Image.new("L", base.size)
    mask.paste(art.getchannel("A"), xy)
    layer_name = f"{preset}-{name}-mask-{side}.png"
    save_image(OUT/layer_name, mask)
    save_image(OUT/f"{preset}-weapon-mask-{side}.png", mask)
    facts.update(source=path.name, transform=transform, weapon_mask=layer_name,
                 sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    return decorated, {name: facts}


def build():
    manifest_path=HERE/"ornaments.json"
    manifest=json.loads(manifest_path.read_text(encoding="utf8"))
    entries=copy.deepcopy(manifest["themes"]["devil"])
    records=json.loads((HERE/"devil-redraw/sources.json").read_text(encoding="utf8"))
    proof={"approved_revision":REVISION,"layout_theme":"devil","staged_parts":{},"presets":{}}
    proof["proposals"] = {}
    weapons = shoulder_weapons()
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
            decorated, facts = captured_inlay(preset, side, rail_base, np.asarray(full)[:,:,3], weapons[side])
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
        (OUT/f"{preset}-shalamayne-mask-left.png").unlink(missing_ok=True)
        (OUT/f"{preset}-doomhammer-mask-right.png").unlink(missing_ok=True)
    print("STAGED devil2 parts=48 native_ornaments=6 captured_halves=6")


if __name__=="__main__":
    build()
