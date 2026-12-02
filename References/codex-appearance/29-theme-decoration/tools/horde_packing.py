"""Pack untouched captured hammer halves and masked same-preset painted flags."""
import cv2
import numpy as np
from PIL import Image, ImageDraw

import native_redraw as native
from native_paint import Atlas, uniform
from chat_top_rail import extend
from split_weapon_redraw import bare_corners, mounted_weapon, register_mounts

KNOTS = {
    "fhd": {"left": [(874,258),(891,258),(899,269),(892,281),(875,275)],
            "right": [(626,598),(646,602),(657,613),(648,628),(631,621)]},
    "qhd": {"left": [(1336,91),(1375,94),(1375,141),(1350,156),(1337,137)],
            "right": [(155,433),(184,435),(196,450),(187,483),(161,477)]},
    "uhd": {"left": [(1193,128),(1224,123),(1251,135),(1243,172),(1214,178),(1200,156)],
            "right": [(186,490),(212,494),(229,516),(221,550),(195,543)]},
}


def flag_bases(preset, painted, weapons, proof):
    g = native.GEOM[preset]
    x1, _, x2, _ = map(int, g["desired_surround_outer"])
    rail = g["ribbon"][1]
    bases, records = {}, {}
    for side in ("left", "right"):
        cell = painted.record["cells"][side]["component_box"]
        raw = np.array(painted.image)
        rgb = raw[:,:,:3].astype(float)
        red = ((rgb[:,:,0]>1.8*rgb[:,:,1]) & (rgb[:,:,0]>1.5*rgb[:,:,2]) &
               (rgb[:,:,0]>24) & (raw[:,:,3]>0)).astype("uint8")
        region = np.zeros(red.shape,dtype="uint8")
        region[cell[1]:cell[3],cell[0]:cell[2]] = 1
        contours,_ = cv2.findContours(red*region,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
        contour = max(contours,key=cv2.contourArea)
        mask = np.zeros(red.shape,dtype="uint8")
        cv2.drawContours(mask,[contour],-1,255,cv2.FILLED)
        mask = cv2.dilate(mask,np.ones((3,3),dtype="uint8"))*region
        knot = Image.new("L",painted.image.size)
        ImageDraw.Draw(knot).polygon(KNOTS[preset][side],fill=255)
        mask = np.maximum(mask,np.asarray(knot)*region)
        pixels = raw.copy()
        pixels[:,:,3] = np.minimum(pixels[:,:,3],mask)
        pixels[pixels[:,:,3]==0] = 0
        flag = Image.fromarray(pixels)
        box = flag.getchannel("A").getbbox()
        flag = flag.crop(box)
        mount = proof["native_placements"][side]
        wx, wy = mount["world_xy"]
        ox, oy = mount["mount_xy"]
        length = mount["native_half_size"][0]
        scale = mount["uniform_scale"]
        head_start = round(proof["source_record"]["head_bounds"][0]*scale)
        head_edge = wx+head_start if side=="left" else wx+length-head_start
        outer = max(0,wx) if side=="left" else min(g["screen"][0],wx+length)
        room = head_edge-outer if side=="left" else outer-head_edge
        max_width = min(x1//3, max(8,room-1), round(.28*min(x1,length)))
        factor = min(max_width/flag.width, {"fhd":12,"qhd":18,"uhd":25}[preset]/flag.height)
        fitted = uniform(flag, factor, painted.record["operations"], "flag-"+side)
        knot_x = round((np.mean([pt[0] for pt in KNOTS[preset][side]])-box[0])*factor)
        if room <= 0:
            # At 1080p the viewport ends inside the head. The actual grip and
            # its pennant are both off screen at this required head size.
            attach = wx+round(.05*length) if side=="left" else wx+round(.95*length)
        else:
            attach = outer+(1 if side=="left" else -1)*round(.10*room)
        fx = attach-knot_x
        if room > 0:
            fx = min(fx,head_edge-fitted.width) if side=="left" else max(fx,head_edge)
        fy = min(g["surface_bounds"]["split"]-fitted.height, rail-round(.63*fitted.height))
        base = Image.new("RGBA",weapons[side].size)
        base.alpha_composite(fitted,(fx-ox,fy-oy))
        records[side] = dict(source=painted.record["source"],source_sha256=painted.record["source_sha256"],
                             source_box=list(box),knot_polygon=KNOTS[preset][side],uniform_scale=factor,
                             native_size=list(fitted.size),world_xy=[fx,fy],visible_grip_width=max(0,room),
                             grip_attachment_x=attach,shoulder_width=x1)
        bases[side] = base
    return bases, records


def pack_horde_preset(preset, chat):
    path = native.HERE/f"artwork/faction-redraw/horde/round2-{preset}-paint.png"
    painted = Atlas(path,preset,cells=("left","right","rail"))
    overlays, weapon = mounted_weapon("horde",preset)
    flags, records = flag_bases(preset,painted,overlays,weapon)
    materials = Atlas(native.atlas_path("horde",preset),preset)
    materials.cells["rail"] = painted.cells["rail"]
    materials.record["cells"]["rail"] = dict(painted.record["cells"]["rail"],source=str(path),source_sha256=painted.record["source_sha256"])
    pack = native.pack_imagegen_preset("horde",preset,chat,atlas=materials,corners=bare_corners(preset))
    corners = {}
    g = native.GEOM[preset]
    rail, split = g["ribbon"][1], g["surface_bounds"]["split"]
    strip = painted.strip("rail",split-rail,64)
    for side, overlay in overlays.items():
        ox, oy = weapon["native_placements"][side]["mount_xy"]
        width, height = overlay.size
        a = np.zeros((height,width,4), dtype="uint8")
        xs = ox+np.arange(width)
        shoulder = xs<int(g["desired_surround_outer"][0]) if side=="left" else xs>=int(g["desired_surround_outer"][2])
        a[rail-oy:,shoulder,:3] = strip[:,xs[shoulder]%64]
        a[rail-oy:,shoulder,3] = 255
        base = extend(Image.fromarray(a), (ox, oy), g, pack["parts"]["surround_edge_bottom"])
        base.alpha_composite(flags[side])
        corner = base.copy()
        corner.alpha_composite(overlay)
        corners[side] = corner
        for label, image in (("weapon",overlay),("base",base),("flag",flags[side])):
            pack["proposals"][f"{preset}-round2-{label}-{side}.png"] = image
    pack["record"].update(method="Doomhammer-outside-surround-with-painted-pennants",
                          round2_base_source=painted.record,painted_flags=records,cap_shoulder_decoration=False)
    return register_mounts("horde",preset,pack,corners,weapon)
