"""Check the Alliance casting, its original material and every native or proposed ornament page."""
import hashlib
import json
import sys

import numpy as np
from PIL import Image, ImageOps

import native_redraw_verify as native
import native_redraw as art
from alliance_band import CHAT_PANES, GLASS_ALPHA, NAVY_CROP, SOURCE, SWATCHES, body_end
from shipped_ornament_samples import alliance_corners, captured_game, extension, native_layout, scene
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


def raised_geometry(preset,g,plan,gold):
    placed,_,_=native_layout("alliance",preset)
    tiles=[p for p in placed if p["part"]=="pane_backing_aux"]
    backing=[min(p["x"] for p in tiles),min(p["y"] for p in tiles),
             max(p["x"]+p["width"] for p in tiles),max(p["y"]+p["height"] for p in tiles)]
    step=next(p for p in plan["ornaments"] if p["file"].endswith("/raised_step.tga"))
    dw,dh=step["width"],step["height"]
    t=min(extension("alliance")["surround"][preset],g["aux"][1]-plan["bounds"]["top"]-2)+2
    yy,xx=np.indices(gold.shape);roof=np.full(dw,t)
    for x in range(dw):
        rows=np.flatnonzero(gold[:t,x])
        if len(rows):roof[x]=rows[-1]+1
    inside=np.zeros(gold.shape,bool)
    for y in range(dh):
        left=np.flatnonzero(gold[y,:min(t*3,dw//2)])
        offset=max(dw-t*3,dw//2);right=np.flatnonzero(gold[y,offset:dw])+offset
        if len(left) and len(right):inside[y,left[-1]+1:right[0]]=True
    inside[:,:dw]&=yy[:,:dw]>=roof[None,:]
    inside&=~gold
    l,y,r,b=np.array(g["aux"])-[step["x"],step["y"],step["x"],step["y"]]
    inside|=(xx>=l)&(xx<r)&(yy>=y)&(yy<y+2)&~gold
    l,y,r,b=np.array(backing)-[step["x"],step["y"],step["x"],step["y"]]
    aux=(xx>=l)&(xx<r)&(yy>=y)&(yy<b)
    return inside&(yy<dh)&(xx<dw),aux,backing,step


def verify_pewter(checks,preset,g,root,original,sample,outer,top):
    _,_,plan=native_layout("alliance",preset)
    proof_path=native.artifact_folder("alliance")/"records/r347/measurements.json"
    prior=json.loads(proof_path.read_bytes())
    master_path=native.ROOT/prior["master"]
    source=np.asarray(Image.open(master_path).convert("RGB"))
    source_valid=hashlib.sha256(master_path.read_bytes()).hexdigest()==prior["master_sha256"]
    pages={};alliance_root=root.parents[1]
    names=[("Parts","surround_"+s) for s in ("edge_top","edge_bottom","edge_left","edge_right","corner_tl","corner_tr","corner_bl","corner_br")]+[("Ornaments","raised_step")]
    for kind,name in names:
        before,gold=head_reference(kind,preset,name)
        pixels=np.asarray(Image.open(alliance_root/kind/preset/(name+".tga")).convert("RGBA"))
        metal=(before[:,:,3]>0)&~gold
        expected_alpha=before[:,:,3].copy()
        if name=="raised_step":
            inside,aux,backing,step=raised_geometry(preset,g,plan,gold)
            opening=inside&(before[:,:,3]==0)
            fringe=inside&(before[:,:,3]>0)&~aux
            expected_alpha[fringe]=255;metal&=~fringe
            donor=source[40:62,450:780].astype(float)
            ref=donor[donor[:,:,0]-donor[:,:,2]<35].mean(0)
            yy,xx=np.indices(gold.shape)
            navy=source[75+(yy%20),450+(xx%330)]
            clear_exact=bool(opening.any() and np.array_equal(pixels[opening],before[opening]))
            fringe_exact=bool(np.array_equal(pixels[fringe,:3],navy[fringe]) and np.all(pixels[fringe,3]==255))
            aux_exact=np.array_equal(pixels[aux],before[aux])
            checks.add(preset+"-R347-raised-navy-ring",clear_exact and fringe_exact and aux_exact and backing==g["aux"],
                       dict(opening_pixels=int(opening.sum()),opening_rgba_HEAD_exact=clear_exact,
                            retained_nonzero_fringe_pixels=int(fringe.sum()),fringe_canonical_rgb_alpha_exact=fringe_exact,
                            actual_backing=backing,geometry_aux=g["aux"],aux_rgba_exact=aux_exact),
                       "nonempty original opening and all aux texels equal HEAD transparent RGBA; only the existing HEAD-nonzero, nongold, outside-aux canonical navy fringe retains alpha 255; no protected-box exceptions")
        else:
            ref=np.array(prior["presets"][preset]["pages"][name]["matched_master_metal_mean_rgb"])
        body=pixels[metal,:3].astype(float);mean=body.mean(0)
        size=plan["part_sizes"].get(name)
        drawn=(size["width"],size["height"]) if size else (step["width"],step["height"])
        w,h=drawn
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
                         reference="canonical (450,40)-(780,62) non-gold metal" if name=="raised_step" else "locked R347 canonical source-coordinate footprint")
    checks.add(preset+"-R347-master-metal",source_valid and all(max(p["mean_channel_error"])<=8 for p in pages.values())
               and abs(pages["raised_step"]["mean_luma"]-110.1)<=8,pages,
               "canonical same-footprint RGB means within 8; raised-step canonical small-panel mean and 110.1 within 8; prior footprint evidence bound to unchanged canonical SHA256")
    checks.add(preset+"-R347-HEAD-gold",all(p["gold_rgba"] and p["extra_gold_core"]==0 for p in pages.values()),pages,
               "all HEAD gold/antialias RGBA exact; no new gold core outside immutable support")
    checks.add(preset+"-R347-alpha-padding",all(p["alpha"] and p["padding_rgba"] for p in pages.values()),pages,
               "HEAD alpha and zero-alpha RGBA exact; only the checked existing nonzero outside-aux fringe keeps alpha 255")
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
        aux_tiles=[p for p in backings if p["part"]=="pane_backing_aux"]
        l,y,r,b=g["aux"]
        expected_aux=[(x0,y0,min(256,r-x0),min(256,b-y0)) for y0 in range(y,b,256) for x0 in range(l,r,256)]
        actual_aux=[tuple(p[k] for k in ("x","y","width","height")) for p in aux_tiles]
        yy,xx=np.indices((b-y,r-l))
        expected_interior=np.dstack((reference_tile[yy%256,xx%256],np.full(xx.shape,GLASS_ALPHA,np.uint8)))
        actual_interior=np.asarray(base)[y-top:b-top,l:r]
        interior_differences=int(np.any(actual_interior!=expected_interior,axis=2).sum())
        checks.add(prefix+"backing-placement",all(p["layer"]=="BACKGROUND" and p["sublevel"]==0
                   and p["frame"]=="DevilForever_CompositionFrame" for p in backings)
                   and set(p["part"] for p in backings)==set(cfg["parts"])
                   and cfg.get("backingInset")=={"aux":0} and sorted(actual_aux)==sorted(expected_aux) and interior_differences==0,
                   dict(total_tiles=len(backings),clipped_tiles=sum(p["width"]<256 or p["height"]<256 for p in backings),
                        text_inset_px=plan["textInset"],aux_box=g["aux"],aux_tiles=actual_aux,
                        expected_aux_tiles=expected_aux,aux_interior_rgba_differences=interior_differences),
                   "composition-frame BACKGROUND 0; aux inset 0 covers exactly the entire original aux rectangle once with the native tile; every interior RGBA texel matches")
        head,gold=head_reference("Ornaments",preset,"raised_step")
        inside,_,_,step=raised_geometry(preset,g,plan,gold)
        opening=inside&(head[:,:,3]==0)
        product=base.copy()
        foreground=lower.copy()
        for layer in (lower,ring,upper):product.alpha_composite(layer)
        for layer in (ring,upper):foreground.alpha_composite(layer)
        box=(step["x"],step["y"]-top,step["x"]+head.shape[1],step["y"]-top+head.shape[0])
        opening_alpha=np.asarray(product.crop(box))[:,:,3][opening]
        backdrop=ImageOps.fit(captured_game().crop(art.gameplay.WALL),base.size,Image.Resampling.LANCZOS).convert("RGB")
        raw_background=int(np.all(np.asarray(sample.crop(box))==np.asarray(backdrop.crop(box)),axis=2)[opening].sum())
        inside_image=Image.new("L",base.size)
        inside_image.paste(Image.fromarray(inside.astype(np.uint8)*255),(step["x"],step["y"]-top))
        outside=~(np.asarray(inside_image)[y-top:b-top,l:r]>0)
        above=np.asarray(foreground)[y-top:b-top,l:r,3]
        exposed=outside&(above<255)
        uncovered=outside&(above==0)
        focus=max(y,step["y"]+step["height"])
        def extent(mask):
            rows,cols=np.nonzero(mask)
            return [int(cols.min()+l),int(rows.min()+y),int(cols.max()+l+1),int(rows.max()+y+1)] if len(rows) else None
        leakage=dict(outside_opening_partial_backing_pixels=int(exposed.sum()),outside_opening_uncovered_backing_pixels=int(uncovered.sum()),
                     partial_bbox=extent(exposed),uncovered_bbox=extent(uncovered),
                     row_counts=[dict(y=int(row+y),partial=int(exposed[row].sum()),uncovered=int(uncovered[row].sum())) for row in range(b-y) if exposed[row].any()],
                     focus_box=[l,focus,r,b],focus_partial_pixels=int(exposed[focus-y:].sum()),focus_uncovered_pixels=int(uncovered[focus-y:].sum()),
                     definition="aux backing outside the fixed gold-derived step interior where foreground alpha is below 255 (partial) or zero (uncovered); diagnostic, not a zero-leak acceptance rule")
        checks.add(prefix+"raised-opening-backed",bool(opening.any()) and not np.count_nonzero(opening_alpha==0) and raw_background==0,
                   dict(opening_pixels=int(opening.sum()),composite_alpha_min=int(opening_alpha.min()),composite_alpha_max=int(opening_alpha.max()),
                        transparent_holes=int(np.count_nonzero(opening_alpha==0)),translucent_pixels=int(np.count_nonzero(opening_alpha<255)),
                        backing_tile_alpha=GLASS_ALPHA,unchanged_game_background_pixels=raw_background,leakage=leakage),
                   "every original transparent gold-interior texel has the below-bar backing, zero transparent holes and zero unchanged gameplay-background pixels; outside-gold exposure is measured separately")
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
        from split_weapon_redraw import load_weapon,fit_sword_pair
        whole,_=load_weapon("alliance")
        pair,scale,_=fit_sword_pair(whole,preset)
        ends={}
        for side,wanted in zip(("left","right"),pair):
            mount=row["weapon"]["native_placements"][side]
            wx,wy=mount["world_xy"]; mx,my=mount["mount_xy"]
            with Image.open(folder/f"{preset}-round2-weapon-{side}.png") as ref:
                ref=ref.convert("RGBA")
            cut=Image.new("RGBA",ref.size)
            cut.alpha_composite(wanted,(wx-mx,wy-my))
            expected=np.asarray(cut); mask=expected[:,:,3]==255
            area=np.asarray(Image.alpha_composite(lower,upper).crop((mx,my-top,mx+ref.width,my-top+ref.height)))
            actual_delta=int(np.any(area[mask]!=expected[mask],axis=1).sum())
            visible_tip=wx+(wanted.getbbox()[0] if side=="left" else wanted.getbbox()[2]-1)
            edge=0 if side=="left" else g["screen"][0]-1
            outside=max(0,-visible_tip if side=="left" else visible_tip-edge)
            ends[side]=dict(captured_rgb_differences=actual_delta,source_cut_identical=ref.tobytes()==cut.tobytes(),
                            mounted_xy=[wx,wy],scale=scale,unclipped_tip=visible_tip,viewport_trim_px=outside)
            checks.add(prefix+"registered-sword-"+side,actual_delta==0 and ref.tobytes()==cut.tobytes()
                       and wy+wanted.height==g["ribbon"][1] and (preset!="uhd" or visible_tip==edge),ends[side],
                       "the levelled lower capture half at the widened jamb, same scale on both sides; the entire UHD blade reaches the last display pixel")
            body=body_end(side,ref.width,my,outer[1],g["ribbon"][1],g["surface_bounds"]["split"])
            slope=np.asarray(body.getchannel("A"))>=120
            shell=Image.alpha_composite(body,cut)
            exposed=(np.asarray(body)[:,:,3]>128)&(expected[:,:,3]<100)
            delta=int(np.any(np.asarray(shell.convert("RGBa"))!=np.asarray(Image.fromarray(area).convert("RGBa")),axis=2).sum())
            tops=np.argmax(slope,axis=0)[slope.any(axis=0)]
            checks.add(prefix+"original-body-end-"+side,delta==0 and exposed.sum()>thickness and np.ptp(tops)>=thickness,
                       dict(different_native_pixels=delta,exposed_body_pixels=int(exposed.sum()),
                            silhouette_rise=int(np.ptp(tops))),"actual end and join form the continuous curved original casting under the sword")
        step=[p for p in plan["ornaments"] if p["file"].endswith("/raised_step.tga")]
        checks.add(prefix+"raised-step",len(step)==1 and step[0]["above"] and
                   step[0]["y"]+step[0]["height"]==outer[1],step,
                   "an actual registered upper ornament meets the main frame at its outside top edge")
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
