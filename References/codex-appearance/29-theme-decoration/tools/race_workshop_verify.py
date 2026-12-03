"""Inspect painted native shoulder and pillar pixels in the placed fantasy HUD."""
import hashlib
import json
import numpy as np
from PIL import Image

import native_redraw as pack


def flat_windows(image,active):
    rgb=np.asarray(image,dtype="uint32")[:,:,:3]
    h,w=active.shape
    if w<10 or h<5:
        return 0
    code=(rgb[:,:,0]<<16)|(rgb[:,:,1]<<8)|rgb[:,:,2]
    equal=active.copy()
    for y in range(5):
        row=code[y:h-4+y]
        same=active[y:h-4+y]
        for x in range(10):
            equal[:h-4,:w-9]&=(row[:,x:w-9+x]==code[:h-4,:w-9]) & same[:,x:w-9+x]
    return int(equal[:h-4,:w-9].sum())


def verify(theme,checks,geometry,fingerprints):
    folder=pack.output_for(theme)
    manifest=json.loads((pack.HERE/"ornaments.json").read_bytes())["themes"][theme]
    sources=json.loads((folder/"native-sources.json").read_bytes())
    arts={}
    for rec in sources:
        preset=rec["preset"]
        path=pack.ROOT/rec["source"]
        actual=hashlib.sha256(path.read_bytes()).hexdigest()
        fingerprints[path.relative_to(pack.ROOT).as_posix()]=actual
        arts[preset]=actual
        checks.add(f"{preset}-native-paint-source",actual==rec["source_sha256"] and path.name==f"r322-{preset}-paint.png",
                   dict(painting=rec["source"],sha256=actual,placements=rec["cells"]),
                   "each preset uses its own original painting and registered source cells")
    checks.add("independently-painted-presets",len(set(arts.values()))==len(geometry)==3,arts,"three distinct ImageGen originals")
    for preset,g in geometry.items():
        _,product=pack.complete_layer(theme,preset,manifest[preset],folder)
        top,rail=g["surface_bounds"]["top"],g["ribbon"][1]
        split=g["surface_bounds"]["split"]
        x1,y1,x2,_=map(int,g["desired_surround_outer"])
        b=g["border"]
        rec=next(r for r in sources if r["preset"]==preset)
        sides={}
        for side,lo in (("left",0),("right",x2)):
            region=product.crop((lo,0,lo+x1,rail-top))
            box=region.getchannel("A").point(lambda a:255 if a>=30 else 0).getbbox()
            if box is None:
                checks.add(f"{preset}-{side}-visible-shoulder",False,{}, "paint visible outside Dominos")
                continue
            pixels=np.array(region.crop(box)).astype(int)
            if side=="right":
                pixels=pixels[:,::-1]
            sides[side]=pixels
            h,w=pixels.shape[:2]
            r,green,blue,a=pixels.transpose(2,0,1)
            if theme=="dwarf":
                colour=(r>=125)&(r-green>=25)&(green-blue>=12)&(a>=180)
            else:
                colour=(green-r>=10)&(blue-r>=7)&(green>=58)&(a>=80)
            ridge=np.where(a>96,np.arange(h)[:,None],h).min(axis=0)
            roof=[float(ridge[round(w*i):max(round(w*i)+1,round(w*(i+.12)))].mean()) for i in (.1,.45,.78)]
            gap=box[0] if side=="left" else x1-box[2]
            world=[lo+box[0],top+box[1],lo+box[2],top+box[3]]
            fits=(world[2]==x1 if side=="left" else world[0]==x2)
            mounted=rec.get("mounts",{}).get(side)
            if mounted:
                registered=Image.open(folder/f"{preset}-registered-shoulder-{side}.png").convert("RGBA")
                raw=np.asarray(registered)
                raw=raw if side=="left" else raw[:,::-1]
                contact=np.flatnonzero(raw[y1-top:rail-top,x1-1,3]>=230)
                wrap_y,wrap_x=np.where(raw[:y1-top,x1:,3]>=100)
                sleeve=np.count_nonzero(raw[y1-top:rail-top,x1:,3])
                checks.add(f"{preset}-{side}-native-mount",fits and len(contact)>=b and len(wrap_x)>0 and sleeve==0,
                    dict(visible_world_xyxy=world,bare_rail_to_screen_edge_px=gap,opaque_body_contact_rows=len(contact),
                         horn_above_corner_width_px=int(max(wrap_x)+1) if len(wrap_x) else 0,
                         raw_pixels_inside_frame=int(sleeve)), "the body stands flush outside and its raised tip wraps over the corner")
            else:
                expected=next(o for o in rec["operations"] if o["label"]=="shoulder-"+side)
                checks.add(f"{preset}-{side}-native-mount",fits and abs(h-expected["output_size"][1])<=2 and abs(w-expected["output_size"][0])<=2
                           and .72*expected["intended_height"]<=h<=1.32*expected["intended_height"],
                           dict(visible_world_xyxy=world,width_px=w,height_px=h,bare_rail_to_screen_edge_px=gap,placed_art=expected),
                           "the native painted ornament meets the outside of the jamb and sits on the rail")
            accent_rows=[int(v.sum()) for v in np.array_split(colour,2)]
            if theme=="dwarf":
                if mounted:
                    inv=mounted["inverse_affine"]
                    vectors=np.array([[inv[0],inv[3]],[inv[1],inv[4]]])
                    angle=float(np.degrees(np.arccos(np.dot(*vectors)/np.prod(np.linalg.norm(vectors,axis=1)))))
                    # Read the table away from the horn, at fixed world columns on its heel.
                    table=raw[y1-top-3:y1-top+4,:x1,3]
                    first=np.argmax(table>=160,axis=0)
                    lengths=[len(v) for v in np.split(np.flatnonzero((first==3)&(table[3]>=160)),
                             np.flatnonzero(np.diff(np.flatnonzero((first==3)&(table[3]>=160)))!=1)+1)]
                    checks.add(f"{preset}-{side}-rigid-hammer-and-table",abs(angle-90)<1e-6 and max(lengths)>=b
                               and mounted["hammer_anvil_contact_pixels"]>0 and world[1]>top,
                               dict(angle_degrees=angle,one_rotation_degrees=mounted["rotation_degrees"],
                                    level_table_world_y=y1,level_table_run_px=max(lengths),
                                    head_touch_pixels=mounted["hammer_anvil_contact_pixels"],visible_top_y=world[1]),
                               "perpendicular axes under one rigid transform; seated head and a horizontal table level with the frame")
                ok=gap>0 and min(accent_rows)>0 and (roof[0]>roof[1] if mounted else roof[0]>roof[1]>roof[2]) and (preset!="uhd" or 220<=w<=280)
                checks.add(f"{preset}-{side}-forge-ridge",ok,dict(opaque_forge_colours_by_half=accent_rows,
                           ridge_rows_outer_to_inner=roof,ornament_width=w,untouched_outer_rail=gap),
                           "anvil and rune-bearing head sit high at Dominos; the sloped handle ends before the outer edge")
            else:
                bone=(r>90)&(green>85)&(blue>60)&(np.abs(r-green)<54)&(r>blue)&(a>160)
                checks.add(f"{preset}-{side}-mask-accent",min(accent_rows)>0 and bone.sum()>h,
                           dict(teal_pixels_by_half=accent_rows,visible_ivory_pixels=int(bone.sum())),
                           "both the upper and lower mask have teal art and visible bone or tusk highlights")
        if theme=="troll" and len(sides)==2:
            l,r=sides.values()
            h,w=min(l.shape[0],r.shape[0]),min(l.shape[1],r.shape[1])
            diff=int(np.any(l[-h:,-w:]!=r[-h:,-w:],axis=2).sum())
            checks.add(f"{preset}-distinct-mask-carvings",diff>h*w*.08,
                       dict(compared_pixels=h*w,nonmatching_reflected_pixels=diff),"separate painted mask ornaments on the two sides")
        flat={}
        part_dir=pack.runtime.APPEARANCE/f"Themes/{theme}/Parts/{preset}"
        for name in ("deck_joint","surround_edge_left","surround_edge_right","band_fill","band_cap_left","band_cap_right","deck_fill"):
            with Image.open(part_dir/(name+".tga")) as im:
                pixels=np.asarray(im.convert("RGBA"))
            active=(pixels[:,:,3]>0)&(pixels[:,:,3]!=92)
            flat[name]=flat_windows(pixels,active)
            if name in ("deck_joint","surround_edge_left","surround_edge_right"):
                shaft=pixels
                if name=="deck_joint":
                    shaft=shaft[3*b:g["status"][1]-split-2*b]
                r,green,blue,a=shaft.astype(int).transpose(2,0,1)
                active=a>=180
                accents=((r>=120)&(r-green>=25)&(green-blue>=12)&active if theme=="dwarf" else
                         ((green-r>=4)&(green-blue>=1)&active))
                sections=[int(zone.sum()) for zone in np.array_split(accents,3)]
                checks.add(f"{preset}-{name}-painted-shaft",min(sections)>0,dict(accent_pixels_by_vertical_third=sections),
                           "painted rune or vine detail is present down the native shaft")
        for entry in manifest[preset]:
            with Image.open(pack.runtime.APPEARANCE/entry["file"]) as im:
                pixels=np.asarray(im.convert("RGBA"))[:entry["height"],:entry["width"]]
            flat[entry["anchor"]]=flat_windows(pixels,pixels[:,:,3]>0)
        checks.add(f"{preset}-flat-10x5",not any(flat.values()),flat,"no visible constant RGB rectangle of 10 by 5 in rails or ornaments")
        with Image.open(part_dir/"surround_edge_bottom.tga") as im:
            rail_pixels=np.asarray(im.convert("RGB"))[:b,:64]
        lum=rail_pixels@[.2126,.7152,.0722]
        widthwise=np.ptp(lum,axis=1)
        checks.add(f"{preset}-short-rail-grain",float(widthwise.max())<19 and float(widthwise.mean())>0.45,
                   dict(native_tile_texels=64,peak_row_luminance_span=float(widthwise.max()),mean_row_span=float(widthwise.mean())),
                   "low-contrast painted grain on the native rail tile, without recurring bright motifs or flat rows throughout")
        with Image.open(folder/f"{preset}-gameplay-sample.png") as sample:
            for side,lo,hi in (("left",0,x1+7*b),("right",x2-7*b,product.width)):
                crop_y=max(0,y1-top-2*b)
                if rec.get("mounts"):
                    bounds=product.crop((lo,0,hi,rail-top)).getchannel("A").getbbox()
                    if bounds:
                        crop_y=max(0,min(crop_y,bounds[1]-b))
                sample.crop((lo,crop_y,hi,split-top+5*b)).save(folder/f"{preset}-corner-{side}-1x.png")
            cx=g["joints"][0]
            sample.crop((cx-5*b,rail-top-b,cx+5*b,g["status"][3]-top)).save(folder/f"{preset}-divider-1x.png")
    return dict(native_paintings=arts)
