"""Fit each native anvil around the action bars and continue its iron into the surround."""
import json
from functools import lru_cache

import numpy as np
from PIL import Image, ImageFilter

import native_redraw as art
from chat_top_rail import horizontal_corners
from native_redraw_verify import digest
from shipped_ornament_samples import load_rgba, manifest, render
import subprocess
import sys

THEME = "dwarf"
ART = art.HERE / "artwork/race-redraw/dwarf"
OUT = art.output_for(THEME)
RAIL_PAINT = ART / "00-0x-rail-grain.png"


@lru_cache(maxsize=3)
def painting(preset):
    source = load_rgba(ART / f"r336-{preset}-anvil.png")
    alpha = np.asarray(source.getchannel("A"))
    left, _, right, _ = Image.fromarray((alpha >= 180).astype("uint8")).getbbox()
    centre = left + round(.535 * (right-left))
    opaque = np.flatnonzero(alpha[:,centre] >= 245)
    box = (left, int(opaque[0])+1, right, int(opaque[-1])+1)
    return source.crop(box), box


@lru_cache(maxsize=3)
def glass_swatch(preset):
    source, _ = painting(preset)
    w, h = source.size
    face = source.crop((round(.37*w),round(.15*h),round(.75*w),round(.30*h))).convert("L")
    tile = face.resize((256,128),Image.Resampling.LANCZOS)
    grain = np.asarray(tile,dtype=float) - np.asarray(tile.filter(ImageFilter.GaussianBlur(3)),dtype=float)
    grain = np.rint(np.clip(grain/max(1.,np.std(grain))*2.6,-5,5)).astype(int)
    return (np.array([20,17,15])+grain[:,:,None]).astype("uint8")


def glass_rgb(preset, x, y):
    tile = glass_swatch(preset)
    return tile[y % tile.shape[0], x % tile.shape[1]]


def native_anvil(preset):
    g = art.GEOM[preset]
    height = g["ribbon"][1] - int(g["desired_surround_outer"][1])
    width = round(1.77 * height)
    source, box = painting(preset)
    pixels = np.array(source.resize((width,height),Image.Resampling.LANCZOS))
    pixels[pixels[:,:,3]<6] = 0
    # The existing painted fissures lie under the horn and in the stepped foot.
    # Use their own warm pigment as the selection; keep the silhouette and polished lip intact.
    rgb = pixels[:,:,:3].astype(float)
    red, green, blue = np.moveaxis(rgb,2,0)
    amount = np.clip((red-green-5)/19,0,.78)
    amount[(green-blue<3) | (red>108) | (pixels[:,:,3]<220)] = 0
    amount[:g["border"]] = 0
    with Image.open(ART/f"r322-{preset}-paint.png") as atlas:
        paint = np.asarray(atlas.convert("RGB")).astype(int)
    r,gc,bc = np.moveaxis(paint,2,0)
    embers = paint[(r>145)&(r<210)&(gc>62)&(gc<115)&(bc<48)]
    ember = np.median(embers,axis=0)
    pixels[:,:,:3] = np.rint(rgb + amount[:,:,None]*(ember-rgb)).astype("uint8")
    return Image.fromarray(pixels), round(.535*width), box


def iron_tile(source, box, size):
    w,h = source.size
    bounds = tuple(round(p*scale) for p,scale in zip(box,(w,h,w,h)))
    half = source.crop(bounds).convert("RGB").resize((size[0]//2,size[1]),Image.Resampling.LANCZOS)
    face = np.asarray(half)
    return np.concatenate((face,face[:,::-1]),axis=1)


def replace_face(parts, name, face):
    image = np.array(parts[name])
    h,w = face.shape[:2]
    image[:h,:w,:3] = face
    parts[name] = Image.fromarray(image)


@lru_cache(maxsize=9)
def rail_grain(preset, width):
    """Grade a native-size cut of painted iron against the existing anvil's lip."""
    b = art.GEOM[preset]["border"]
    swatch = ("fhd", "qhd", "uhd").index(preset)
    with Image.open(RAIL_PAINT) as plate:
        x = (plate.width - width) // 2
        y = (2 * swatch + 1) * plate.height // 6 - b // 2
        margin = 6
        face = plate.crop((x-margin, y-margin, x+width+margin, y+b+margin)).convert("L")
    fine = np.asarray(face, dtype=float) - np.asarray(face.filter(ImageFilter.GaussianBlur(1.5)), dtype=float)
    grain = np.tanh(fine[margin:margin+b, margin:margin+width] / 3)
    grain -= grain.mean(axis=1, keepdims=True)
    sigma = grain.std(axis=1, keepdims=True)
    if np.any(sigma == 0):
        raise ValueError(f"{preset}: flat row in painted rail swatch")
    grain *= 2.75 / sigma
    source, _ = painting(preset)
    lip = iron_tile(source,(.35,.15,.70,.25),(64,b)).mean(axis=1,keepdims=True)*.78
    return np.rint(lip+grain[:,:,None]).clip(0,255).astype("uint8")


def exterior_rail(preset):
    g=art.GEOM[preset]
    left,_,right,_=map(int,g["desired_surround_outer"])
    width=g["screen"][0]
    count=left+width-right
    exterior=rail_grain(preset,count)
    edge=rail_grain(preset,g["part_sizes"]["edge"])
    world=np.r_[0:left,right:width]
    distance=np.where(world<left,left-1-world,world-right)
    weight=np.minimum(1,distance/4)[None,:,None]
    contact=edge[:,(world-left-g["border"])%edge.shape[1]]
    return np.rint(contact*(1-weight)+exterior*weight).astype("uint8")


def surround(preset, parts, sprite, cut):
    g = art.GEOM[preset]
    border, period = g["border"], g["part_sizes"]["edge"]
    left, _, right, _ = map(int,g["desired_surround_outer"])
    source, _ = painting(preset)
    top = iron_tile(source,(.49,0,.622,border/sprite.height),(period,border))
    bottom = rail_grain(preset,period)
    band = rail_grain(preset,g["part_sizes"]["fill"])
    replace_face(parts,"surround_edge_top",top)
    replace_face(parts,"surround_edge_bottom",bottom)
    # Both jambs are cut from the same hammered web; reflect vertically for a continuous 64px tile.
    sw,sh = source.size
    web = source.crop((round(.49*sw),round(.30*sh),round(.57*sw),round(.74*sh))).convert("RGB")
    half = np.asarray(web.resize((border,period//2),Image.Resampling.LANCZOS))
    steel = np.concatenate((half,half[::-1]),axis=0).copy()
    native = np.asarray(sprite)[:,:,:3].astype(float)
    lip = native[border-1,cut-1:cut+1].mean(axis=0)
    for y in range(3):
        for row in (y,period-1-y):
            steel[row,[0,-1]] = np.rint(lip*(1-y/3)+steel[row,[0,-1]]*(y/3))
    for side, corner, dx in (("left","tl",left),("right","tr",right-border)):
        phase = (np.arange(dx,dx+border)-left-border) % period
        tile = top[:,phase].copy()
        edgecol = cut-1 if side=="left" else cut
        weight = np.linspace(0,1,border)[None,:,None]
        if side=="right":
            weight = 1-weight
        tile = np.rint(native[:border,edgecol:edgecol+1]*(1-weight)+tile*weight).astype("uint8")
        # Match the continuous top edge at the junction without introducing a second side texture.
        tile[-1,1:-1] = steel[0,1:-1]
        replace_face(parts,"surround_corner_"+corner,tile)
        replace_face(parts,"surround_edge_"+side,steel)
    for name,origin in (("band_cap_left",0),("band_fill",g["part_sizes"]["cap"]),
                        ("band_cap_right",g["screen"][0]-g["part_sizes"]["cap"])):
        rgba = np.array(parts[name])
        y = g["ribbon"][1]-g["surface_bounds"]["top"]
        width = art.SIZES[preset][name]["width"]
        phase = (np.arange(width)+origin-g["part_sizes"]["cap"])%band.shape[1]
        rgba[y:y+border,:width,:3] = band[:,phase]
        parts[name] = Image.fromarray(rgba)
    horizontal_corners(parts,g)


def add_glass(preset, parts):
    g = art.GEOM[preset]
    cap, screen, b = g["part_sizes"]["cap"],g["screen"][0],g["border"]
    for name, origin in (("deck_cap_left",0),("deck_fill",cap),("deck_cap_right",screen-cap)):
        rgba = np.array(parts[name])
        y,x = np.indices(rgba.shape[:2])
        mask = rgba[:,:,3] == 92
        rgba[mask,:3] = glass_rgb(preset,x[mask]+origin-cap,y[mask]-b)
        parts[name] = Image.fromarray(rgba)


def build(preset, record):
    g = art.GEOM[preset]
    app = art.runtime.APPEARANCE
    directory = app/f"Themes/dwarf/Parts/{preset}"
    files = sorted(directory.glob("surround_*.tga"))+[directory/(n+".tga") for n in ("deck_fill","deck_cap_left","deck_cap_right","band_fill","band_cap_left","band_cap_right")]
    parts = {p.stem:load_rgba(p) for p in files}
    sprite, cut, box = native_anvil(preset)
    surround(preset,parts,sprite,cut)
    add_glass(preset,parts)
    for path in files:
        art.write(path,art.runtime.hud_parts.tga_bytes(parts[path.stem]))

    screen=g["screen"][0]
    wall,table,right,_=map(int,g["desired_surround_outer"])
    top,split=g["surface_bounds"]["top"],g["surface_bounds"]["split"]
    xoffset = {"left":wall-cut, "right":right}
    cuts = {"left":(0,0,cut,sprite.height),"right":(cut,0,sprite.width,sprite.height)}
    artwork = Image.new("RGBA",(screen,split-top))
    for side,rect in cuts.items():
        artwork.paste(sprite.crop(rect),(xoffset[side],table-top))
    # Cut the exposed shoulders from different runs of the same painted metal. They end at
    # the ring; the common 64px tile never extends into these variable-width native pages.
    face = exterior_rail(preset)
    row = int(g["desired_surround_outer"][3])-g["border"]-top
    for x0,strip in ((0,face[:,:wall]),(right,face[:,wall:])):
        artwork.paste(Image.fromarray(strip).convert("RGBA"),(x0,row))
    pages={e["anchor"]:e for e in manifest(THEME,preset)}
    file_names = []
    for side in ("left","right"):
        entry=pages["end_"+side]
        x=(0 if side=="left" else screen)+entry["offset"][0]
        w,h=entry["width"],entry["height"]
        page=Image.new("RGBA",tuple(entry["canvas"]))
        page.paste(artwork.crop((x,0,x+w,h)),(0,0))
        art.write(app/entry["file"],art.runtime.hud_parts.tga_bytes(page))
        bound=(0,0,wall,split-top) if side=="left" else (right,0,screen,split-top)
        art.save_image(OUT/f"{preset}-registered-shoulder-{side}.png",artwork.crop(bound))
        file_names.append(entry["file"])
    for join in record["proposals"]:
        x,w,h=join["x"],join["width"],join["height"]
        section=artwork.crop((x,join["y"]-top,x+w,join["y"]-top+h))
        art.save_image(OUT/join["file"],section)
        rel=f"Themes/dwarf/Ornaments/{preset}/join_{join['side']}.tga"
        file_names.append(rel)
    source=ART/f"r336-{preset}-anvil.png"
    record.pop("mounts",None)
    record["shoulder_painting"]=dict(source=source.relative_to(art.ROOT).as_posix(),sha256=digest(source.read_bytes()))
    record["split_anvil"]=dict(source_crop=list(box),native_size=list(sprite.size),vertical_cut=cut,
                              world_top=table,rail_y=g["ribbon"][1],horn_x=xoffset["left"],heel_x=right,
                              page_files=file_names,glass_base_rgb=[20,17,15])
    record["chat_background_rgba"]=[20,17,15,92]


def main():
    rows=json.loads((OUT/"native-sources.json").read_bytes())
    for record in rows:
        build(record["preset"],record)
    art.write_json(OUT/"native-sources.json",rows)
    subprocess.run([sys.executable,"-I",str(art.ROOT/"Collection/tools/ornaments_data.py"),"--themes",THEME],check=True)
    render(THEME)


if __name__=="__main__":
    main()
