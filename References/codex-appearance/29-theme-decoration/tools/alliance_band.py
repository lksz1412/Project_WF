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


def cast_ring(preset,t):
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
    pieces={"edge_top":cross, "edge_bottom":bottom, "edge_left":cross.transpose(1,0,2),
            "edge_right":cross[::-1].transpose(1,0,2)}
    yy,xx=np.indices((t,t))
    radius=t*.85
    d=np.hypot(np.maximum(radius-xx-.5,0),np.maximum(radius-yy-.5,0))
    depth=np.maximum(0,np.floor(np.where((xx<radius)&(yy<radius),radius-d,np.minimum(xx,yy)))).astype(int)
    depth=np.minimum(depth,t-clearance-1)
    alpha=np.rint(255*np.clip(radius+.5-d,0,1)).astype(np.uint8)
    alpha[(xx>=t-clearance)&(yy>=t-clearance)]=0
    for tag in ("tl","tr","bl","br"):
        reverse_x=tag[1]=="r"; reverse_y=tag[0]=="b"
        patch=np.zeros((t,t,4),np.uint8)
        patch[:,:,:3]=texture[depth,(xx+yy)%64]
        if reverse_y:
            angle=np.arctan2(np.maximum(0,radius-yy-.5),np.maximum(0,radius-xx-.5))
            across=(angle/(np.pi/2))[:,:,None]
            lower_face=sill[::-1][depth,(xx+yy)%64]
            patch[:,:,:3]=np.rint(patch[:,:,:3]*(1-across)+lower_face*across)
        patch[:,:,3]=alpha
        patch=patch[::-1 if reverse_y else 1,::-1 if reverse_x else 1].copy()
        # Both neighbours can terminate in the middle of a 64-texel repeat.
        xphase=(right-left-1)%64 if reverse_x else 0
        yphase=(floor-roof-1)%64 if reverse_y else 0
        patch[:,0 if reverse_x else -1]=pieces["edge_bottom" if reverse_y else "edge_top"][:,xphase]
        patch[0 if reverse_y else -1]=pieces["edge_right" if reverse_x else "edge_left"][yphase]
        pieces["corner_"+tag]=patch
    result={}
    for name,pixels in pieces.items():
        h,w=pixels.shape[:2]
        page=Image.new("RGBA",(1<<(w-1).bit_length(),1<<(h-1).bit_length()))
        visible=np.array(pixels);visible[visible[:,:,3]==0]=0
        page.paste(Image.fromarray(visible))
        result["surround_"+name]=page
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


def raised_step(preset,t,outer):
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
    return Image.fromarray(pixels),(l-t,start)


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
    parts.update(cast_ring(preset,t))
    parts["pane_backing"]=backing()
    parts["pane_backing_aux"]=parts["pane_backing"].copy()
