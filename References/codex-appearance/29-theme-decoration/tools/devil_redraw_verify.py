"""Measure new Devil parts, alpha contracts, source identity and actual Lua composites."""
import argparse
import json
from pathlib import Path

import numpy as np
from PIL import Image

import devil_redraw as draw


def difference(a,b):
    return float(np.abs(np.asarray(a,dtype=float)-np.asarray(b,dtype=float)).mean())


def chat_background_matches(image, status_y=None):
    pixels=np.asarray(image)
    if status_y is not None:
        pixels=pixels[:status_y]
    mask=pixels[:,:,3]==92
    return bool(mask.any() and np.all(pixels[mask,:3]==draw.CHAT_BACKGROUND))


def gold_connected(mask, first, second):
    seen=np.zeros_like(mask,dtype=bool)
    pending=[tuple(p) for p in np.argwhere(mask & first)]
    while pending:
        y,x=pending.pop()
        if seen[y,x]:
            continue
        seen[y,x]=True
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                yy,xx=y+dy,x+dx
                if 0<=yy<mask.shape[0] and 0<=xx<mask.shape[1] and mask[yy,xx] and not seen[yy,xx]:
                    pending.append((yy,xx))
    return bool(np.any(seen & second))


def alliance_chat_frame(layer, preset, appearance):
    pixels=np.asarray(layer)
    v=draw.GEOMETRY[preset]
    b,cap=v["border"],v["part_sizes"]["cap"]
    split,top=v["surface_bounds"]["split"],v["surface_bounds"]["top"]
    height=v["status"][1]-split
    width=v["screen"][0]
    errors,fill=draw.runtime.hud_parts.read_tga(appearance/f"Themes/alliance/Parts/{preset}/deck_fill.tga")
    assert not errors
    fill=np.asarray(fill)[:v["part_sizes"]["deck"],:256,:3].astype(float)
    weights=np.array([.299,.587,.114])
    output=[]
    for side in ("left","right"):
        x0=0 if side=="left" else width-cap
        cap_pixels=pixels[split-top:split-top+height,x0:x0+cap]
        straight=np.arange(2*b,cap) if side=="left" else np.arange(cap-2*b)
        phases=(x0+straight-cap)%256
        peak_rows=[]
        for label,y in (("top",0),("bottom",height-b)):
            actual=cap_pixels[y:y+b,straight,:3].astype(float)
            expected=fill[y:y+b,phases]
            actual_peak=(actual@weights).argmax(axis=0)
            expected_peak=(expected@weights).argmax(axis=0)
            actual_gold_peak=(actual[:,:,0]-actual[:,:,2]).argmax(axis=0)
            expected_gold_peak=(expected[:,:,0]-expected[:,:,2]).argmax(axis=0)
            peak_rows.append(dict(edge=label,columns=len(straight),different_gold_peak_columns=int(np.count_nonzero(actual_gold_peak!=expected_gold_peak)),different_peak_columns=int(np.count_nonzero(actual_peak!=expected_peak)),
                                  maximum_peak_offset=int(np.abs(actual_peak-expected_peak).max()),
                                  actual_peak_rows=actual_peak.tolist(),expected_peak_rows=expected_peak.tolist()))
        outer=cap_pixels[:,:b] if side=="left" else cap_pixels[:,-b:]
        gold=(outer[:,:,0].astype(int)-outer[:,:,2]>30)&(outer[:,:,0]>60)&(outer[:,:,3]==255)
        visible=gold[2*b:height-2*b].any(axis=1)
        turns=[]
        for bottom in (False,True):
            y0=height-2*b if bottom else 0
            xx=0 if side=="left" else cap-2*b
            corner=cap_pixels[y0:y0+2*b,xx:xx+2*b]
            mask=(corner[:,:,0].astype(int)-corner[:,:,2]>30)&(corner[:,:,0]>60)&(corner[:,:,3]==255)
            allowed=np.zeros_like(mask)
            if bottom:
                allowed[-b:]=True
            else:
                allowed[:b]=True
            if side=="left":
                allowed[:,:b]=True
            else:
                allowed[:,-b:]=True
            mask &= allowed
            horizontal=np.zeros_like(mask);vertical=np.zeros_like(mask)
            horizontal[:,0 if side=="right" else 2*b-1]=True
            vertical[0 if bottom else 2*b-1]=True
            turns.append(dict(corner=("b" if bottom else "t")+("l" if side=="left" else "r"),
                              connected=gold_connected(mask,horizontal,vertical),gold_pixels=int(mask.sum())))
        cut_width=cap+12
        path_x=0 if side=="left" else width-cut_width
        path=pixels[split-top:split-top+height,path_x:path_x+cut_width]
        mask=(path[:,:,0].astype(int)-path[:,:,2]>30)&(path[:,:,0]>60)&(path[:,:,3]==255)
        allowed=np.zeros_like(mask)
        allowed[:b]=True;allowed[-b:]=True
        if side=="left":
            allowed[:,:b]=True
        else:
            allowed[:,-b:]=True
        mask &= allowed
        first=np.zeros_like(mask);second=np.zeros_like(mask)
        column=cut_width-3 if side=="left" else 2
        first[:b,column]=True;second[-b:,column]=True
        output.append(dict(side=side,peaks=peak_rows,outer_vertical_rows=len(visible),outer_vertical_visible_rows=int(visible.sum()),turns=turns,
                           full_gold_path=gold_connected(mask,first,second),gold_path_width=cut_width,gold_path_seed_column=column))
    return output


def verify(output,appearance):
    failures=[];rows=[]
    def gate(name,condition,**values):
        row=dict(check=name,passed=bool(condition),**values);rows.append(row)
        if not condition:failures.append(row)
    files,problems=draw.runtime.hud_parts.check(str(appearance),draw.PARTS,appearance==draw.APPEARANCE)
    gate("part-format-catalogue",files==(660 if appearance==draw.APPEARANCE else 48 if draw.THEME=="devil" else 51) and not problems,files=files,problems=problems)
    records=json.loads((output/"sources.json").read_text(encoding="utf8"))
    catalogue=json.loads((output/"generated-tga-sha256.json").read_text(encoding="utf8"))
    mismatch=[p for p,h in catalogue.items() if draw.digest((appearance/p).read_bytes())!=h]
    gate("actual-TGA-equals-generated",len(catalogue)==(54 if draw.THEME=="devil" else 57) and not mismatch,files=len(catalogue),mismatches=mismatch)
    manifest=json.loads((output/"ornaments.json").read_text(encoding="utf8"))
    declared={e["file"] for entries in manifest["themes"][draw.THEME].values() for e in entries}
    disk={p.relative_to(appearance).as_posix() for p in (appearance/f"Themes/{draw.THEME}/Ornaments").rglob("*.tga")}
    gate("manifest-disk-exact",declared==disk and len(declared)==6,declared=sorted(declared),disk=sorted(disk))
    gate("independent-paintings",len({r["source_sha256"] for r in records})==3)
    for record in records:
        preset=record["preset"];v=draw.GEOMETRY[preset];sizes=v["part_sizes"];b=sizes["border"]
        top=v["surface_bounds"]["top"];split=v["surface_bounds"]["split"];W=v["screen"][0]
        status_y=v["status"][1]-split;body_end=sizes["band"]-b-4
        gate(preset+"-source-hash",draw.digest((draw.ROOT/record["source"]).read_bytes())==record["source_sha256"])
        if draw.THEME == "alliance":
            import alliance_native_pack
            proof = alliance_native_pack.verify_record(record, draw)
            gate(preset+"-native-materials-one-to-one",proof["passed"],**{k:v for k,v in proof.items() if k!="passed"})
        else:
            fits = record["materials"]["fits"]
            gate(preset+"-material-uniform-scales",bool(fits) and all(max(abs(e) for e in f["rounding_error"])<=.500001 for f in fits),fits=fits)
        for name in draw.PARTS["required"]:
            errors,art=draw.runtime.hud_parts.read_tga(appearance/f"Themes/{draw.THEME}/Parts/{preset}/{name}.tga")
            assert not errors
            expected=np.array(draw.frozen_alpha(preset,name));actual=np.array(art.getchannel("A"))
            if draw.THEME == "alliance":
                size=draw.SIZES[preset][name]
                if name == "rivet":
                    expected[:] = 0
                elif name in ("deck_fill","deck_cap_left","deck_cap_right"):
                    expected[status_y:size["height"]-1,:size["width"]]=255
                    expected[size["height"]-1,:size["width"]]=255
                elif name == "deck_joint":
                    expected[status_y:size["height"],:size["width"]]=0
                    gate(preset+"-status-joint-rgba-empty",not np.asarray(art)[status_y:size["height"],:size["width"]].any())
            if draw.THEME=="devil" and name in ("deck_fill","deck_cap_left","deck_cap_right"):
                size=draw.SIZES[preset][name]
                expected[status_y:size["height"],:size["width"]]=255
            if name.startswith("band_cap"):region=(slice(sizes["band"]-b,sizes["band"]),slice(0,sizes["cap"]))
            elif name=="band_fill":region=(slice(body_end,sizes["band"]),slice(0,256))
            else:region=(slice(None),slice(None))
            count=int(np.count_nonzero(actual[region]!=expected[region]));gate(preset+"-alpha-"+name,count==0,different_pixels=count)
            if name=="band_fill":gate(preset+"-body-empty",np.count_nonzero(actual[:body_end])==0)
            if name in ("deck_fill","deck_cap_left","deck_cap_right"):
                gate(preset+"-chat-background-"+name,chat_background_matches(art,status_y if draw.THEME=="alliance" else None),expected_rgba=list(draw.CHAT_BACKGROUND)+[92])
                s=draw.SIZES[preset][name];pixels=np.array(art)[:s["height"],:s["width"],:3]
                status_alpha=actual[status_y:s["height"],:s["width"]]
                if draw.THEME in ("devil","alliance"):
                    gate(preset+"-status-opaque-"+name,np.all(status_alpha==255),nonopaque_pixels=int(np.count_nonzero(status_alpha!=255)))
                else:
                    gate(preset+"-status-fixed-"+name,np.array_equal(status_alpha,expected[status_y:s["height"],:s["width"]]),alpha_values=list(map(int,np.unique(status_alpha))))
                luma=pixels[status_y:-1]@np.array([.299,.587,.114]);span=float(luma.max()-luma.min())
                gate(preset+"-status-contrast-"+name,span<=40,luminance_range=span)
            if name=="rivet":
                a=actual[:sizes["rivet"],:sizes["rivet"]]
                if draw.THEME == "alliance":
                    gate(preset+"-rivet-empty-rgba",not np.asarray(art).any())
                else:
                    gate(preset+"-round-rivet",np.array_equal(a,a.T) and np.array_equal(a,a[::-1]) and np.array_equal(a,a[:,::-1]))
        layer,placed,surround,plan=draw.actual_layer(preset,appearance)
        if draw.THEME == "alliance":
            rivets = [p for p in placed if p["part"] == "rivet"]
            without_rivets = Image.new("RGBA",layer.size)
            ordered = sorted(placed,key=lambda p:(p["frame"]=="DevilForever_CompositionSurround",{"BACKGROUND":0,"BORDER":1,"ARTWORK":2}[p["layer"]],p["sublevel"]))
            for placement in ordered:
                if placement["part"] == "rivet":
                    continue
                errors,part = draw.runtime.hud_parts.read_tga(appearance/f"Themes/alliance/Parts/{preset}/{placement['part']}.tga")
                assert not errors
                cut = part.crop((0,0,int(placement["width"]),int(placement["height"])))
                without_rivets.alpha_composite(cut,(int(placement["x"]),int(placement["y"])-top))
            count = int(np.count_nonzero(np.any(np.asarray(layer)!=np.asarray(without_rivets),axis=2)))
            gate(preset+"-actual-rivets-absent",len(rivets)==8 and count==0,placements=len(rivets),different_pixels=count)
        sx1,sy1,sx2,sy2=v["status"]
        status_alpha=np.asarray(layer)[sy1-top:sy2-top,sx1:sx2,3]
        if draw.THEME in ("devil","alliance"):
            gate(preset+"-actual-status-opaque",np.all(status_alpha==255),box=v["status"],nonopaque_pixels=int(np.count_nonzero(status_alpha!=255)))
        else:
            gate(preset+"-actual-status-filled",np.all(status_alpha>=162) and np.all(status_alpha[-1]==255),box=v["status"],alpha_values=list(map(int,np.unique(status_alpha))))
        if draw.THEME=="alliance":
            errors,fill=draw.runtime.hud_parts.read_tga(appearance/f"Themes/alliance/Parts/{preset}/deck_fill.tga")
            assert not errors
            source=np.asarray(fill)[status_y:sizes["deck"],:256]
            expected_strip=source[:,(np.arange(W)-sizes["cap"])%256]
            strip=np.asarray(layer)[sy1-top:sy2-top,sx1:sx2]
            grain=source[:-1,:,:3].astype(float)
            grain_rms=float(np.std(grain-grain.mean(axis=1,keepdims=True)))
            repeat64=float(np.abs(grain[:,:192]-grain[:,64:]).mean())
            differences=np.abs(np.diff(strip[:,:,:3].astype(float),axis=1)).mean(axis=(0,2))
            positions=[sizes["cap"]]+list(range(sizes["cap"]+256,W-sizes["cap"],256))+[W-sizes["cap"]]
            limit=float(np.median(differences)*2+8)
            seams=[dict(x=x,difference=float(differences[x-1])) for x in positions]
            text_mask=Image.new("L",(W,len(strip)))
            font=draw.ImageFont.truetype("C:/Windows/Fonts/malgun.ttf",max(10,round(len(strip)*.57)))
            draw.ImageDraw.Draw(text_mask).text((b*2,len(strip)//2),"가방     내구도     시계     지연",fill=255,font=font,anchor="lm")
            rgb=strip[:,:,:3].astype(float)/255
            linear=np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
            foreground=np.array([225,217,203])/255
            foreground=np.where(foreground<=.04045,foreground/12.92,((foreground+.055)/1.055)**2.4)
            weights=np.array([.2126,.7152,.0722])
            contrast=(float(foreground@weights)+.05)/(linear@weights+.05)
            contrast_values=np.quantile(contrast[np.asarray(text_mask)>=128],[0,.05,.5])
            gate(preset+"-actual-status-native-silver",np.array_equal(strip,expected_strip) and grain_rms>.5 and repeat64>.1 and all(r["difference"]<=limit for r in seams) and contrast_values[0]>=4.5,
                 period=256,global_phase_matches=bool(np.array_equal(strip,expected_strip)),grain_rms=grain_rms,shift64_difference=repeat64,seam_limit=limit,seams=seams,
                 sample_text_rgb=[225,217,203],sample_text_contrast_min_p05_median=contrast_values.tolist())
            frames=alliance_chat_frame(layer,preset,appearance)
            for frame in frames:
                gate(preset+"-chat-cap-straight-peaks-"+frame["side"],all(r["different_peak_columns"]==0 and r["different_gold_peak_columns"]==0 for r in frame["peaks"]),measurements=frame["peaks"])
                gate(preset+"-chat-outer-vertical-gold-"+frame["side"],frame["outer_vertical_visible_rows"]==frame["outer_vertical_rows"],visible_rows=frame["outer_vertical_visible_rows"],total_rows=frame["outer_vertical_rows"])
                gate(preset+"-chat-outer-corners-gold-"+frame["side"],all(r["connected"] for r in frame["turns"]),measurements=frame["turns"])
                gate(preset+"-chat-cap-full-gold-path-"+frame["side"],frame["full_gold_path"],window_width=frame["gold_path_width"],seed_column=frame["gold_path_seed_column"],connectivity=8,red_minus_blue_above=30,red_above=60,alpha=255)
        crests=[p for p in placed if p["part"]=="deck_crest"]
        crest_mask=np.zeros(layer.size[::-1],dtype=bool)
        if draw.THEME!="devil":
            path=appearance/f"Themes/{draw.THEME}/Parts/{preset}/deck_crest.tga"
            current=path.read_bytes()
            relative=f"Collection/AddOns/DevilForever_Appearance/Themes/{draw.THEME}/Parts/{preset}/deck_crest.tga"
            original=draw.subprocess.check_output(["git","-C",str(draw.ROOT),"show","9313a13a:"+relative])
            errors,crest=draw.runtime.hud_parts.read_tga(path);assert not errors
            gate(preset+"-crest-original-bytes",current==original,sha256=draw.digest(current))
            gate(preset+"-crest-one-Lua-placement",len(crests)==1)
            c=crests[0];alpha=np.asarray(crest.getchannel("A"))[:int(c["height"]),:int(c["width"])]
            cx,cy=int(c["x"]),int(c["y"])-top
            crest_mask[cy:cy+alpha.shape[0],cx:cx+alpha.shape[1]]=alpha>0
            proof=draw.runtime.verify_crest(draw.THEME,preset,c,b,draw.runtime.parts.GEOMETRY[preset]["items"]["chat3"])
            gate(preset+"-crest-source-70pct-and-alpha55",proof["source_pixels_match"] and max(crest.getchannel("A").getextrema())<=55,**proof)
        for key in ("chat1","chat2","chat3"):
            x1,y1,x2,y2=v["panels"][key]["inner"]
            pane=np.asarray(layer)[y1-top:y2-top,x1:x2]
            clear=~crest_mask[y1-top:y2-top,x1:x2]
            gate(preset+"-actual-chat-background-"+key,np.all(pane[clear]==list(draw.CHAT_BACKGROUND)+[92]),pixels=int(clear.sum()),expected_rgba=list(draw.CHAT_BACKGROUND)+[92],crest_pixels=int((~clear).sum()))
        outer=surround["groups"][0]["outer"];got=[int(outer[k]) for k in ("x1","y1","x2","y2")]
        gate(preset+"-Lua-outer",got==v["desired_surround_outer"],actual=got)
        gate(preset+"-Lua-frozen-bounds",plan["bounds"]["top"]==top and plan["bounds"]["split"]==split and plan["bounds"]["width"]==W)
        # The additional-art mask is independent of the underlying translucent panes.
        overlay=Image.new("RGBA",layer.size)
        manifest=json.loads((output/"ornaments.json").read_text(encoding="utf8"))
        for entry in manifest["themes"][draw.THEME][preset]:
            errors,art=draw.runtime.hud_parts.read_tga(appearance/entry["file"]);assert not errors
            x=entry["offset"][0]+(W if entry["anchor"].endswith("right") else 0);y=split+entry["offset"][1]
            cut=art.crop((0,0,entry["width"],entry["height"]));overlay.alpha_composite(cut,(x,y-top))
            a=np.array(art.getchannel("A"));h,w=entry["height"],entry["width"]
            gate(preset+"-ornament-canvas-"+entry["anchor"],list(art.size)==entry["canvas"]==[1<<(w-1).bit_length(),1<<(h-1).bit_length()])
            gate(preset+"-ornament-padding-"+entry["anchor"],not a[h:].any() and not a[:h,w:].any())
            allowed_x=(0,draw.LIMITS[preset]) if entry["anchor"].endswith("left") else (W-draw.LIMITS[preset],W)
            gate(preset+"-ornament-box-"+entry["anchor"],allowed_x[0]<=x and x+w<=allowed_x[1] and y>=top and y+h<=split+3*b,
                 actual=[x,y,x+w,y+h],allowed=[allowed_x[0],top,allowed_x[1],split+3*b])
        for entry in record["proposals"]:overlay.alpha_composite(Image.open(output/entry["file"]).convert("RGBA"),(entry["x"],entry["y"]-top))
        # Include the matching native-position cap artwork in protection and ownership checks.
        for side in ("left","right"):
            art=Image.open(output/f"{preset}-support-{side}.png").convert("RGBA");native=np.array(art)
            x0=0 if side=="left" else W-art.width;y0=split-art.height
            free=art.height-b-4;cx=0 if side=="left" else art.width-sizes["cap"]
            owned=Image.new("RGBA",art.size);owned.paste(art.crop((cx,0,cx+sizes["cap"],free)),(cx,0))
            capmask=np.array(owned.getchannel("A"))>0
            before=np.array(overlay.getchannel("A"))[y0-top:split-top,x0:x0+art.width]
            gate(preset+"-support-disjoint-"+side,not np.any((before>0)&capmask),duplicate_pixels=int(np.count_nonzero((before>0)&capmask)))
            overlay.alpha_composite(owned,(x0,y0-top))
            rebuilt=np.array(overlay)[y0-top:split-top,x0:x0+art.width]
            gate(preset+"-support-reconstructed-"+side,np.array_equal(rebuilt,native),rgba_different_pixels=int(np.count_nonzero(np.any(rebuilt!=native,axis=2))))
            face=native[:,-1 if side=="left" else 0,3]
            y_start=max(0,int(v["desired_surround_outer"][1])-y0);y_end=int(v["desired_surround_outer"][3])-y0
            face_count=int(np.count_nonzero(face[y_start:y_end]>=150))
            gap=native[y_end:,:,3]>=150
            contact_gap=gap[:,-8:] if side=="left" else gap[:,:8]
            # The antialiased bottom corner may round in by one pixel; follow its opaque mass.
            connected=np.zeros(contact_gap.shape,dtype=bool);pending=[(0,x) for x in range(contact_gap.shape[1]) if contact_gap[0,x]]
            while pending:
                gy,gx=pending.pop()
                if not (0<=gy<contact_gap.shape[0] and 0<=gx<contact_gap.shape[1]) or connected[gy,gx] or not contact_gap[gy,gx]:continue
                connected[gy,gx]=True;pending.extend(((gy-1,gx),(gy+1,gx),(gy,gx-1),(gy,gx+1)))
            gate(preset+"-opaque-contact-"+side,face_count>=8 and len(gap)>=4 and all(connected.any(axis=1)),side_pixels=face_count,
                 connected_opaque_gap_rows=list(map(int,connected.sum(axis=1))),gap_corner_alpha=list(map(int,face[y_end:])))
            foot=int(np.count_nonzero(native[-1,:,3]>=150));gate(preset+"-chat-foot-"+side,foot>=8,opaque_pixels=foot)
        a=np.array(overlay.getchannel("A"));protected=[list(map(int,v["desired_surround_outer"])),v["aux"],v["status"]]
        for panel in v["panels"].values():protected.append(panel["inner"])
        for i,box in enumerate(protected):
            x1,y1,x2,y2=map(int,box);count=int(np.count_nonzero(a[max(0,y1-top):max(0,y2-top),x1:x2]))
            gate(preset+f"-protected-{i}",count==0,overlap_pixels=count,box=box)
        body=a[:body_end];mask=np.ones(body.shape,dtype=bool)
        x1,y1,x2,y2=map(int,v["desired_surround_outer"]);mask[max(0,y1-top):min(body_end,y2-top),x1:x2]=False
        empty=float(np.mean(body[mask]==0));gate(preset+"-combined-body-empty",empty>=.75,transparent_fraction=empty)
        # Measure actual cap/fill joins, repetitions, joint shoulders and corner/edge joins.
        actual=np.array(layer);seams=[]
        positions=[sizes["cap"]]+list(range(sizes["cap"]+256,W-sizes["cap"],256))+[W-sizes["cap"]]
        for y1,y2 in ((split-top-b,split-top),(split-top,split-top+b)):
            band=actual[y1:y2]
            local=np.abs(np.diff(band.astype(float),axis=1)).mean(axis=(0,2));threshold=float(np.median(local)*2+8)
            for x in positions:
                d=difference(band[:,x-1],band[:,x]);seams.append(dict(x=x,y=[y1+top,y2+top],difference=d,limit=threshold))
        gate(preset+"-actual-cap-tile-seams",all(s["difference"]<=s["limit"] for s in seams),measurements=seams)
        corner_rows=[]
        for p in placed:
            if not p["part"].startswith("surround_corner"):continue
            x,y=int(p["x"]),int(p["y"])-top
            right=p["part"].endswith(("tr","br"));bottom=p["part"].endswith(("bl","br"))
            for axis in ("x","y"):
                if axis=="x":
                    edge=x-1 if right else x+b;inside=x if right else x+b-1
                    one,two=actual[y:y+b,inside],actual[y:y+b,edge]
                    strip=actual[y:y+b,x-64:x] if right else actual[y:y+b,x+b:x+b+64]
                    neighbours=np.abs(np.diff(strip.astype(float),axis=1)).mean(axis=(0,2))
                else:
                    edge=y-1 if bottom else y+b;inside=y if bottom else y+b-1
                    one,two=actual[inside,x:x+b],actual[edge,x:x+b]
                    length=min(64,int(v["desired_surround_outer"][3]-v["desired_surround_outer"][1])-2*b)
                    strip=actual[y-length:y,x:x+b] if bottom else actual[y+b:y+b+length,x:x+b]
                    neighbours=np.abs(np.diff(strip.astype(float),axis=0)).mean(axis=(1,2))
                d=difference(one,two);limit=float(np.median(neighbours)*2+8)
                corner_rows.append(dict(corner=p["part"],axis=axis,difference=d,limit=limit))
        gate(preset+"-actual-corner-seams",all(s["difference"]<=s["limit"] for s in corner_rows),measurements=corner_rows)
        joint_seams=[]
        for cy1,cy2 in ((split-top,split-top+b),(v["status"][1]-top-b,v["status"][1]-top)):
            strip=actual[cy1:cy2];local=np.abs(np.diff(strip.astype(float),axis=1)).mean(axis=(0,2));limit=float(np.median(local)*2+8)
            for centre in v["joints"]:
                for x in (centre-b-1,centre+b+1):
                    d=difference(strip[:,x-1],strip[:,x]);joint_seams.append(dict(x=x,y=[cy1+top,cy2+top],difference=d,limit=limit))
        gate(preset+"-actual-joint-rail-seams",all(s["difference"]<=s["limit"] for s in joint_seams),measurements=joint_seams)
        la=np.array(layer.getchannel("A"));ox1,oy1,ox2,oy2=map(int,v["desired_surround_outer"])
        sides=[la[oy1-top:oy1-top+b,ox1+b:ox2-b],la[oy2-top-b:oy2-top,ox1+b:ox2-b],
               la[oy1-top+b:oy2-top-b,ox1:ox1+b],la[oy1-top+b:oy2-top-b,ox2-b:ox2]]
        gate(preset+"-outline-full-four-sides",all(np.all(s==255) for s in sides),nonopaque=[int(np.count_nonzero(s!=255)) for s in sides],thickness=b)
        pet=np.array(layer.getchannel("A")).copy()
        pet[int(v["desired_surround_outer"][1])-top:int(v["desired_surround_outer"][3])-top,int(v["desired_surround_outer"][0]):int(v["desired_surround_outer"][2])]=0
        gate(preset+"-no-pet-frame",not np.any(pet[int(v["aux"][1])-top:int(v["aux"][3])-top,int(v["aux"][0]):int(v["aux"][2])]))
    if draw.THEME == "horde":
        transfer=json.loads((draw.HERE/"palette-transfer.json").read_text(encoding="utf8"))
        source_proof=[]
        for record in transfer["records"]:
            original=draw.ROOT/record["source"]
            tinted=draw.ROOT/record["output"]
            a=np.asarray(Image.open(original).convert("RGBA"));b=np.asarray(Image.open(tinted).convert("RGBA"))
            source_proof.append(draw.digest(original.read_bytes())==record["source_sha256"] and draw.digest(tinted.read_bytes())==record["output_sha256"] and np.array_equal(a[:,:,3],b[:,:,3]))
        gate("horde-approved-devil-source-alpha",len(source_proof)==3 and all(source_proof))
        shape=[]
        for relative in catalogue:
            path=Path(relative)
            if path.stem == "deck_crest":
                continue
            preset=path.parts[3];name=path.stem
            approved_path="Collection/AddOns/DevilForever_Appearance/"+relative.replace("Themes/horde/","Themes/devil/")
            data=draw.subprocess.check_output(["git","-C",str(draw.ROOT),"show","d4bcae92:"+approved_path])
            original=np.asarray(Image.open(draw.io.BytesIO(data)).convert("RGBA"))
            actual=np.asarray(Image.open(appearance/relative).convert("RGBA"))
            expected=original[:,:,3].copy()
            mask=(expected>=220)&(actual[:,:,3]>=220)
            if name in ("deck_fill","deck_cap_left","deck_cap_right"):
                v=draw.GEOMETRY[preset];start=v["status"][1]-v["surface_bounds"]["split"]
                expected=np.asarray(draw.frozen_alpha(preset,name))
                mask[start:]=False
            one=original[:,:,:3]@np.array([.299,.587,.114]);two=actual[:,:,:3]@np.array([.299,.587,.114])
            delta=abs(one[mask]-two[mask])
            correlation=float(np.corrcoef(one[mask],two[mask])[0,1]) if mask.sum()>1 else 1.
            shape.append(dict(file=relative,alpha_different_pixels=int(np.count_nonzero(expected!=actual[:,:,3])),
                              max_luminance_error=float(delta.max()) if len(delta) else 0.,luminance_correlation=correlation))
        gate("horde-approved-devil-native-alpha",len(shape)==54 and all(r["alpha_different_pixels"]==0 for r in shape),files=len(shape))
        gate("horde-approved-devil-native-shading",all(r["max_luminance_error"]<=3 and r["luminance_correlation"]>=.999 for r in shape),max_luminance_error=max(r["max_luminance_error"] for r in shape),minimum_correlation=min(r["luminance_correlation"] for r in shape))
        draw.save_json(output/"approved-devil-shape.json",dict(revision="d4bcae92",source_alpha_matches=source_proof,parts=shape,
                       status_alpha="Horde fixed 162 with final metal line 255; excluded from metal luminance comparison"))
    boundary=json.loads((output/"boundary-before.json").read_text(encoding="utf8"));current=draw.boundary_snapshot()
    mismatch=[p for p,h in boundary.items() if current.get(p)!=h]
    gate("other-themes-Lua-presets",not mismatch,mismatches=mismatch,files=len(boundary))
    common=[]
    for preset in draw.PRESETS:
        for name in ("deck_fill","deck_joint","rivet","surround_edge_top","surround_edge_left"):
            groups={}
            for theme in draw.runtime.hud_parts.THEMES:
                path=(appearance if theme==draw.THEME else draw.APPEARANCE)/f"Themes/{theme}/Parts/{preset}/{name}.tga"
                errors,art=draw.runtime.hud_parts.read_tga(path);assert not errors
                groups.setdefault(draw.digest(art.getchannel("A").tobytes()),[]).append(theme)
            exceptions=["orc","tauren"]+(["devil"] if name=="deck_fill" else [])+(["alliance"] if name in ("rivet","deck_fill","deck_joint") else [])
            if name in ("deck_fill","deck_joint"):
                path=(appearance if draw.THEME=="alliance" else draw.APPEARANCE)/f"Themes/alliance/Parts/{preset}/{name}.tga"
                errors,part=draw.runtime.hud_parts.read_tga(path)
                relative=f"Collection/AddOns/DevilForever_Appearance/Themes/alliance/Parts/{preset}/{name}.tga"
                original=draw.subprocess.check_output(["git","-C",str(draw.ROOT),"show","9313a13a:"+relative])
                expected=np.array(Image.open(draw.io.BytesIO(original)).getchannel("A"))
                size=draw.SIZES[preset][name]
                start=draw.GEOMETRY[preset]["status"][1]-draw.GEOMETRY[preset]["surface_bounds"]["split"]
                if name=="deck_fill":
                    expected[start:size["height"]-1,:size["width"]]=255
                    expected[size["height"]-1,:size["width"]]=255
                else:
                    expected[start:size["height"],:size["width"]]=0
                gate(preset+"-alliance-status-specific-alpha-"+name,not errors and np.array_equal(np.array(part.getchannel("A")),expected))
            if name == "rivet":
                path=(appearance if draw.THEME=="alliance" else draw.APPEARANCE)/f"Themes/alliance/Parts/{preset}/rivet.tga"
                errors,empty_rivet=draw.runtime.hud_parts.read_tga(path)
                gate(preset+"-alliance-rivet-empty-rgba",not errors and not np.asarray(empty_rivet).any())
            regular=[digest for digest,themes in groups.items() if any(t not in exceptions for t in themes)]
            common.append(dict(preset=preset,part=name,groups=groups,approved_exceptions=exceptions if len(groups)>1 else []))
            gate(preset+"-common-alpha-"+name,len(regular)==1,groups=groups)
    draw.save_json(output/"common-alpha.json",common)
    if appearance==draw.APPEARANCE:
        before=json.loads((output/"manifest-before.json").read_text(encoding="utf8"));after=json.loads((draw.REFERENCE/"ornaments.json").read_text(encoding="utf8"))
        owned=(draw.THEME,) if draw.THEME=="devil" else ("horde","alliance")
        gate("other-manifest-rows",{k:v for k,v in before["themes"].items() if k not in owned}=={k:v for k,v in after["themes"].items() if k not in owned})
        gate("shared-"+draw.THEME+"-manifest",after["themes"][draw.THEME]==json.loads((output/"ornaments.json").read_text(encoding="utf8"))["themes"][draw.THEME])
    report=dict(game_observed=False,measurements=rows,failed=failures,passed=len(rows)-len(failures),total=len(rows))
    draw.save_json(output/"checks.json",report)
    print(f"{draw.THEME} redraw checks={len(rows)} passed={len(rows)-len(failures)} failed={len(failures)} actual_Lua_Apply=True game_observed=False",flush=True)
    for row in failures:print("FAIL "+json.dumps(row,ensure_ascii=False),flush=True)
    if failures:raise AssertionError(f"{len(failures)} redraw gates failed; see {output/'checks.json'}")
    return report


def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--stage",type=Path)
    parser.add_argument("--theme",choices=("devil","horde","alliance"),default="devil")
    args=parser.parse_args();draw.configure(args.theme)
    output=args.stage.resolve() if args.stage else draw.HERE
    verify(output,output/"appearance" if args.stage else draw.APPEARANCE)


if __name__=="__main__":main()
