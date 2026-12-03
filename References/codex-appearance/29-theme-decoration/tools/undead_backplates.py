"""Register the independently painted banks behind the existing Forsaken pools."""
from functools import lru_cache
import hashlib
import json

import cv2
import numpy as np
from PIL import Image
from scipy import ndimage

import native_redraw as native

ART=native.HERE/"artwork/race-redraw/undead"


# Native crops of painted falling water and their receiving bank faces, in local pixels.
RIGHT_FALL = {
    "fhd": ((5,28,14,51),(16,35,23,50)),
    "qhd": ((113,100,125,122),(11,82,21,114)),
    "uhd": ((181,146,196,175),(79,122,91,160)),
}


def right_bank_fall(plate,preset):
    source,destination=RIGHT_FALL[preset]
    sprite=plate.crop(source)
    px=np.asarray(sprite,dtype=float)
    wet=np.clip((px[:,:,1]-np.maximum(px[:,:,0],px[:,:,2])-8)/27,0,1)
    sprite.putalpha(Image.fromarray(np.rint(wet*px[:,:,3]).astype("uint8")))
    x,y,r,b=destination
    result=plate.copy()
    result.alpha_composite(sprite.resize((r-x,b-y),Image.Resampling.LANCZOS),(x,y))
    result.putalpha(plate.getchannel("A"))
    return result


@lru_cache(maxsize=3)
def painting(preset):
    record=json.loads((ART/"prompt-set.json").read_bytes())["R324"]["presets"][preset]
    path=ART/record["paint"]
    if hashlib.sha256(path.read_bytes()).hexdigest()!=record["sha256"]:
        raise ValueError(f"Unregistered {preset} backing paint")
    with Image.open(path) as source:
        image=source.convert("RGBA")
    alpha=np.asarray(image)[:,:,3]
    components,count=ndimage.label(alpha>=50)
    regions=ndimage.find_objects(components)
    ranked=np.argsort(np.bincount(components.ravel())[1:])[-4:]+1
    large=sorted(ranked,key=lambda k:regions[k-1][0].start)
    plates=large[:2]
    skulls=sorted(large[2:],key=lambda k:regions[k-1][1].start)
    cells={}
    for name,k in zip(("left","right","skull_left","skull_right"),[*plates,*skulls]):
        rows,cols=regions[k-1]
        box=(max(0,cols.start-2),max(0,rows.start-2),min(image.width,cols.stop+2),min(image.height,rows.stop+2))
        cell=image.crop(box)
        labels=components[box[1]:box[3],box[0]:box[2]]
        ink=ndimage.binary_dilation(labels==k,iterations=2)
        cell.putalpha(Image.fromarray(np.where(ink,np.asarray(cell)[:,:,3],0).astype("uint8")))
        cells[name]=cell
    return cells,record


def register_foreground(image, width, height, preset, side):
    """Register each hand and enlarge the aquatic band at the source painting's working density."""
    _,record=painting(preset)
    design=record["registration"][side]
    physical_scale=native.GEOM[preset]["screen"][1]/2160
    w,h=image.size
    yy,xx=np.indices((h,w),dtype=np.float32)
    turn=xx if side=="left" else w-1-xx
    source=design["hand_source_stops"]
    destination=design["hand_dest_stops"]
    ux=np.interp((turn+.5)/w,destination,source)*w-.5
    ux=ux if side=="left" else w-1-ux
    # The docking stone and the low toe retain their original depth.
    strength=np.minimum(np.clip((turn/w-.02)/.10,0,1),np.clip((.99-turn/w)/.06,0,1))
    depth=(h-.5-yy)*height/h
    end=height/physical_scale
    core=26 if preset=="uhd" and side=="left" else 29
    fitted_depth=np.interp(depth/physical_scale,[0,4,core,39,end],[0,6,21,35,end])*physical_scale
    uy=yy-(fitted_depth-depth)*strength*h/height
    pixels=cv2.remap(np.asarray(image.convert("RGBa")),ux.astype("float32"),uy.astype("float32"),
                     cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(pixels,"RGBa").convert("RGBA")


def glass_rgb(preset,x,y):
    cells,_=painting(preset)
    plate=np.asarray(cells["left"].convert("RGB"))
    # Sample the masonry at the tall dry end. The signed local grain preserves the near-black glass.
    q=plate[int(plate.shape[0]*.35):int(plate.shape[0]*.67),
            int(plate.shape[1]*.942):int(plate.shape[1]*.986)]
    light=q.astype("float32")@[.2126,.7152,.0722]
    grain=np.clip(np.rint((light-ndimage.gaussian_filter(light,2))/1.8),-4,4).astype(int)
    phase=np.asarray(x)%256
    ix=np.minimum(phase,255-phase)%q.shape[1]
    v=np.asarray(y)%(2*q.shape[0])
    iy=np.minimum(v,2*q.shape[0]-1-v)
    return np.uint8(np.array([16,18,17])+grain[iy,ix,None])


def texture_glass(pack,preset):
    g=native.GEOM[preset]
    cap=g["part_sizes"]["cap"]
    for name,x in (("deck_fill",cap),("deck_cap_left",0),("deck_cap_right",g["screen"][0]-cap)):
        a=np.array(pack["parts"][name])
        yy,xx=np.where(a[:,:,3]==92)
        a[yy,xx,:3]=glass_rgb(preset,xx+x-cap,yy-g["border"])
        pack["parts"][name]=Image.fromarray(a)


def layers(preset,side,foreground,geometry):
    cells,record=painting(preset)
    design=record["registration"][side]
    top=geometry["surface_bounds"]["top"]
    seat=geometry["ribbon"][1]-top
    scale=geometry["screen"][1]/2160
    width=foreground.width
    h=round(design["plate_height_uhd"]*scale)
    source=cells[side]
    colour=np.array(source).astype(int)
    green=colour[:,:,1]-np.maximum(colour[:,:,0],colour[:,:,2])
    colour[:,:,1]=np.minimum(255,colour[:,:,1]+np.maximum(green,0)*.7)
    source=Image.fromarray(colour.astype(np.uint8))
    starts=[0]
    ends=[0]
    for old,new in zip(design["outlet_source_x"],design["outlet_native_x"]):
        guard=min(2,old-1,new-1,width-old-2,width-new-2)
        starts.extend([old-guard,old+guard])
        ends.extend([new-guard,new+guard])
    starts.append(width)
    ends.append(width)
    # Seat a cut through solid masonry at the jamb; the feathered outside edge is not a docking face.
    trim=max(1,round(width*.012))
    if side=="left":
        starts[-1]-=trim
    else:
        starts[0]+=trim
    # Register the painted outlets in the clear spaces between this bank's individual arms.
    mesh=[((x,0,r,h),(a*source.width/width,0,a*source.width/width,source.height,
           z*source.width/width,source.height,z*source.width/width,0))
          for a,z,x,r in zip(starts,starts[1:],ends,ends[1:])]
    density=3
    mesh=[((x*density,0,r*density,h*density),coords) for (x,y,r,d),coords in mesh]
    plate=source.transform((width*density,h*density),Image.Transform.MESH,mesh,Image.Resampling.BICUBIC)
    plate=plate.resize((width,h),Image.Resampling.LANCZOS)
    back=Image.new("RGBA",foreground.size)
    direction=np.linspace(0,1,width)
    if side=="right":
        direction=direction[::-1]
    # Taper the stone bank into the pool instead of floating it above the shallow toe.
    depths=np.rint(np.interp(direction,[0,.10,.36,.78,1],[0,1,7,14,4])*scale).astype(int)
    for x,depth in enumerate(depths):
        back.paste(plate.crop((x,0,x+1,h)),(x,seat-h-int(depth)))
    skull=cells["skull_"+side]
    sw=round(design["skull_width_uhd"]*scale)
    skull=skull.resize((sw,max(4,round(sw*skull.height/skull.width))),Image.Resampling.LANCZOS)
    cx=round(width*design["skull_centre"])
    x=cx-sw//2 if side=="left" else width-cx-sw//2
    y=seat-round(design["skull_base_uhd"]*scale)-skull.height
    front=foreground.copy()
    front.alpha_composite(skull,(x,y))
    def canonical(image):
        a=np.array(image)
        a[a[:,:,3]==0]=0
        return Image.fromarray(a)
    if side=="right" and preset in ("qhd","uhd"):
        back=right_bank_fall(back,preset)
    back=canonical(back)
    front=canonical(front)
    combined=back.copy()
    combined.alpha_composite(front)
    return combined,back,front,dict(source=record["paint"],sha256=record["sha256"],backplate_box=back.getbbox(),
        skull_box=[x,y,x+skull.width,y+skull.height],dock_direction="right" if side=="left" else "left",
        hand_windows=design["hand_windows"],streams=design["streams"])
