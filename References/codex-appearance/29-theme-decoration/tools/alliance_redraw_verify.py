"""Check the Alliance casting, its original material and every native or proposed ornament page."""
import hashlib
import json
import sys

import numpy as np
from PIL import Image

import native_redraw_verify as native
from alliance_band import CHAT_PANES, GLASS_ALPHA, NAVY_CROP, SOURCE, SWATCHES, body_end
from shipped_ornament_samples import alliance_corners, extension, native_layout, scene
from ornament_page_checks import audit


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
    findings={}
    cfg=extension("alliance")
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
        checks.add(prefix+"backing-placement",all(p["layer"]=="BACKGROUND" and p["sublevel"]==0 for p in backings)
                   and set(p["part"] for p in backings)==set(cfg["parts"]),
                   dict(total_tiles=len(backings),clipped_tiles=sum(p["width"]<256 or p["height"]<256 for p in backings),
                        text_inset_px=plan["textInset"]), "native backing tiles below deck fill and caps")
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
