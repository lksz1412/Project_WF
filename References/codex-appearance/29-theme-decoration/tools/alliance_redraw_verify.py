"""Check the Alliance casting, its original material and every native or proposed ornament page."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image

import native_redraw_verify as native
from alliance_band import CHAT_PANES, GLASS_ALPHA, NAVY_CROP, SOURCE, SWATCHES, body_end
from shipped_ornament_samples import alliance_corners, extension, native_layout, scene
from ornament_page_checks import audit


def head_reference(kind,preset,name):
    import io
    import subprocess
    from PIL import ImageFilter
    relative=f"Collection/AddOns/DevilForever_Appearance/Themes/alliance/{kind}/{preset}/{name}.tga"
    raw=subprocess.check_output(["git","-C",str(native.ROOT),"show",
                                 "fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859:"+relative])
    before=np.asarray(Image.open(io.BytesIO(raw)).convert("RGBA"))
    if name.startswith("surround_edge_"):
        before=np.tile(before,(1,8,1)) if name.endswith(("top","bottom")) else np.tile(before,(8,1,1))
    ref=before[:,:,:3].astype(float);chroma=ref[:,:,0]-ref[:,:,2]
    core=(chroma>=35)&(ref[:,:,0]>=ref[:,:,1])&(ref[:,:,1]>=ref[:,:,2])
    support=np.asarray(Image.fromarray(core.astype(np.uint8)*255).filter(ImageFilter.MaxFilter(3)))>0
    gold=core|(support&(chroma>6)&(np.ptp(ref,axis=2)>=.12*np.maximum(ref.max(axis=2),1)))
    if name.startswith("surround_corner_b"):
        t,face_end,sill_start,sill_end,gold_start={
            "fhd":(14,6,5,10,9),"qhd":(19,9,6,14,13),"uhd":(28,12,9,21,18)}[preset]
        yy,xx=np.indices((t,t));radius=t*.85
        distance=np.hypot(np.maximum(radius-xx-.5,0),np.maximum(radius-yy-.5,0))
        depth=np.maximum(0,np.floor(np.where((xx<radius)&(yy<radius),radius-distance,np.minimum(xx,yy)))).astype(int)
        former=((depth<face_end)|((t-1-depth>=sill_start)&(t-1-depth<sill_end)))&(depth<gold_start)
        former=former[::-1,::-1 if name.endswith("r") else 1]
        legacy=np.zeros(gold.shape,bool);legacy[:t,:t]=former
        gold&=~(legacy&(ref.mean(axis=2)>=90)&(chroma<35))
    return before,gold&(before[:,:,3]>0)


# Retired alliance pages: the raised box above Dominos and its navy aux backing must stay absent.
RETIRED_ORNAMENTS = ("raised_step",)
RETIRED_PARTS = ("pane_backing_aux",)


def seat_on_rail(pixels,rail_row):
    """Expected left half: its opaque body's lowest row on the rail top, nothing in the rail rows,
    nothing that is not joined to the body. Returns the pixels and the drop in px."""
    from scipy import ndimage
    eight=np.ones((3,3),bool)
    lab,_=ndimage.label(pixels[:rail_row,:,3]>=200,structure=eight)
    sizes=np.bincount(lab.ravel());sizes[0]=0
    body=lab==int(np.argmax(sizes))
    drop=rail_row-1-int(np.nonzero(body.any(axis=1))[0].max())
    out=np.zeros_like(pixels);out[drop:]=pixels[:len(pixels)-drop];out[rail_row:]=0
    seed=np.zeros(out.shape[:2],bool);seed[drop:drop+rail_row]=body[:len(pixels)-drop]
    lab,_=ndimage.label(out[:,:,3]>0,structure=eight)
    out[(lab>0)&~np.isin(lab,np.unique(lab[seed]))]=0
    return out,drop


def verify_pewter(checks,preset,g,root,original,sample,outer,top):
    _,_,plan=native_layout("alliance",preset)
    proof_path=native.artifact_folder("alliance")/"records/r347/measurements.json"
    prior=json.loads(proof_path.read_bytes())
    master_path=native.ROOT/prior["master"]
    source_valid=hashlib.sha256(master_path.read_bytes()).hexdigest()==prior["master_sha256"]
    pages={};alliance_root=root.parents[1]
    names=[("Parts","surround_"+s) for s in ("edge_top","edge_bottom","edge_left","edge_right","corner_tl","corner_tr","corner_bl","corner_br")]
    for kind,name in names:
        before,gold=head_reference(kind,preset,name)
        pixels=np.asarray(Image.open(alliance_root/kind/preset/(name+".tga")).convert("RGBA"))
        metal=(before[:,:,3]>0)&~gold
        expected_alpha=before[:,:,3].copy()
        ref=np.array(prior["presets"][preset]["pages"][name]["matched_master_metal_mean_rgb"])
        body=pixels[metal,:3].astype(float);mean=body.mean(0)
        size=plan["part_sizes"][name]
        w,h=size["width"],size["height"]
        white=metal[:h,:w]&(pixels[:h,:w,:3].mean(2)>200)
        row_fraction=white.sum(1)/w
        empty=before[:,:,3]==0
        warm=pixels[:,:,0].astype(int)-pixels[:,:,2].astype(int)
        extra=metal&(warm>=35)&(pixels[:,:,0]>=pixels[:,:,1])&(pixels[:,:,1]>=pixels[:,:,2])
        pages[name]=dict(metal_mean_rgb=mean.tolist(),master_reference_rgb=ref.tolist(),
                         mean_channel_error=np.abs(mean-ref).tolist(),mean_luma=float(mean@[.299,.587,.114]),
                         gold_rgba=np.array_equal(pixels[gold],before[gold]),gold_pixels=int(gold.sum()),
                         alpha=np.array_equal(pixels[:,:,3],expected_alpha),padding_rgba=np.array_equal(pixels[empty],before[empty]),
                         white_row_max_fraction=float(row_fraction.max()),extra_gold_core=int(extra.sum()),
                         reference="locked R347 canonical source-coordinate footprint")
    checks.add(preset+"-R347-master-metal",source_valid and all(max(p["mean_channel_error"])<=8 for p in pages.values()),pages,
               "canonical same-footprint RGB means within 8; prior footprint evidence bound to unchanged canonical SHA256")
    checks.add(preset+"-R347-HEAD-gold",all(p["gold_rgba"] and p["extra_gold_core"]==0 for p in pages.values()),pages,
               "all HEAD gold/antialias RGBA exact; no new gold core outside immutable support")
    checks.add(preset+"-R347-alpha-padding",all(p["alpha"] and p["padding_rgba"] for p in pages.values()),pages,
               "HEAD alpha and zero-alpha RGBA exact")
    checks.add(preset+"-R347-no-white-metal-row",all(p["white_row_max_fraction"]<.30 for p in pages.values()),pages,
               "zero metal rows with at least 30 percent of drawn width brighter than 200")
    repeats={}
    for name in ("surround_edge_top","surround_edge_bottom","surround_edge_left","surround_edge_right"):
        raw=np.asarray(Image.open(alliance_root/"Parts"/preset/(name+".tga")).convert("RGBA"))
        if name.endswith(("left","right")):raw=raw.transpose(1,0,2)
        raw=raw[:extension("alliance")["surround"][preset]]
        tone=raw[:,:,:3].astype(float)@[.299,.587,.114]
        repeats[name]=dict(period=raw.shape[1],different_from_64_shift_fraction=float((np.abs(tone-np.roll(tone,64,axis=1))>.5).mean()),endpoint_rgba_error=float(np.abs(raw[:,0].astype(float)-raw[:,-1]).mean()))
        if preset=="uhd" and name=="surround_edge_top":
            profile=tone.mean(0);smooth=sum(np.roll(profile,-n) for n in range(32))/32
            checks.add("uhd-R347-top-32px-period-amplitude",np.ptp(smooth)<=8,
                       dict(minimum=float(smooth.min()),maximum=float(smooth.max()),half_range=float(np.ptp(smooth)/2)),"512-period circular 32px column means within ±4")
    checks.add(preset+"-R347-512-period",all(r["period"]==512 and r["different_from_64_shift_fraction"]>.1 and r["endpoint_rgba_error"]==0 for r in repeats.values()),repeats,"512 native texels, exact endpoints, 64px shift differs on over 10 percent")
    rgb=np.asarray(sample);y=g["ribbon"][1]-top;end=g["surface_bounds"]["split"]-top
    fill=np.asarray(Image.open(root/"band_fill.tga").convert("RGBA"));cap=g["part_sizes"]["cap"];cap_proof={}
    for side in ("left","right"):
        pixels=np.asarray(Image.open(root/("band_cap_"+side+".tga")).convert("RGBA"))[y:end,:cap,:3]
        world=np.arange(cap)+(0 if side=="left" else g["screen"][0]-cap)
        cap_proof[side]=int(np.any(pixels!=fill[y:end,(world-cap)%256,:3],axis=2).sum())
    checks.add(preset+"-R344-cap-fill-donor-phase",not any(cap_proof.values()),cap_proof,"unchanged native cap/fill donor phase")
    joins={}
    for side,x in (("left",outer[0]),("right",outer[2])):
        means=[float((rgb[y:end,a:b]@[.299,.587,.114]).mean()) for a,b in ((x-10,x),(x,x+10))]
        joins[side]=dict(window=[x-10,y+top,x+10,end+top],means=means,difference=abs(means[0]-means[1]))
    checks.add(preset+"-R347-shoulder-joins",all(r["difference"]<=6 for r in joins.values()),joins,"unchanged actual adjacent 10px shoulder windows within 6")
    if preset=="uhd":
        raw=np.asarray(Image.open(root/"surround_corner_tl.tga").convert("RGBA"))
        _,gold=head_reference("Parts",preset,"surround_corner_tl")
        selected=~gold[:12,22]&(raw[:12,22,3]>0)
        delta=np.abs(raw[:12,22,:3].astype(int)-raw[:12,23,:3].astype(int))[selected]
        checks.add("uhd-R347-TL-one-pixel-line",bool(delta.size) and delta.max()==0,
                   dict(removed_column=22,rows=[0,12],same_original_neighbour_column=23,max_channel_delta=int(delta.max())),"bright one-pixel metal stroke removed with adjacent canonical rim texels; gold and alpha unchanged")


def verify_alliance(checks,geometry,fingerprints):
    folder=native.artifact_folder("alliance")
    entries=json.loads((native.HERE/"ornaments.json").read_bytes())["themes"]["alliance"]
    proof=json.loads((folder/"round2-sources.json").read_bytes())
    prompts=json.loads((native.HERE/"artwork/faction-redraw/alliance/prompt-set.json").read_bytes())["R329"]
    with Image.open(SOURCE) as src:
        original=src.convert("RGBA")
    source_digest=native.digest(original.tobytes())
    reference=prompts["original_rgba_sha256"]
    measured={key:hashlib.sha256(original.convert("RGB").crop(rect).tobytes()).hexdigest() for key,rect in SWATCHES.items()}
    checks.add("R329-original-and-four-swatches",original.size==(2172,724) and source_digest==reference
               and measured==prompts["swatch_rgb_sha256"],dict(original_rgba_sha256=source_digest,swatches=measured),
               "decoded original and all registered external material crops are pixel-identical")
    fingerprints[SOURCE.relative_to(native.ROOT).as_posix()]=native.digest(SOURCE.read_bytes())
    for rel in ("References/codex-appearance/22/racial-masters/alliance-whole.png",
                "References/codex-appearance/29-theme-decoration/faction-redraw/alliance/records/r347/measurements.json"):
        fingerprints[rel]=native.digest((native.ROOT/rel).read_bytes())
    findings={}
    cfg=extension("alliance")
    extension_path=folder/"theme-extensions.json"
    fingerprints[extension_path.relative_to(native.ROOT).as_posix()]=native.digest(extension_path.read_bytes())
    navy=np.asarray(original.convert("RGB").crop(NAVY_CROP))
    span=np.r_[np.arange(128),np.arange(127,-1,-1)]
    reference_tile=navy[span[:,None],span[None,:]]
    for preset,g in geometry.items():
        prefix=preset+"-"
        top=g["surface_bounds"]["top"]
        root=native.APPEARANCE/f"Themes/alliance/Parts/{preset}"
        placements,surround,plan=native_layout("alliance",preset)
        outer=[int(surround["groups"][0]["outer"][k]) for k in ("x1","y1","x2","y2")]
        thickness=cfg["surround"][preset]
        cfg_g=dict(g,desired_surround_outer=outer)
        audit(checks,"alliance",preset,cfg_g,native.APPEARANCE,folder,entries[preset])
        sample,base,ring,lower,upper,_=scene("alliance",preset)
        verify_pewter(checks,preset,g,root,original,sample,outer,top)
        saved_path=folder/f"{preset}-gameplay-sample.png"
        with Image.open(saved_path) as saved:
            same=np.array_equal(np.asarray(saved.convert("RGB")),np.asarray(sample))
        checks.add(prefix+"saved-runtime-sample",same,native.digest(sample.tobytes()),
                   "every displayed RGB pixel matches recomposition from registered shipped TGA files")
        tiles={}
        for name in cfg["parts"]:
            with Image.open(root/(name+".tga")) as im:
                pix=np.asarray(im.convert("RGBA"))
            difference=int(np.any(pix[:,:,:3]!=reference_tile,axis=2).sum())
            continuous=np.array_equal(pix[:,0],pix[:,-1]) and np.array_equal(pix[0],pix[-1])
            tiles[name]=dict(rgb_different=difference,alpha_min=int(pix[:,:,3].min()),
                             alpha_max=int(pix[:,:,3].max()),continuous_xy=continuous)
            checks.add(prefix+"original-rgb-"+name,difference==0 and continuous and
                       np.all(pix[:,:,3]==GLASS_ALPHA),tiles[name],
                       "every RGB triple is an unchanged native source pixel; both tile edges meet")
        backings=[p for p in placements if p["part"] in cfg["parts"]]
        checks.add(prefix+"backing-placement",all(p["layer"]=="BACKGROUND" and p["sublevel"]==0
                   and p["frame"]=="DevilForever_CompositionFrame" for p in backings)
                   and set(p["part"] for p in backings)==set(cfg["parts"])
                   and not any(p["part"] in RETIRED_PARTS for p in placements) and "backingInset" not in cfg,
                   dict(total_tiles=len(backings),clipped_tiles=sum(p["width"]<256 or p["height"]<256 for p in backings),
                        text_inset_px=plan["textInset"],declared_parts=cfg["parts"],
                        retired_part_tiles=sum(p["part"] in RETIRED_PARTS for p in placements)),
                   "composition-frame BACKGROUND 0 chat backing only; no aux backing tile and no backingInset (R350)")
        alpha=np.asarray(ring)[:,:,3]
        full={}
        for bar in g["bars"]:
            for n,cell in enumerate(bar["buttons"],1):
                x,y=np.floor(cell["full_button"][:2]).astype(int)
                r,b=np.ceil(cell["full_button"][2:]).astype(int)
                full[f"{bar['id']}/{n}"]=int(np.count_nonzero(alpha[y-top:b-top,x:r]))
        turns={}
        for tag in ("tl","tr","bl","br"):
            with Image.open(root/f"surround_corner_{tag}.tga") as piece:
                rgba=np.asarray(piece.convert("RGBA"))[:thickness,:thickness]
            x=0 if tag[1]=="l" else thickness-1
            y=0 if tag[0]=="t" else thickness-1
            turns[tag]=[int(rgba[y,x,3]),int(np.count_nonzero(rgba[:,:,3]==255))]
        checks.add(prefix+"native-rounded-surround",not any(full.values()) and all(a==0 and n>0 for a,n in turns.values()),
                   dict(full_button_overlap=full,corner_tip_alpha_and_opaque_count=turns,outer=outer,thickness=thickness),
                   "all four corners turn in their native canvases; no rim pixel in the 36 full widget rectangles")
        metrics={}
        for name in CHAT_PANES:
            x,y,r,b=g["panels"][name]["inner"];cx=(x+r)//2;cy=(y+b)//2-top
            region=np.asarray(sample)[cy-24:cy+24,cx-24:cx+24]
            avg=region.mean(axis=(0,1)); dev=float((region@[.2126,.7152,.0722]).std())
            lum=region/255; lin=np.where(lum<=.04045,lum/12.92,((lum+.055)/1.055)**2.4)
            contrast=1.05/(.05+np.percentile(lin@[.2126,.7152,.0722],95))
            metrics[name]=dict(centre_mean_rgb=avg.tolist(),target_channel_error=np.abs(avg-[11,20,33]).tolist(),
                               luminance_std=dev,white_contrast=float(contrast),screen_box=[cx-24,cy+top-24,cx+24,cy+top+24])
            checks.add(prefix+"navy-"+name,np.abs(avg-[11,20,33]).max()<=8 and dev>=2 and contrast>=4.5,
                       metrics[name],"48px centre window: each RGB mean within 8 of (11,20,33), luma SD >=2 and white contrast >=4.5")
        row=next(r for r in proof if r["preset"]==preset)
        from split_weapon_redraw import BLADE_START,KEPT_SCALE_PRESETS,PRE_R356
        # Rebuild each side from its own registered cut-out file: the upper cut (mirrored) on the
        # left and the lower cut (flipped top-bottom) on the right, at the recorded scale.
        weapon=row["weapon"]
        scale=weapon["common_scale"]
        registered=json.loads((native.HERE/"Codex/weapons/registration.json").read_bytes())["weapons"]["shalamayne"]["r301"]["cutouts"]
        halves={}
        for side,key,flip in (("left","upper",Image.Transpose.FLIP_LEFT_RIGHT),("right","lower",Image.Transpose.FLIP_TOP_BOTTOM)):
            path=native.HERE/"Codex/weapons"/registered[key]["file"]
            with Image.open(path) as raw:
                half=raw.convert("RGBA")
            oriented=half if key=="upper" else half.transpose(flip)
            size=tuple(round(n*scale) for n in oriented.size)
            piece=oriented.transform(size,Image.Transform.AFFINE,(1/scale,0,0,0,1/scale,weapon["scale_sample_offset_y"]/scale),
                                     Image.Resampling.BICUBIC)
            halves[side]=dict(piece=piece.transpose(flip) if key=="upper" else piece,key=key,
                              file_ok=native.digest(path.read_bytes())==registered[key]["sha256"])
            fingerprints[path.relative_to(native.ROOT).as_posix()]=native.digest(path.read_bytes())
        pair=(halves["left"]["piece"],halves["right"]["piece"])
        rail,split=g["ribbon"][1],g["surface_bounds"]["split"]
        blade=round(BLADE_START*scale)
        kept=preset in KEPT_SCALE_PRESETS
        before=json.loads(native.old_bytes(folder/"round2-sources.json",PRE_R356))
        kept_scale=next(r["weapon"]["common_scale"] for r in before if r["preset"]==preset)
        rule_ok=(row["weapon"]["scale_rule"]==("kept_pre_r356" if kept else "blade_start_at_outer_edge")
                 and (scale==kept_scale if kept else True))
        composite=np.asarray(Image.alpha_composite(lower,upper))
        above_roof_inside=int(np.count_nonzero(composite[:outer[1]-top,outer[0]:outer[2],3]))
        checks.add(prefix+"sword-scale-rule",rule_ok and above_roof_inside==0,
                   dict(scale_rule=row["weapon"]["scale_rule"],scale=scale,pre_r356_scale=kept_scale,
                        shipped_texels_above_roof_between_outer_edges=above_roof_inside),
                   ("FHD keeps the scale recorded at "+PRE_R356 if kept else "blade-start rule")
                   +"; no ornament texel above the roof between the surround's outer edges")
        ends={}
        for side,wanted in zip(("left","right"),pair):
            mount=row["weapon"]["native_placements"][side]
            wx,wy=mount["world_xy"]; mx,my=mount["mount_xy"]
            with Image.open(folder/f"{preset}-round2-weapon-{side}.png") as ref:
                ref=ref.convert("RGBA")
            cut=Image.new("RGBA",ref.size)
            seated=rail-wanted.height
            cut.alpha_composite(wanted,(wx-mx,seated-my))
            # The hilt goes under the frame: nothing is drawn between the outer edges, at any height.
            hidden=np.array(cut)
            hidden[:,max(0,outer[0]-mx):max(0,outer[2]-mx)]=0
            drop=0
            if side=="left":
                hidden,drop=seat_on_rail(hidden,rail-my)
            placed=wy==seated+drop and mount.get("vertical_settle_px",0)==drop
            cut=Image.fromarray(hidden)
            expected=np.asarray(cut); mask=expected[:,:,3]==255
            area=np.asarray(Image.alpha_composite(lower,upper).crop((mx,my-top,mx+ref.width,my-top+ref.height)))
            actual_delta=int(np.any(area[mask]!=expected[mask],axis=1).sum())
            visible_tip=mx+(cut.getbbox()[0] if side=="left" else cut.getbbox()[2]-1)
            edge=0 if side=="left" else g["screen"][0]-1
            outside=max(0,-visible_tip if side=="left" else visible_tip-edge)
            blade_x=wx+(wanted.width-blade if side=="left" else blade)
            jamb=outer[0] if side=="left" else outer[2]
            half=halves[side]
            ends[side]=dict(registered_cut=registered[half["key"]]["file"],recorded_source_half=mount["source_half"],
                            captured_rgb_differences=actual_delta,source_cut_identical=ref.tobytes()==cut.tobytes(),
                            mounted_xy=[wx,wy],scale=scale,unclipped_tip=visible_tip,viewport_trim_px=outside,
                            blade_start_world_x=blade_x,surround_outer_x=jamb,vertical_settle_px=drop)
            under=(blade_x>=jamb if side=="left" else blade_x<=jamb)
            tip_ok=visible_tip>=0 and mount["tip_world_x"]==visible_tip if side=="left" else visible_tip==edge
            checks.add(prefix+"registered-sword-"+side,half["file_ok"] and mount["source_half"]==half["key"]
                       and mount["uniform_scale"]==scale and actual_delta==0 and ref.tobytes()==cut.tobytes()
                       and placed and tip_ok and (under if kept else blade_x==jamb),ends[side],
                       ("the "+half["key"]+" registered cut at the shared scale"
                        +("; body seated on the rail, rail rows and detached texels cleared, tip on screen" if side=="left"
                          else "; cut face on the rail, tip on the last screen column")+"; "
                        +("the blade start lies under the frame" if kept else "the blade starts on the widened jamb")))
            if side=="left":
                from scipy import ndimage
                shipped=composite[:rail-top,:outer[0],3]>0
                lab,count=ndimage.label(shipped,structure=np.ones((3,3),bool))
                sizes=np.bincount(lab.ravel())[1:]
                detached=int(sizes.sum()-sizes.max()) if count else 0
                # Source columns 376-534: the upper cut's bottom edge is flat there (342-375 taper into the hook).
                lo=max(0,blade_x-round((534-BLADE_START)*scale));hi=min(outer[0],blade_x-round((376-BLADE_START)*scale)+1)
                gaps={}
                for x in range(lo,hi):
                    rows=np.nonzero(shipped[:,x])[0]
                    gaps[x]=(rail-top-1-int(rows.max())) if rows.size else None
                hover=sum(v for v in gaps.values() if v)
                checks.add(prefix+"left-sword-seated-and-joined",count>0 and detached==0 and hi>lo
                           and all(v is not None for v in gaps.values()) and hover==0,
                           dict(alpha_components_outside_frame=int(count),detached_texels=detached,
                                measured_columns=[lo,hi],empty_rows_above_rail=hover,
                                empty_rows_by_column={str(k):v for k,v in gaps.items() if v}),
                           "shipped pages: one connected left half outside the frame, and its lowest row meets the rail top over source columns 376-534")
            span=outer[0] if side=="left" else g["screen"][0]-outer[2]
            casting=np.array(body_end(side,span,my,outer[1],rail,split))
            casting[:rail-my]=0
            body=Image.new("RGBA",ref.size)
            body.paste(Image.fromarray(casting),(0 if side=="left" else outer[2]-mx,0))
            shell=Image.alpha_composite(body,cut)
            delta=int(np.any(np.asarray(shell.convert("RGBa"))!=np.asarray(Image.fromarray(area).convert("RGBa")),axis=2).sum())
            above=int(np.count_nonzero((area[:rail-my,:,3]>0)&(expected[:rail-my,:,3]==0)))
            checks.add(prefix+"shoulder-slope-removed-"+side,delta==0 and above==0 and not np.asarray(body)[:rail-my,:,3].any(),
                       dict(different_native_pixels=delta,ink_above_rail_outside_sword=above,
                            rail_rows=[rail,split]),"R356: only the sword above the rail; below it the original casting's rail segment, continuous with the frame")
        step=[p for p in plan["ornaments"] if Path(p["file"]).stem in RETIRED_ORNAMENTS]
        shipped=sorted(p.relative_to(native.APPEARANCE).as_posix() for kind,names in (("Ornaments",RETIRED_ORNAMENTS),("Parts",RETIRED_PARTS))
                       for name in names for p in native.APPEARANCE.glob(f"Themes/alliance/{kind}/{preset}/{name}.tga"))
        listed=[e["file"] for e in entries[preset] if Path(e["file"]).stem in RETIRED_ORNAMENTS]
        checks.add(prefix+"raised-step-absent",not step and not shipped and not listed,
                   dict(drawn=step,shipped_files=shipped,manifest_entries=listed),
                   "R350: no raised box above Dominos is drawn, listed or shipped, and no aux backing file is shipped")
        profiles={}
        for c in g["joints"]:
            y=(g["surface_bounds"]["split"]+g["status"][1])//2-top
            b=g["border"]
            rgb=np.asarray(base)[y,c-b-1:c+b+1,:3].astype(int)
            cols=np.flatnonzero((rgb[:,0]-rgb[:,2]>25)&(rgb[:,0]>60))
            profiles[str(c)]=dict(gold_width=len(cols),centre_error=float(np.mean(cols)-(len(rgb)-1)/2) if len(cols) else None)
        checks.add(prefix+"single-gold-dividers",all(0<v["gold_width"]<=g["border"] and abs(v["centre_error"])<=1.5
                   for v in profiles.values()),profiles,"a single thin original gold web centred at each of the four panel boundaries")
        crops=json.loads((folder/"sample-sources.json").read_bytes())["presets"][preset]["crops"]
        for name,box in crops.items():
            with Image.open(folder/f"{preset}-{name}.png") as zoom:
                equal=zoom.size==sample.crop(box).size and zoom.convert("RGB").tobytes()==sample.crop(box).tobytes()
            checks.add(prefix+name,equal,dict(box=box),"unscaled crop of the visible Lua composition")
        with Image.open(folder/f"{preset}-chat-frame-corners-1x.png") as sheet:
            correct=sheet.tobytes()==alliance_corners(sample,cfg_g).tobytes()
        checks.add(prefix+"all-opening-corners",correct,dict(openings=6,corners=24),"all opening corner crops copied at native scale")
        findings[preset]=dict(centres=metrics,textInset=plan["textInset"],surround=thickness,outer=outer,
                              backings=tiles,weapons=ends,gold_dividers=profiles)
    return dict(handoff=cfg,casting=findings)


if __name__=="__main__":
    sys.exit(native.main("alliance",additional_checks=verify_alliance))
