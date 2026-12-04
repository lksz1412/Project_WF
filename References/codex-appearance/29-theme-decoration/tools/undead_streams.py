"""Fit the FHD Forsaken shoulders and four independent painted overflow heads to game textures."""
import hashlib
import json

import numpy as np
from PIL import Image

import native_redraw as art

ART = art.HERE / "artwork/race-redraw/undead"
OUT = art.output_for("undead")
PRESETS = ("fhd", "qhd", "uhd")


def source_cells(key):
    item = json.loads((ART / "prompt-set.json").read_bytes())["review_220x"]["paintings"][key]
    path = ART / item["paint"]
    if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
        raise ValueError(f"Unregistered Undercity painting: {path}")
    with Image.open(path) as image:
        sheet = image.convert("RGBA")
    return [sheet.crop(tuple(box)) for box in item["source_boxes"]], item


def native_colour(image):
    """Move sulfur yellow into the approved plague green, retaining the painted meniscus and relief."""
    a = np.asarray(image).copy()
    r, g, b = a[:, :, :3].astype(float).transpose(2, 0, 1)
    liquid = np.clip((np.minimum(r, g)-b-10)/46, 0, 1) * np.clip((g-.72*r)/25, 0, 1)
    a[:, :, 0] = np.rint(r * (1 - .36 * liquid)).astype("uint8")
    a[:, :, 1] = np.rint(np.minimum(255, g * (1 + .11 * liquid))).astype("uint8")
    return Image.fromarray(a)


def fhd_shoulder(side):
    cells, record = source_cells("fhd-" + side)
    cut = cells[0]
    inset = round(cut.width * .007)
    # Trim to the plane of the vertical docking face, keeping it solid at the last texel.
    cut = cut.crop((0, 0, cut.width-inset, cut.height) if side == "left"
                   else (inset, 0, cut.width, cut.height))
    height = 59 if side == "left" else 60
    native = native_colour(cut.resize((55, height), Image.Resampling.LANCZOS))
    if side=="right":
        from undead_backplates import right_bank_fall
        native=right_bank_fall(native,"fhd")
    return native, record


def stone_shaft(page, original, geometry):
    """Retain the underlying carved watercourse as a muted wet stain below the four custom outlets."""
    shaft = np.asarray(original.convert("RGB")).astype(float)
    red, green, blue = shaft.transpose(2,0,1)
    # The original violet masonry keeps its light. Only the green mineral and water pigments change value.
    saturation = np.clip((green-np.maximum(red,blue)-6)/18,0,1)
    target = np.minimum(green,73+.11*np.maximum(green-72,0))
    shaded = shaft * (1-saturation*(1-target/np.maximum(green,1)))[:,:,None]
    flowing = (green>=72)&(green-red>=17)&(green-blue>=27)
    shaded[:,:,0] = np.where(flowing,np.minimum(shaded[:,:,0],shaded[:,:,1]-17),shaded[:,:,0])
    shaded[:,:,2] = np.where(flowing,np.minimum(shaded[:,:,2],shaded[:,:,1]-27),shaded[:,:,2])
    paint = Image.fromarray(np.uint8(np.clip(np.rint(shaded),0,255)))
    alpha = page.getchannel("A")
    pad = (geometry["part_sizes"]["joint"]-paint.width)//2
    page.paste(paint,(pad,geometry["border"]))
    page.putalpha(alpha)


def widened_outlet(cell, index):
    """Register more of the native width to the painted liquid while keeping both cut stone edges."""
    centre = (.20,.425,.755,.56)[index-1]
    src = [0,centre-.085,centre+.085,1]
    dst = [0,centre-.16,centre+.16,1]
    w,h = cell.size
    knots = [round(x*w) for x in dst]
    result = Image.new("RGBA", cell.size)
    for i in range(3):
        a,b = knots[i:i+2]
        piece = cell.crop((round(src[i]*w),0,round(src[i+1]*w),h))
        result.paste(piece.resize((b-a,h),Image.Resampling.LANCZOS),(a,0))
    return result


def divider_face(cell, index, width, height, border, joint, joint_width):
    """Fit the independent lip to the actual channels of the shared shaft."""
    n=height-border
    lip=native_colour(widened_outlet(cell,index).resize((width,n),Image.Resampling.LANCZOS)).convert("RGB")
    painted=np.asarray(lip,dtype=float)
    x=(joint_width-width)//2
    post=np.asarray(joint.crop((x,border,x+width,height)).convert("RGB"),dtype=float)
    def wetness(rgb):
        return rgb[...,1]-np.maximum(rgb[...,0],rgb[...,2])
    core=wetness(post[-1])
    coords=np.arange(width)
    target=np.average(coords,weights=np.maximum(0,core-15))
    upstream=wetness(painted[:max(2,n//4)]).clip(0).sum(axis=0)
    outlet=np.average(coords,weights=upstream)
    pigment=np.median(painted[wetness(painted)>=np.percentile(wetness(painted),94)],axis=0)
    takeover=(.60,.48,.55,.68)[index-1]
    result=np.empty_like(painted)
    for row,t in enumerate(np.linspace(0,1,n)):
        centre=outlet+(target-outlet)*min(1,t/takeover)
        uv=np.interp(coords,[0,centre,width-1],[0,outlet,width-1])
        face=np.stack([np.interp(uv,coords,channel) for channel in painted[row].T],axis=1)
        mix=np.clip((t-.18)/(takeover-.18),0,1)
        mix=mix*mix*(3-2*mix)
        relief=np.clip((wetness(post[row])-10)/32,0,1)[:,None]
        glow=relief*np.clip((1-t)/.52,0,1)*.90
        shaft=post[row]+glow*(pigment-post[row])
        result[row]=face*(1-mix)+shaft*mix
    result[-1]=np.asarray(joint.crop((x,height,x+width,height+1)).convert("RGB"))[0]
    return Image.fromarray(np.uint8(np.clip(np.rint(result),0,255))),round(n*takeover)


def update_preset(pack, preset, original_shaft):
    g = art.GEOM[preset]
    b = g["border"]
    by_name = {r["anchor"]: r for r in pack["entries"]}
    stone_shaft(pack["parts"]["deck_joint"],original_shaft,g)
    sheets, tile_source = source_cells(preset+"-dividers")
    info = dict(divider_source=tile_source["paint"], divider_sha256=tile_source["sha256"], dividers={})
    for i, cell in enumerate(sheets, 1):
        name = f"divider{i}_top"
        row = by_name[name]
        w, h = row["width"], row["height"]
        page = pack["ornaments"][name]
        face, outlet_height = divider_face(cell,i,w,h,b,pack["parts"]["deck_joint"],g["part_sizes"]["joint"])
        # The leading border belongs to the horizontal rail; the remaining rectangle is the wet stone face.
        original_alpha = page.getchannel("A")
        page.paste(face, (0, b))
        page.putalpha(original_alpha)
        info["dividers"][name] = dict(file=row["file"], face=[0,b,w,b+outlet_height], shaft_join=[0,b+outlet_height,w,h], source_box=tile_source["source_boxes"][i-1])

    if preset == "fhd":
        width = g["screen"][0]
        top = g["surface_bounds"]["top"]
        seat = g["ribbon"][1] - top
        cap = g["part_sizes"]["cap"]
        details = pack["record"]["waterworks"]
        details["hands_per_pool"] = 2
        info["shoulders"] = {}
        for side in ("left", "right"):
            shoulder, source = fhd_shoulder(side)
            y = seat - shoulder.height
            drawing = Image.new("RGBA", (shoulder.width, seat))
            drawing.paste(shoulder, (0, y))
            world_x = 0 if side == "left" else width - shoulder.width
            box = [world_x, top+y, world_x+shoulder.width, top+seat]
            details["shoulder_boxes"][side] = box
            details["backplates"][side] = dict(source=source["paint"],sha256=source["sha256"],
                   arrangement="one painted plane behind two separate arms with two exposed outflows")
            pack["corners"][side].paste(drawing, (0,0))
            # Band caps own the outside columns above the rail and end ornaments own the remaining columns.
            strip_x = 0 if side == "left" else shoulder.width - cap
            cap_box = (strip_x, 0, strip_x+cap, seat)
            pack["parts"]["band_cap_"+side].paste(drawing.crop(cap_box), (0,0))
            drawing.paste((0,0,0,0), cap_box)
            pack["ornaments"]["end_"+side].paste(drawing, (0,0))
            info["shoulders"][side] = dict(paint=source["paint"], sha256=source["sha256"],
                                             source_box=source["source_boxes"][0], world_box=box)
    pack["record"]["review_220x"] = info
    from undead_backplates import RIGHT_FALL
    pack["record"]["review_232x"] = dict(
        divider_paint=tile_source["paint"], shaft="deck_joint.tga",
        contact_world_y=g["surface_bounds"]["split"]+by_name["divider1_top"]["height"],
        right_bank_water_cut=RIGHT_FALL[preset][0], right_bank_destination=RIGHT_FALL[preset][1],
        water_cut_origin="top-left of FHD painted shoulder or QHD/UHD backplate layer")


def render_evidence():
    from shipped_ornament_samples import render, registered_layers

    render("undead")
    for preset, g in art.GEOM.items():
        b = g["border"]
        split, top = (g["surface_bounds"][k] for k in ("split","top"))
        with Image.open(OUT/f"{preset}-gameplay-sample.png") as sample:
            # Stack crops horizontally at unchanged scale to compare the four outlets at their actual size.
            patches = [sample.crop((x-2*b-1, split-top, x+2*b+1, split-top+5*b)) for x in g["joints"]]
            sheet = Image.new(sample.mode, (sum(c.width for c in patches), patches[0].height))
            for i, patch in enumerate(patches):
                sheet.paste(patch, (i*patch.width,0))
            art.save_image(OUT/f"{preset}-divider-streams-1x.png",sheet)
        base, ring, under, over, _, _ = registered_layers("undead", preset)
        for layer in (under, ring, over):
            base.alpha_composite(layer)
        edge = int(g["desired_surround_outer"][3])
        current = base.crop((0,edge-b-8-top,base.width,split+b+8-top))
        with Image.open(OUT/f"{preset}-rails-0256-1x.png") as prior:
            if prior.size != current.size:
                raise ValueError(f"Reviewed {preset} rail has a different size")
            pair = Image.new("RGBA", (base.width, 2*current.height+4), "#555555")
            pair.paste(prior,(0,0))
            pair.paste(current,(0,prior.height+4))
        art.save_image(OUT/f"{preset}-rails-1x.png",pair)


def update_shipped():
    from undead_redraw import UndercityAtlas
    from shipped_ornament_samples import load_rgba, manifest

    app = art.runtime.APPEARANCE
    records = json.loads((OUT/"native-sources.json").read_bytes())
    for record in records:
        preset = record["preset"]
        parts, ornaments, corners = {}, {}, {}
        targets = {}
        rows = manifest("undead", preset)
        for row in rows:
            name = row["anchor"]
            if name.endswith("_top") or (preset=="fhd" and name.startswith("end_")):
                path = app / row["file"]
                ornaments[name] = load_rgba(path)
                targets[path] = ornaments[name]
        joint_path = app / "Themes/undead/Parts" / preset / "deck_joint.tga"
        parts["deck_joint"] = load_rgba(joint_path)
        targets[joint_path] = parts["deck_joint"]
        if preset == "fhd":
            for side in ("left", "right"):
                name = "band_cap_"+side
                path = app / "Themes/undead/Parts/fhd" / (name+".tga")
                parts[name] = load_rgba(path)
                targets[path] = parts[name]
                corners[side] = load_rgba(OUT/f"fhd-registered-shoulder-{side}.png")
        pack = dict(parts=parts, ornaments=ornaments, corners=corners, entries=rows,record=record)
        update_preset(pack, preset, UndercityAtlas(preset).shaft)
        for path, page in targets.items():
            art.write(path, art.runtime.hud_parts.tga_bytes(page))
        for side, canvas in corners.items():
            art.save_image(OUT/f"fhd-registered-shoulder-{side}.png",canvas)
    art.write_json(OUT/"native-sources.json",records)
    render_evidence()


if __name__ == "__main__":
    update_shipped()
