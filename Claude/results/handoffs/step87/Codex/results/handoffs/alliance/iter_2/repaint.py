"""Repaint the supplied Alliance strips in their original canvas coordinates."""
from pathlib import Path
import json
import sys

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[5]
SOURCE = ROOT / "alliance-input"
DEST = ROOT / "alliance-output"
PRESETS = json.loads((SOURCE / "spec.json").read_text(encoding="utf-8"))["presets"]


def rect(p, box):
    x, y = p["canvas"]["origin_on_screen"]
    return tuple(np.subtract(box, (x, y, x, y)))


def region(box):
    l, t, r, b = box
    return np.s_[t:b, l:r]


def read(name, layer="whole"):
    return np.array(Image.open(SOURCE / f"{layer}-{name}.png"))


def mix(a, b, amount):
    return a + np.asarray(amount)[..., None] * (b - a)


def smooth(x, low, high):
    t = np.clip((x - low) / (high - low), 0, 1)
    return t*t*(3 - 2*t)


def as_bytes(a):
    return np.clip(np.rint(a), 0, 255).astype(np.uint8)


def cast(val, tint=(1., .99, .98)):
    return val[..., None] * np.asarray(tint)


def rolled(x, sigma):
    return np.exp(-.5*(x/sigma)**2)


def grain(x, y):
    # The status bar supplies the original weathered metal grain.
    a = stock[509 + np.mod(y, 22).astype(int), np.mod(x, 3840).astype(int), 0]
    return np.clip((a - 72)*.4, -9, 9)


def upper(result):
    # Recess the original curved highlights into a dark, fully cast outer corner.
    for side in (result, result[:, ::-1]):
        corner = side[80:108, 417:445]
        y, x = np.mgrid[0:28, 0:28]
        missing = 1 - corner[..., 3]/255
        edge = np.minimum(x, y)
        base = 41 + 4*smooth(x-y,-4,4) + grain(x+90,y)*.8
        base += 30*rolled(edge-.1,.7) - 15*rolled(edge-1.6,.9)
        base += 8*rolled(x-y, 1.2)
        corner[..., :3] = mix(corner[..., :3], cast(base), missing)
        corner[..., 3] = 255
        # Match the corner casting to the grain on the straight upright.
        joint = side[101:115,417:435,:3]
        joint[:] = mix(joint, (side[100:101,417:435,:3]*.28 +
                               side[112:113,417:435,:3]*.72),
                       rolled(np.arange(101,115)[:,None]-107.5,2.4)*.68)

    # Follow the gold channel inward to the exact bar bounds, including corners.
    y, x = np.mgrid[98:196,435:3405]
    inset = np.minimum.reduce((x-435,3404-x,y-98,197-y))
    paint = ((inset>=7) & (inset<=9))
    shade = np.interp(inset,[7,8,9],[29,24,17])
    shade += (grain(x+50,y)*.4 + 6*rolled(y-189, 2.1))
    band = result[98:196,435:3405]
    band[paint,:3] = cast(shade, (1,.87,.73))[paint]
    band[paint,3] = 255


def rail(result, frame):
    # One lighting profile for the full band. Keep the fine original scratches.
    y, x = np.mgrid[188:216,0:3840]
    edge = np.minimum(x, 3839-x)
    shade = np.interp(y, [188,190,194,195,196,199,203,207,209,210],
                     [27,30,29,36,47,54,70,87,95,100])
    texture = frame[188:216,:, :3].copy()
    texture -= np.median(texture, axis=1,keepdims=True)
    center = stock[188:216,:, :3].copy()
    center -= np.median(center, axis=1,keepdims=True)
    texture = mix(texture, center, smooth(edge,425,460)*smooth(y,196,204)*.75)
    pigment = cast(shade,(1,.973,.94)) + texture*.79 + cast(grain(x,y)*.45)
    before = result[188:216,:,:3]
    weight = smooth(y,195,197) + (1-smooth(y,195,197))*smooth(435-edge,0,2)
    before[:] = mix(before, pigment, weight)
    # Subtract the unornamented frame to recover the engraved streaks.
    streaks = stock[188:216,:,:3] - frame[188:216,:,:3]
    before += streaks * ((edge<190) & (y>=195) & (y<=203))[...,None]
    # Use the frame's lower gold lip as a continuous strip, including its turns.
    before[23:] = frame[211:216,:,:3]
    result[188:216,:,3] = 255
    for side in (result, result[:, ::-1]):
        flank = side[177:196,417:435,:3]
        z = np.arange(177,196)[:,None]
        target = np.interp(z,[177,183,189,194,195],[61,55,38,30,40])
        flank[:] = mix(flank,cast(target+grain(np.arange(18)+28,z)*.74),
                       smooth(z,177,188)*(1-smooth(z,190,196)))


def shoulder(result, left):
    # u grows out from the upright to the sword tip on either side.
    local = result[:, ::-1] if left else result
    y, u = np.mgrid[80:201,-17:417]
    tile = local[80:201,3406:]
    face = tile[..., :3]
    alpha = tile[..., 3]
    blade = stock[80:201,3406:]
    art = blade[..., :3].copy()
    if left:
        # Shift the specular falloff for light from the upper left.
        intensity = .965 + .12*rolled(u-287,95) - .13*rolled(u-102,38)
        intensity += .14*rolled(u-19,20)*smooth(138-y,0,13)
        art *= intensity[..., None]
    on_blade = (u>=0) & (y<188)
    face[on_blade] = art[on_blade]
    alpha[on_blade] = blade[on_blade,3]
    grain_map = grain(u+(478 if left else 332), y)
    # Turn the upright edge into the shoulder, tangent to the engraved spine.
    cove = (u>=0) & (u<22) & (y>=115) & (y<139)
    curvature = np.hypot(u-11,y-115)
    bright = 146 if left else 154
    # Match the tangent of the original bright edge at u=19.
    depth = np.where(u<19, 16-curvature, (140.76-.62*u-y)*.85)
    depth = np.where((u<11)&(y<115), u+5,depth)
    valley = 28 + 16*smooth(depth,-6,0) + 14*smooth(depth,0,5)
    valley += (bright-48)*rolled(depth,.88) + 13*rolled(depth,2.1)
    valley += 13*rolled(depth-8,1.3) + grain_map
    patch = smooth(y,109,120) * (1-smooth(u,15,21)) * smooth(u,-13,-6)
    patch *= smooth(depth,-10,-5)
    patch += (1-patch)*smooth(u,-9,-3)*(1-smooth(u,6,14))*smooth(y,123,134)*(1-smooth(y,153,170))
    face[:] = mix(face,cast(valley,(.98,.99,1.05)),patch)
    a = smooth(curvature,10.7,11.8)
    alpha[cove] = np.maximum(alpha[cove],255*a[cove])
    base = smooth(y,174,188) * (1-smooth(y,188,196)) * (1-smooth(u,0,14)) * smooth(u,-18,-14)
    lower = np.interp(y,[170,182,189,195,198],[62,55,38,33,52])
    face[:] = mix(face,cast(lower+grain_map*.6),base)
    # Reflect the metal onto the blade bed below the bevel rather than leaving
    # a horizontal cut through the brushed facet.
    foot = stock[187,3423:,:3].copy()
    if left:
        foot *= intensity[107,17:,None]
    shade = foot[np.clip(u,0,416)]
    root = smooth(u,65,80)*smooth(y,179,188)*(1-smooth(y,183,196))
    root *= 1-smooth(u,410,418)
    face[:] = mix(face,shade+cast(grain_map*.8),root)
    # Feather the silver facet under the shoulder into the raised front edge.
    lead = smooth(u,64,92)*smooth(y,183,188)*(1-smooth(y,188,194))
    face[:] = mix(face,cast(39+grain_map),lead*.25)
    # Model the negative space as an arch with a pair of radiused feet.
    dx = u-40.5
    half = np.abs(dx)
    top_dist = np.hypot(dx, (y-176)*1.13)-33.7
    lower_dist = np.hypot(np.maximum(half-24,0), np.maximum(y-176,0))-9.7
    d = np.where(y<176, top_dist, lower_dist)
    # A dark return, a rolled silver ridge, then the recessed engraved face.
    t = np.clip(dx/34,-1,1)
    direction = -1 if left else 1
    z = smooth(y,168,186)
    response = .5 + .5*direction*t
    bead = 10.4 - 3.4*z
    bead += 1.3*smooth(-dx,12,33) - 1.6*smooth(dx,15,36)
    value = 44 + 10*response + 7*rolled(d-1,.98)
    value += 17*rolled(d-bead+3,2.3) - 13*rolled(d-bead+1.7,.7)
    value += (87 + 34*response - 56*z)*rolled(d-bead,.82)
    value -= 18*smooth(d,bead+1,bead+3)
    value += 15*rolled(y-188,1.6) + grain_map*1.08 + 14*rolled(t-.6*direction,.29)*rolled(d-4,4)
    # Ease each arch bead into its adjacent upright or blade facet.
    boundary = bead + 3 + 4*smooth(-dx,10,34)
    cover = (1-smooth(d,boundary-2,boundary+2)) * smooth(y,132,138)
    cover *= 1-smooth(y,188,197)
    face[:] = mix(face,cast(value,(.98,.99,1.035)),cover)
    opening = (d<bead+2) & (y>135)
    alpha[opening] = 255*smooth(d[opening],-.75,.75)
    # Smooth the sawtooth along the long, nearly horizontal blade silhouette.
    section = slice(17+46,17+363)
    coverage = alpha[:64,section]
    edge = np.sum(1-coverage/255,axis=0)
    kernel = np.array([1,3,6,9,10,9,6,3,1])/48
    profile = np.convolve(np.pad(edge,4,mode="edge"),kernel,mode="valid")
    change = smooth(np.arange(edge.size),0,8)*smooth(np.arange(edge.size)[::-1],0,8)
    target = np.clip(1+np.arange(64)[:,None]-profile,0,1)*255
    color = face[:64,section]
    fill = (coverage<110) & (target>0)
    color[fill] = np.roll(color,-1,axis=0)[fill]
    coverage += (target-coverage)*change
    face[alpha==0] = 0


def lower(image, p):
    # The native divider texture and the original lower rail have different
    # pitches across presets. Blend the cast feet at their own panel axes.
    pan = p["panels"]
    l, t, r, b = rect(p, p["openings"]["chat1"])
    h = int(pan["status"]["y"] - p["canvas"]["origin_on_screen"][1]) - b
    trim = {12:7,8:5,6:4}[h]
    for n in range(1,5):
        axis = int(pan[f"seam{n}"]["x"])+1
        x = np.arange(-h-2,h+2)
        col = axis+x
        fade = smooth(abs(x+.5),.14*h,1.08*h)
        m = image[b+trim:b+h,:, :3]
        left = m[:,axis-h-5:axis-h-1].mean(axis=1,keepdims=True)
        right = m[:,axis+h+1:axis+h+5].mean(axis=1,keepdims=True)
        glint = mix(left, right, smooth(x,-h,h))
        glint += (m[:,col,:] - m[:,col,:].mean(axis=1,keepdims=True))*.05
        m[:,col,:] = mix(glint,m[:,col,:],.14*(1-fade))
        # Ambient shadow fades down the divider into the painted stem.
        post = image[t:t+h,axis-h-1:axis+h+1,:3]
        y = np.arange(h)[:,None]
        post *= (1-.38*(1-smooth(y,-1,h*.84)))[...,None]
        # Taper vertical flanges into the panel sill.
        flange = image[b-h:b,axis-h-1:axis+h+1,:3]
        feet = image[b:b+1,axis-h-1:axis+h+1,:3]
        flange[:] = mix(flange,feet,smooth(y,0,h)*.61)

    # Suppress isolated vertical seams that run into the end trims.
    for side in (image,image[:,::-1]):
        for start,stop in ((t-4,t),(b,b+trim+1)):
            lip = side[start:stop,:, :3]
            cols = np.arange(3*h,8*h)
            neighbors = np.stack([lip[:,cols+d] for d in (-2,-1,1,2)])
            med = np.median(neighbors,axis=0)
            bad = (np.abs(lip[:,cols,0]-med[...,0])>8).sum(axis=0)>=1
            lip[:,cols[bad]] = med[:,bad]
        # Curved ends have a few hot or black pixels from the old masks.
        toe = side[b:b+trim,h//2-1:h, :3]
        y, x = np.mgrid[0:trim,h//2-1:h]
        toe[:] = mix(toe, side[b:b+trim,h+2:h+3,:3],smooth(x,h*.25,h*.42))
        cap = side[t:t+h,:h,:3]
        y, x = np.mgrid[0:h,0:h]
        shade = cast(31 + 7*x/h + grain(x,y))
        cap[:] = mix(cap,shade, (1-smooth(x+y,h*.33,h*.71))*smooth(cap[...,0],53,98))
    # Continuous dark chamfer separating the worn face and the last brass edge.
    image[-2,:,:3] = image[-1,:,:3]*.19 + image[-3,:,:3]*.11


def fitted(a, w, h):
    return np.array(Image.fromarray(a).resize((w,h),Image.Resampling.LANCZOS))


def derive(name, uhd):
    p = PRESETS[name]
    canvas = read(name)
    frame = read(name,"frame")
    w = canvas.shape[1]
    end, top, _, _ = rect(p,p["ring"]["outer"])
    bar, start, _, stop = rect(p,p["ring"]["inner"])
    pane = rect(p,p["openings"]["chat1"])[1]

    # Sample each run bounded by actual edges. The vertical pillars and
    # gold corners are resampled independently of the open action slots.
    edges = [(0,417,0,end), (417,445,end,bar), (445,3395,bar,w-bar),
             (3395,3423,w-bar,w-end), (3423,3840,w-end,w)]
    for left,right,x0,x1 in edges:
        for y0,y1,t,b in [(80,108,top,start),(108,188,start,stop),(188,216,stop,pane)]:
            if left==445 and t==start:
                continue
            canvas[t:b,x0:x1] = fitted(uhd[y0:y1,left:right], x1-x0,b-t)
    # Restore the native tiny return and gold line at the panel junction.
    is_small = name=="fhd"
    lip = pane-(2 if is_small else 3)
    # Preserve the native panel end returns. Use an uninterrupted segment
    # of the reference frame for the lower gold lip across the divider heads.
    canvas[lip:pane] = frame[lip:pane]
    for n in range(1,5):
        c = int(p["panels"][f"seam{n}"]["x"])+1
        half = 11 if is_small else 16
        donor = canvas[lip:pane,c-4*half:c-2*half].copy()
        patch = canvas[lip:pane,c-half:c+half]
        ramp = smooth(abs(np.arange(-half,half)+.5),half*.64,half)
        patch[:] = as_bytes(mix(donor.astype(float),patch.astype(float),ramp))
    if is_small:
        native = read(name)
        for blade, dest in [(uhd[:,::-1],canvas[:,::-1]),(uhd,canvas)]:
            fit_end(blade,dest,end,top,stop)
        for out,src in [(canvas,native),(canvas[:,::-1],native[:,::-1])]:
            mask = 1-smooth(np.arange(end),27,45)
            patch = out[stop+4:stop+10,:end,:3]
            patch[:] = as_bytes(mix(patch.astype(float),src[stop+4:stop+10,:end,:3].astype(float),mask))
        for n in range(1,5):
            axis = int(p["panels"][f"seam{n}"]["x"])+1
            # Continue the fine dark groove where the native seam mask skips.
            for col, neighbor in ((axis-2,axis-3),(axis+1,axis+2)):
                ch = canvas[pane:pane+19,col,:3]
                ambient = canvas[pane:pane+19,neighbor,:3]*.9
                t = smooth(np.arange(19),4,18) if col<axis else np.zeros(19)
                ch[:] = as_bytes(mix(ambient,canvas[pane+19,col,:3],t))
    for side in (canvas,canvas[:,::-1]):
        wing = side[top:stop,:end]
        wing[wing[...,3]<8] = 0
    return canvas.astype(float)


def fit_end(blade, canvas, end, top, stop):
    # Reserve the full shoulder and a distinct engraved facet within 47 px.
    # Supersample the tapered joint and compress more of the straight blade.
    factor = 6
    y, x = np.mgrid[0:(stop-top+4)*factor,0:(end+5)*factor]
    x = (x+.5)/factor - 5
    y = (y+.5)/factor + top
    u = np.interp(x,[-5,0,3,21,24,29,34,36,47],[-10,0,8,80,94,156,236,349,417])
    scale = np.interp(x,[-5,0,16,24,47],[.59,.49,.395,.365,.33])
    v = np.where(y<stop,188+(y-stop)/scale,188+(y-stop)*28/16)
    v = np.where(x<0, np.maximum(80+(y-top)*1.17,v),v)
    source = blade[np.clip(v.astype(int),0,215),3423+np.floor(u).astype(int)]
    patch = fitted(source,end+5,stop-top+4)
    # An individual scroll from the blade survives reduction better than
    # squeezing all of the engraved curls into the same narrow facet.
    sy, sx = np.mgrid[0:11,0:17]
    scroll = fitted(blade[152:175,3608:3675],17,8).astype(float)
    detail = patch[47:58,28:45,:3]
    guide = sy-3
    placed = scroll[np.clip(guide,0,7),sx,:3]
    amount = smooth(sx,0,2)*(1-smooth(sx,12,16))
    amount *= smooth(guide,0,2)*(1-smooth(guide,5,8))
    detail[:] = as_bytes(mix(detail.astype(float), (placed-53)*1.28+52,amount))
    mix_x = smooth(np.arange(-5,end),-5,-1)
    mix_y = 1 - smooth(np.arange(top,stop+4),stop+1,stop+4)
    # Only the curved boundary is antialiased. The pillar is an opaque casting.
    patch[:,:5,3] = 255
    dst = canvas[top:stop+4,-end-5:]
    dst[:] = as_bytes(mix(dst.astype(float),patch.astype(float),mix_x*mix_y[:,None]*np.where(np.arange(-5,end)<0,smooth(np.arange(top,stop+4)[:,None],63,72),1)))


def check(name, out):
    p = PRESETS[name]
    ref = read(name)
    assert ref.shape == out.shape and out.dtype == np.uint8
    inner, outer = [rect(p,p["ring"][key]) for key in ("inner","outer")]
    assert np.array_equal(out[region(inner)],ref[region(inner)])
    for box in p["openings"].values():
        zone = region(rect(p,box))
        assert np.array_equal(out[zone],ref[zone])
    band = np.zeros(ref.shape[:2],dtype=bool)
    band[region(outer)] = True
    band[region(inner)] = False
    assert np.all(out[band,3] == 255)
    print(name,out.shape,"protected rectangles",len(p["openings"]),
          "opaque ring",int(band.sum()),"repairs",int((ref[band,3]<255).sum()))


def save(name, canvas):
    path = DEST / PRESETS[name]["return_file"]
    pixels = as_bytes(canvas)
    check(name,pixels)
    with path.open("xb") as stream:
        Image.fromarray(pixels).save(stream,format="PNG")
    assert np.array_equal(np.asarray(Image.open(path)),pixels)
    print(path.name, path.stat().st_size, "bytes")


if __name__ == "__main__":
    stock = read("uhd").astype(float)
    if "uhd" in sys.argv[1:]:
        result = stock.copy()
        upper(result)
        rail(result,read("uhd","frame").astype(float))
        shoulder(result,True)
        shoulder(result,False)
        lower(result,PRESETS["uhd"])
        save("uhd",result)
    for preset in ("qhd","fhd"):
        if preset in sys.argv[1:]:
            master = np.array(Image.open(DEST / PRESETS["uhd"]["return_file"]))
            result = derive(preset,master)
            lower(result,PRESETS[preset])
            save(preset,result)

