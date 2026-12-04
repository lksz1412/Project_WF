"""Cut the Alliance casting and its native texture pages from the original painted HUD."""
from functools import lru_cache
import hashlib

import numpy as np
from PIL import Image

import native_redraw as native

APPROVED = "247b0ca8"
SOURCE = native.HERE / "faction-pilot/inputs/alliance/alliance-whole.png"
CHAT_PANES = ("chat1", "chat2", "chat3")
SWATCHES = {"silver-body-swatch": (1167,271,1466,325), "navy-marble-swatch": (597,407,1031,638),
            "gold-rim-divider-corner": (488,325,610,434), "body-outer-corner": (0,312,162,447)}
SURROUND = tuple("surround_"+s for s in ("edge_top","edge_bottom","edge_left","edge_right",
                                         "corner_tl","corner_tr","corner_bl","corner_br"))
FRAME_PARTS = ("band_fill","band_cap_left","band_cap_right","deck_fill","deck_cap_left",
               "deck_cap_right","deck_joint",*SURROUND)
WIDEN = {"fhd":8,"qhd":11,"uhd":16}
GLASS_ALPHA = 241
NAVY_CROP = (687,422,815,550)


@lru_cache(maxsize=1)
def original():
    with Image.open(SOURCE) as image:
        return image.convert("RGB")


def fold(x, length):
    p = np.asarray(x) % length
    return np.minimum(p, length-1-p)


def sample(u, v):
    """Bilinear texture lookup. Both coordinates refer to the original 2172×724 painting."""
    u,v = np.broadcast_arrays(u,v)
    x,y = np.floor(u).astype(int),np.floor(v).astype(int)
    fx,fy = (u-x)[...,None],(v-y)[...,None]
    a=np.asarray(original())
    return np.rint((a[y,x]*(1-fx)+a[y,x+1]*fx)*(1-fy) +
                   (a[y+1,x]*(1-fx)+a[y+1,x+1]*fx)*fy).astype(np.uint8)


def glass(preset,x,y):
    return np.asarray(original())[NAVY_CROP[1]+fold(y,256),NAVY_CROP[0]+fold(x,256)]


def frame_rows(g,y):
    split,b=g["surface_bounds"]["split"],g["border"]
    start,end=g["ribbon"][1],g["status"][1]
    lip=max(2,round(b*.40))
    return np.interp(y,[start,start+b-1,split-1,split,split+b-lip-1,split+b-1,
                        end-b,end-lip-1,end-1],
                     [252,278,298,302,336,345,654,664,674])


def header(g,x,y):
    start=g["ribbon"][1]
    cap,b=g["part_sizes"]["cap"],g["border"]
    x=np.asarray(x)
    left,_,right,_=map(int,g["desired_surround_outer"])
    # The width of the repeating surround edge is fixed by the game's texture atlas.
    u=np.where(y < start+b, 1188+fold(x-left-b,64), 1169+fold(x-cap,256))
    rgb=sample(u,frame_rows(g,y))
    return rgb


def surround_tiles(preset,b):
    """Fit the upper opening's original rim to eight Parts, including its four turns."""
    g=native.GEOM[preset]
    left,roof,right,floor=map(int,g["desired_surround_outer"])
    source=original()
    # Rows 39–62 contain the silver plate and its inset gold moulding on the raised original step.
    strip=np.asarray(source.crop((500,39,532,63)).resize((32,b),Image.Resampling.LANCZOS))
    strip=np.concatenate((strip,strip[:,::-1]),axis=1)
    xx=np.arange(64)[None,:]
    y=np.arange(b)[:,None]
    bottom=header(g, left+b+xx, g["ribbon"][1]+y) if b==g["border"] else strip[::-1]
    edges={"edge_top":strip, "edge_bottom":bottom, "edge_left":strip.transpose(1,0,2),
           "edge_right":strip[::-1].transpose(1,0,2)}
    tiles={**edges}
    y,x=np.indices((b,b))
    for end in ("tl","tr","bl","br"):
        rightward=end[1]=="r"
        lower=end[0]=="b"
        u=b-1-x if rightward else x
        v=b-1-y if lower else y
        distance=np.hypot(b-.5-u,b-.5-v)
        depth=np.clip(np.rint(b-.5-distance),0,b-1).astype(int)
        arc=strip[depth,(u+v)%64].copy()
        outside=distance>b
        arc[outside]=sample(1191+u[outside],276+v[outside])
        # The neighbouring tile can end on a partial repeat. Continue that very texel.
        phase_x=(right-left-2*b-1)%64 if rightward else 0
        phase_y=(floor-roof-2*b-1)%64 if lower else 0
        arc[:,0 if rightward else -1]=edges["edge_bottom" if lower else "edge_top"][:,phase_x]
        arc[0 if lower else -1]=edges["edge_right" if rightward else "edge_left"][phase_y]
        tiles["corner_"+end]=arc
    return {"surround_"+name:tile for name,tile in tiles.items()}


def redraw_frame(parts,preset):
    g=native.GEOM[preset]
    b,cap=g["border"],g["part_sizes"]["cap"]
    width=g["screen"][0]
    top,split=g["surface_bounds"]["top"],g["surface_bounds"]["split"]
    start,end=g["ribbon"][1],g["status"][1]
    tiles=surround_tiles(preset,b)
    for name in FRAME_PARTS:
        raw=np.array(parts[name])
        size=native.SIZES[preset][name]
        w,h=size["width"],size["height"]
        p=raw[:h,:w]
        yy,xx=np.indices((h,w))
        if name in tiles:
            p[:,:,:3]=tiles[name]
        elif name.startswith("band"):
            wx=xx+(width-cap if name.endswith("right") else cap if name.endswith("fill") else 0)
            wy=yy+top
            p[wy<start]=0
            visible=wy>=start
            rgb=header(g,wx,wy)
            # The original small silver leaves lie in the casting, below the sword's cut face.
            distance=np.minimum(wx,width-1-wx)
            leaf=(distance<cap-2)&(wy>=start+b)&(wy<split)
            u=np.interp(distance,[0,cap-1],[72,234])
            v=frame_rows(g,wy)
            rgb[leaf]=sample(u[leaf],v[leaf])
            p[visible,:3]=rgb[visible]
        else:
            h=end-split
            p=p[:h]
            yy,xx=yy[:h],xx[:h]
            wy=yy+split
            wx=xx+(width-cap if name.endswith("right") else cap if name.endswith("fill") else 0)
            u=1169+fold(wx-cap,256)
            v=frame_rows(g,wy)
            rgb=sample(u,v)
            sy=np.interp(wy,[split,split+b-1,split+b+10,end-b-9,end-b,end-1],
                         [302,345,361,646,654,674])
            rail=(yy<b)|(wy>=end-b)
            sy=np.where(rail,v,sy)
            glass_rgb=glass(preset,wx-cap,yy-b)
            if name=="deck_joint":
                centre=(w-1)/2
                uv=542+(xx-centre)*1.55*(12/b)
                rgb=sample(uv,sy)
                # Top and bottom of the web are the same broad casting as the neighbouring Parts.
                broad=(yy<b)&(v<337)
                rgb[broad]=header(g,wx,wy)[broad]
                for side,edge in ((-1,centre-b+.5),(1,centre+b-.5)):
                    xs=np.array(g["joints"])+side*(b+1)
                    candidates=sample(1169+fold(xs[None,:]-cap,256),v[:,:1])
                    # Pick an actual painted column with the smallest worst seam over the four placements.
                    best=min(range(4),key=lambda i: np.abs(candidates[rail[:,0]].astype(float)-
                             candidates[rail[:,0],i:i+1]).mean(axis=(0,2)).max())
                    edge_texel=np.broadcast_to(candidates[:,best:best+1],rgb.shape)
                    mask=rail & ((xx<=edge) if side<0 else (xx>=edge))
                    rgb[mask]=edge_texel[mask]
            elif name.startswith("deck_cap"):
                distance=xx if name.endswith("left") else w-1-xx
                u=distance*max(1,12/b)
                if name.endswith("right"):
                    u=2171.0-u
                # Beyond the curved return the source coordinate rejoins the same silver sheet
                # as the straight run. Its boundary therefore has no rectangular cap highlight.
                phase=np.clip((distance-1.5*b)/(cap-2-1.5*b),0,1)
                uv_join=phase*phase*(3-2*phase)
                u=np.where(rail,u+(1169+fold(wx-cap,256)-u)*uv_join,u)
                # Source's rounded end and lower corner extend through both rail and upright.
                turn=(distance<cap-2)
                rgb[turn]=sample(np.minimum(u,2170),sy)[turn]
                opaque=p[:,:,3]==255
                glass_rgb[turn & opaque]=rgb[turn & opaque]
            rgb=np.where((p[:,:,3]==92)[:,:,None],glass_rgb,rgb)
            p[:,:,:3]=rgb
        raw[raw[:,:,3]==0]=0
        parts[name]=Image.fromarray(raw)
    boxes={name:panel["outer"] for name,panel in g["panels"].items()}
    return dict(source=SOURCE.relative_to(native.ROOT).as_posix(),swatches=SWATCHES,
                source_rgba_sha256=hashlib.sha256(Image.open(SOURCE).convert("RGBA").tobytes()).hexdigest(),
                pane_art_bounds=boxes,thickness_px=b,chat_top_band_y=start,
                native_chat_alpha=92,requested_chat_alpha=GLASS_ALPHA,surround_outward_px=WIDEN[preset],
                navy_rgb_exposure=[1,1,1],divider_source_x=542,
                glass_parts=["deck_fill","deck_cap_left","deck_cap_right"])


def register_frame_pages(preset,pack):
    g=native.GEOM[preset]
    b=g["border"]
    joint=pack["parts"]["deck_joint"]
    w=native.SIZES[preset]["deck_joint"]["width"]
    inner_x=(w-(2*b+2))//2
    # Four native T-junctions sit on the body, below the surround and outside the openings.
    dy=max(0,pack["record"]["chat_frame"]["surround_outer"][3]-g["surface_bounds"]["split"])
    face=joint.crop((inner_x,dy,inner_x+2*b+2,dy+b))
    for i in range(4):
        name=f"divider{i+1}_top"
        entry,canvas=native.packed_ornament("alliance",preset,name,face,[-b-1,dy])
        pack["entries"].append(entry)
        pack["ornaments"][name]=canvas
    return pack


def backing():
    raw=np.asarray(original().crop(NAVY_CROP))
    row=np.concatenate((raw,raw[:,::-1]),axis=1)
    tile=Image.fromarray(np.concatenate((row,row[::-1]),axis=0)).convert("RGBA")
    tile.putalpha(GLASS_ALPHA)
    return tile


def shoulder_marble(preset,shoulder):
    g=native.GEOM[preset]
    h=g["surface_bounds"]["split"]-g["ribbon"][1]
    start=g["ribbon"][1]-g["surface_bounds"]["top"]
    face_start={"fhd":2,"qhd":3,"uhd":4}[preset]
    return np.asarray(shoulder)[start+face_start:start+h-3,:256,:3].astype(float)


def marble_sample(preset,along,across,shoulder):
    donor=shoulder_marble(preset,shoulder)
    return donor[fold(across,2*len(donor)),(37+fold(along,512))%256]


def paint_pewter(pixels,preset,along,across,shoulder,contact=None,previous_metal=None):
    rgb=pixels[:,:,:3].astype(float)
    warm=rgb[:,:,0]-rgb[:,:,2]
    core=warm>=35
    expanded=np.pad(core,1)
    near=np.logical_or.reduce([expanded[y:y+core.shape[0],x:x+core.shape[1]]
                              for y in range(3) for x in range(3)])
    gold=core|(near&(warm>6)&(np.ptp(rgb,axis=2)/np.maximum(rgb.max(axis=2),1)>=.12))
    if previous_metal is not None:
        gold&=~previous_metal
    metal=(pixels[:,:,3]>0)&~gold
    donor=marble_sample(preset,along,across,shoulder)
    tone=donor@[.299,.587,.114]
    chroma=(donor-tone[:,:,None])*.15
    # A single exposure shift preserves the donor's native spatial detail and contrast.
    relief=tone-tone[metal].mean()
    if contact is not None:
        relief-=16*contact
    lo,hi=40.,110.
    for _ in range(20):
        centre=(lo+hi)/2
        grey=np.clip(centre+relief,25,143)
        bounded=np.clip(chroma,-grey[:,:,None]*.02,grey[:,:,None]*.02)
        painted=np.clip(np.rint(grey[:,:,None]+bounded),25,145).astype(np.uint8)
        if (painted[metal]@[.299,.587,.114]).mean()<76.5:
            lo=centre
        else:
            hi=centre
    pixels[metal,:3]=painted[metal]
    return pixels


def cast_ring(preset,t,parts):
    shoulder=parts["band_fill"]
    g=native.GEOM[preset]
    b=g["border"]
    left,roof,right,floor=map(int,g["desired_surround_inner"])
    buttons=np.array([cell["full_button"] for bar in g["bars"] for cell in bar["buttons"]])
    clearance=max(int(left-np.floor(buttons[:,0].min())),int(roof-np.floor(buttons[:,1].min())),
                  int(np.ceil(buttons[:,2].max())-right),int(np.ceil(buttons[:,3].max())-floor))
    face=np.asarray(original().crop((1140,102,1172,125)).resize((32,t-clearance),Image.Resampling.LANCZOS))
    texture=np.concatenate((face,face[:,::-1]),axis=1)
    cross=np.zeros((t,64,4),np.uint8)
    cross[:t-clearance,:,:3]=texture
    cross[:t-clearance,:,3]=255
    # The shared sill runs from the button opening's lower gold lip through the silver
    # body to the chat opening. These are the two actual lips in the original casting.
    bottom=np.zeros_like(cross)
    outer_floor=floor+t
    last_v=frame_rows(g,outer_floor-1)
    source_y=np.interp(np.linspace(0,1,t-clearance),
                       [0,.14,.27,.59,.73,.88,1],[247,254,262,296,308,333,last_v])
    sill=sample(1169+fold(np.arange(64),64)[None,:],source_y[:,None])
    bottom[clearance:,:,:3]=sill
    bottom[clearance:,:,3]=255
    side=cross.copy()
    pieces={"edge_top":cross, "edge_bottom":bottom, "edge_left":side.transpose(1,0,2),
            "edge_right":side[::-1].transpose(1,0,2)}
    yy,xx=np.indices((t,t))
    radius=t*.85
    d=np.hypot(np.maximum(radius-xx-.5,0),np.maximum(radius-yy-.5,0))
    depth=np.maximum(0,np.floor(np.where((xx<radius)&(yy<radius),radius-d,np.minimum(xx,yy)))).astype(int)
    depth=np.minimum(depth,t-clearance-1)
    alpha=np.rint(255*np.clip(radius+.5-d,0,1)).astype(np.uint8)
    alpha[(xx>=t-clearance)&(yy>=t-clearance)]=0
    previous_metal={}
    for tag in ("tl","tr","bl","br"):
        reverse_x=tag[1]=="r"; reverse_y=tag[0]=="b"
        patch=np.zeros((t,t,4),np.uint8)
        patch[:,:,:3]=texture[depth,(xx+yy)%64]
        if reverse_y:
            angle=np.arctan2(np.maximum(0,radius-yy-.5),np.maximum(0,radius-xx-.5))
            across=(angle/(np.pi/2))[:,:,None]
            lower_face=sill[::-1][depth,(xx+yy)%64]
            patch[:,:,:3]=np.rint(patch[:,:,:3]*(1-across)+lower_face*across)
            top_face=depth<round((t-clearance)*11/23)
            sill_face=(source_y[::-1][depth]>=262)&(source_y[::-1][depth]<=308)
            top_lip=(depth>=round((t-clearance)*16/23))&(across[:,:,0]<1)
            previous=(top_face|sill_face)&~top_lip&(patch[:,:,:3].mean(axis=2)>=90)&(
                     patch[:,:,0].astype(int)-patch[:,:,2]<35)
            previous_metal["corner_"+tag]=previous[::-1,::-1 if reverse_x else 1].copy()
        patch[:,:,3]=alpha
        patch=patch[::-1 if reverse_y else 1,::-1 if reverse_x else 1].copy()
        # Both neighbours can terminate in the middle of a 64-texel repeat.
        xphase=(right-left-1)%64 if reverse_x else 0
        yphase=(floor-roof-1)%64 if reverse_y else 0
        patch[:,0 if reverse_x else -1]=pieces["edge_bottom" if reverse_y else "edge_top"][:,xphase]
        patch[0 if reverse_y else -1]=pieces["edge_right" if reverse_x else "edge_left"][yphase]
        pieces["corner_"+tag]=patch
    from shipped_ornament_samples import extension
    period=extension("alliance")["edge"][preset]
    pieces.update({name:np.tile(pixels,(1,period//64,1)) if name in ("edge_top","edge_bottom")
                   else np.tile(pixels,(period//64,1,1))
                   for name,pixels in pieces.items() if name.startswith("edge_")})
    result={}
    for name,pixels in pieces.items():
        h,w=pixels.shape[:2]
        page=Image.new("RGBA",(1<<(w-1).bit_length(),1<<(h-1).bit_length()))
        contact=None
        if name.startswith("corner_b"):
            yy,xx=np.indices((h,w))
            distance=w-1-xx if name.endswith("r") else xx
            ribbon_height=g["surface_bounds"]["split"]-g["ribbon"][1]
            contact=np.zeros((h,w))
            cap_seam=g["part_sizes"]["cap"]-(left-t)
            if 0<cap_seam<t:
                outer_alpha=pixels[:,-1 if name.endswith("r") else 0,3:4]/255
                bevel=(1-outer_alpha)**2*np.maximum(0,1-np.abs(distance-cap_seam)/1.5)*(distance>0)*(yy<ribbon_height)
                contact-=3*bevel
        yy,xx=np.indices((h,w))
        if name in ("edge_left","edge_right"):
            along=yy;across=xx if name=="edge_left" else t-1-xx
        elif name.startswith("corner_"):
            u=t-1-xx if name.endswith("r") else xx
            v=t-1-yy if name.startswith("corner_b") else yy
            along=u+v;across=np.minimum(u,v)
        else:
            along=xx;across=yy if name=="edge_top" else t-1-yy
        visible=paint_pewter(pixels.copy(),preset,along,across,shoulder,contact,previous_metal.get(name))
        visible[visible[:,:,3]==0]=0
        page.paste(Image.fromarray(visible))
        result["surround_"+name]=page
    # Continue the actual last UV slice, including partial horizontal and vertical repeats.
    for tag in ("tl","tr","bl","br"):
        reverse_x=tag[1]=="r";reverse_y=tag[0]=="b"
        key="surround_corner_"+tag
        patch=np.array(result[key])
        xphase=(right-left-1)%period if reverse_x else 0
        yphase=(floor-roof-1)%period if reverse_y else 0
        horizontal=np.asarray(result["surround_edge_bottom" if reverse_y else "surround_edge_top"])
        vertical=np.asarray(result["surround_edge_right" if reverse_x else "surround_edge_left"])
        for distance in range(3):
            cx=distance if reverse_x else t-1-distance
            cy=distance if reverse_y else t-1-distance
            for target,donor in ((patch[:t,cx],horizontal[:t,(xphase+distance*(1 if reverse_x else -1))%period]),
                                 (patch[cy,:t],vertical[(yphase+distance*(1 if reverse_y else -1))%period,:t])):
                neutral=np.ptp(target[:,:3].astype(float),axis=1)<=.06*np.maximum(target[:,:3].max(axis=1),1)
                donor_neutral=np.ptp(donor[:,:3].astype(float),axis=1)<=.06*np.maximum(donor[:,:3].max(axis=1),1)
                mask=neutral&donor_neutral&(target[:,3]>0)&(donor[:,3]>0)
                target[mask,:3]=donor[mask,:3]
        if reverse_y:
            yy,xx=np.indices((t,t))
            distance=t-1-xx if reverse_x else xx
            height=g["surface_bounds"]["split"]-g["ribbon"][1]
            window=(distance<10)&(yy<height)
            rgb=patch[:t,:t,:3].astype(float)
            neutral=np.ptp(rgb,axis=2)<=.06*np.maximum(rgb.max(axis=2),1)
            metal=neutral&(patch[:t,:t,3]>0)
            fixed=(yy<3)|(distance>=t-3)
            contact=window&metal&~fixed
            span=(g["screen"][0]-right-t) if reverse_x else left-t
            end=np.asarray(body_end("right" if reverse_x else "left",span,
                g["surface_bounds"]["top"],roof-t,g["ribbon"][1],g["surface_bounds"]["split"]))
            reference=end[g["ribbon"][1]-g["surface_bounds"]["top"]:]
            reference=reference[:,:10] if reverse_x else reference[:,-10:]
            target=(reference[:,:,:3]@[.299,.587,.114]).mean()
            world_x=(right if reverse_x else left-t)+xx
            under=header(g,world_x,yy+floor).astype(float)
            alpha=patch[:t,:t,3:4]/255
            low,high=-100.,100.
            for _ in range(20):
                shift=(low+high)/2
                trial=rgb.copy();trial[contact]=np.clip(np.rint(rgb[contact]+shift),25,145)
                observed=((trial*alpha+under*(1-alpha))@[.299,.587,.114])[window].mean()
                if observed<target:low=shift
                else:high=shift
            rgb[contact]=trial[contact]
            remaining=metal&~contact&~fixed
            low,high=-100.,100.
            for _ in range(20):
                shift=(low+high)/2
                trial=rgb.copy();trial[remaining]=np.clip(np.rint(rgb[remaining]+shift),25,145)
                if (trial[metal]@[.299,.587,.114]).mean()<76.5:low=shift
                else:high=shift
            patch[:t,:t,:3]=trial.astype(np.uint8)
            cap=g["part_sizes"]["cap"]
            seam=cap-(left-t)
            if 0<seam<t:
                start=g["ribbon"][1]-g["surface_bounds"]["top"]
                row=np.arange(min(t,height))
                columns=[t-1-seam,t-seam] if reverse_x else [seam-1,seam]
                world=(right if reverse_x else left-t)+np.array(columns)
                under=[]
                for wx in world:
                    name="band_cap_left" if wx<cap else "band_cap_right" if wx>=g["screen"][0]-cap else "band_fill"
                    index=wx if name=="band_cap_left" else wx-(g["screen"][0]-cap) if name=="band_cap_right" else (wx-cap)%256
                    under.append(np.asarray(parts[name])[start+row,index].astype(float))
                pair=patch[row[:,None],np.array(columns)[None,:]].astype(float)
                base=np.stack(under,axis=1)
                alpha=pair[:,:,3:]/255; beneath=base[:,:,3:]/255
                total=alpha+beneath*(1-alpha)
                composed=np.divide(pair[:,:,:3]*alpha+base[:,:,:3]*beneath*(1-alpha),total,
                                   out=np.zeros_like(pair[:,:,:3]),where=total>0)
                reference_index=1 if reverse_x else 0
                changed_index=1-reference_index
                desired=np.divide(composed[:,reference_index]*total[:,changed_index]-
                    base[:,changed_index,:3]*beneath[:,changed_index]*(1-alpha[:,changed_index]),
                    alpha[:,changed_index],out=pair[:,changed_index,:3].copy(),where=alpha[:,changed_index]>0)
                mask=(row>0)&(pair[:,changed_index,3]>0)&(np.ptp(pair[:,changed_index,:3],axis=1)<=
                     .06*np.maximum(pair[:,changed_index,:3].max(axis=1),1))
                grey=desired@[.299,.587,.114]
                desired=grey[:,None]+np.clip(desired-grey[:,None],-grey[:,None]*.02,grey[:,None]*.02)
                patch[row[mask],columns[changed_index],:3]=np.clip(np.rint(desired[mask]),25,145).astype(np.uint8)
        result[key]=Image.fromarray(patch)
    return result


@lru_cache(maxsize=1)
def rgba_original():
    with Image.open(SOURCE) as im:
        return im.convert("RGBA")


def fitted_source(u,v):
    # Map cutting coordinates into the original artwork, preserving its transparent silhouette.
    u,v=np.broadcast_arrays(u,v)
    x=np.clip(np.floor(u).astype(int),0,original().width-2)
    y=np.clip(np.floor(v).astype(int),0,original().height-2)
    fx,fy=(u-x)[:,:,None],(v-y)[:,:,None]
    rgba=np.asarray(rgba_original()).astype(float)
    rgba[:,:,:3]*=rgba[:,:,3:]/255
    pix=((1-fy)*((1-fx)*rgba[y,x]+fx*rgba[y,x+1])+fy*((1-fx)*rgba[y+1,x]+fx*rgba[y+1,x+1]))
    np.divide(pix[:,:,:3]*255,pix[:,:,3:],out=pix[:,:,:3],where=pix[:,:,3:]>0)
    pix=np.clip(np.rint(pix),0,255).astype(np.uint8)
    pix[pix[:,:,3]<70]=0
    return Image.fromarray(pix)


def body_end(side,width,top,roof,rail,split):
    yy,xx=np.indices((split-top,width))
    y=yy+top
    # Follow the continuous original casting from its sloping end through the whole leaf engraving.
    v=np.interp(y,[roof,split],[100,304])
    last=np.interp(v,[100,210,242,264,304],[139,144,159,203,225])
    distance=xx if side=="left" else width-1-xx
    u=(distance+.5)/width*last
    if side=="right":
        u=2171-u
    sheet=fitted_source(u,v)
    pixels=np.array(sheet)
    pixels[y<roof]=0
    return Image.fromarray(pixels)


def raised_step(preset,t,outer,shoulder):
    g=native.GEOM[preset]
    l,y,r,_=map(int,g["aux"])
    t=min(t,y-g["surface_bounds"]["top"]-2)
    start=y-t
    bottom=outer[1]
    yy,xx=np.indices((bottom-start,r-l+2*t))
    x=xx+l-t; world_y=yy+start
    u=np.interp(x,[l-t,l,r-1,r+t-1],[393,417,798,822])
    v=np.interp(world_y,[y-t,y,bottom],[39,63,99])
    pixels=np.array(fitted_source(u,v))
    pixels[(x>=l)&(x<r)&(world_y>=y)]=0
    width=pixels.shape[1]
    along=xx-t;across=yy.copy()
    for rightward in (False,True):
        distance=width-1-xx if rightward else xx
        pillar=(distance<t)&(yy>=t)
        turn=(distance<t)&(yy<t)
        angle=np.arctan2(np.maximum(t-distance,0),np.maximum(t-yy,0))
        offset=width-2*t if rightward else 0
        sign=1 if rightward else -1
        along=np.where(pillar,offset+sign*(t*np.pi/2+yy-t),along)
        along=np.where(turn,offset+sign*t*angle,along)
        across=np.where(pillar,distance,across)
        across=np.where(turn,t-np.hypot(t-distance,t-yy),across)
    return Image.fromarray(paint_pewter(pixels,preset,np.rint(along).astype(int),
                                       np.rint(across).astype(int),shoulder)),(l-t,start)


def ship_parts(preset,parts,t,outer):
    g=native.GEOM[preset]; b=g["border"];cap=g["part_sizes"]["cap"]
    width=g["screen"][0]; split=g["surface_bounds"]["split"]
    sy=g["status"][1]-split; status_h=g["status"][3]-g["status"][1]
    board=original().crop((931,679,1059,710)).resize((128,status_h),Image.Resampling.LANCZOS)
    status=np.asarray(board)
    status=np.concatenate((status,status[:,::-1]),axis=1)
    for name,origin in (("deck_fill",cap),("deck_cap_left",0),("deck_cap_right",width-cap)):
        pixels=np.array(parts[name]);active=pixels[:,:,3]==92
        pixels[active]=0
        w=native.SIZES[preset][name]["width"]
        phase=(origin+np.arange(w)-cap)%256
        pixels[sy:sy+status_h,:w,:3]=status[:,phase]
        parts[name]=Image.fromarray(pixels)
    top=g["surface_bounds"]["top"]
    rail=g["ribbon"][1]
    fill=np.asarray(parts["band_fill"])
    for side in ("left","right"):
        name="band_cap_"+side
        pixels=np.array(parts[name])
        world=np.arange(cap)+(0 if side=="left" else width-cap)
        span=outer[0] if side=="left" else width-outer[2]
        ix=world if side=="left" else world-outer[2]
        end=np.asarray(body_end(side,span,top,outer[1],rail,split))
        exterior=(ix>=0)&(ix<span)
        pixels[:rail-top,:cap,3]=0
        sl=slice(rail-top,split-top)
        phase=(world-cap)%fill.shape[1]
        raw=fill[sl,phase].copy()
        mask=end[sl,ix[exterior],3].astype(float)/255
        # At the cap/fill boundary the common rail has the same coverage on both sides.
        distance=np.minimum(world,width-1-world)[exterior]
        blend=np.clip((cap-1-distance)/max(1,b),0,1)
        raw[:,exterior,3]=np.rint(raw[:,exterior,3]*(1+(mask-1)*blend))
        pixels[sl,:cap]=raw
        parts[name]=Image.fromarray(pixels)
    parts.update(cast_ring(preset,t,parts))
    parts["pane_backing"]=backing()
    parts["pane_backing_aux"]=parts["pane_backing"].copy()
