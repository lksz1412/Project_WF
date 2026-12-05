"""Pack ImageGen-painted shoulders and the registered lengthwise weapon cut-outs."""
import hashlib
import json
import subprocess

import numpy as np
from PIL import Image, ImageColor

import native_redraw as native
from alliance_band import APPROVED as ALLIANCE_REVISION, FRAME_PARTS, SOURCE as ALLIANCE_BAND, redraw_frame, register_frame_pages

WEAPONS = native.HERE / "Codex/weapons"
WEAPON_NAMES = {"horde":"doomhammer", "alliance":"shalamayne"}
# First column of the flipped lower Shalamayne cut past the gold guard: the blade starts here.
BLADE_START = 272
# Presets that keep the sword scale recorded at this revision (the blade-start rule would
# shrink them); their tip sits on the last screen column and the rest slides under the frame.
PRE_R356 = "e1fcf0f5"
KEPT_SCALE_PRESETS = ("fhd",)


def read_rgba(path):
    with Image.open(path) as image:
        return image.convert("RGBA")


def load_weapon(theme, split_axis="longitudinal"):
    if split_axis != "longitudinal":
        raise ValueError("The shipped shoulders use the upper and lower handle-axis cuts")
    name = WEAPON_NAMES[theme]
    path = WEAPONS / "registration.json"
    registration = json.loads(path.read_text(encoding="utf-8"))["weapons"][name]
    images, files = {}, {}
    for key in ("whole","upper","lower"):
        file = WEAPONS / registration[key]
        sha = hashlib.sha256(file.read_bytes()).hexdigest()
        if sha != registration["sha256"][key]:
            raise ValueError(f"{file}: capture hash differs from the registration")
        images[key] = read_rgba(file)
        files[key] = dict(file=str(file), sha256=sha, size=list(images[key].size))
    whole = images["whole"]
    cut = registration["cut_y"]
    if not (0 < cut < whole.height and all(abs(p[1]-cut)<=1 for p in registration["grip_centerline"])):
        raise ValueError("Source cut misses the handle centre line")
    boxes = dict(upper=[0,0,whole.width,cut], lower=[0,cut,whole.width,whole.height])
    for key,box in boxes.items():
        if images[key].size != whole.crop(box).size or images[key].tobytes() != whole.crop(box).tobytes():
            raise ValueError(f"{name}/{key}: supplied image is not the registered half")
    return whole,dict(name=name, registration=str(path), captured_files=files, source_record=registration,
                      split_axis="longitudinal", cut_y=cut, complementary_source_boxes=boxes,
                      whole_crop_equality=True, generated_weapon=False, copies_per_half=1)


def oriented_half(name, side):
    if name == "shalamayne":
        # The two halves of one capture: the upper cut on the left, the lower cut on the right,
        # each with its cut face at the bottom and the blade pointing to its screen edge.
        if side == "left":
            return read_rgba(WEAPONS/"shalamayne-r301-upper.png").transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        return read_rgba(WEAPONS/"shalamayne-r301-lower.png").transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    key = "upper" if side=="left" else "lower"
    source = read_rgba(WEAPONS/f"{name}-{key}.png")
    return source if side=="left" else source.transpose(Image.Transpose.ROTATE_180)


def alpha_measure(image):
    ys,xs = np.nonzero(np.asarray(image)[:,:,3]>30)
    return dict(pixels=len(xs), bounds=[int(xs.min()),int(ys.min()),int(xs.max())+1,int(ys.max())+1] if xs.size else None,
                height=int(ys.max()-ys.min()+1) if ys.size else 0)


def alliance_outer(preset):
    from shipped_ornament_samples import extension
    g = native.GEOM[preset]
    t = extension("alliance")["surround"][preset]
    l, y, r, b = map(int, g["desired_surround_inner"])
    return [l-t, y-t, r+t, b+t]


def fit_sword_pair(whole, preset):
    registry = json.loads((WEAPONS/"registration.json").read_text(encoding="utf8"))["weapons"]["shalamayne"]["r301"]
    cutouts = registry["cutouts"]
    loaded = {}
    for key, record in cutouts.items():
        path = WEAPONS/record["file"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != record["sha256"]:
            raise ValueError(f"Registered Alliance cut-out differs: {path}")
        loaded[key] = read_rgba(path)
    level, upper, lower = (loaded[k] for k in ("whole", "upper", "lower"))
    angle, cut = registry["level_angle_degrees"], registry["cut_y"]
    if level.tobytes() != whole.rotate(angle, Image.Resampling.BICUBIC, expand=True).tobytes():
        raise ValueError("The registered levelled cut-out differs from the original capture")
    if (upper.tobytes() != level.crop((0, 0, level.width, cut)).tobytes()
            or lower.tobytes() != level.crop((0, cut, level.width, level.height)).tobytes()):
        raise ValueError("The registered cuts do not match the levelled capture")
    record_path = (native.output_for("alliance")/"round2-sources.json").relative_to(native.ROOT).as_posix()
    approved = json.loads(subprocess.check_output(["git", "-C", str(native.ROOT), "show",
                                                  ALLIANCE_REVISION+":"+record_path]))
    reference = next(r["weapon"] for r in approved if r["preset"] == preset)
    sample_y=reference["scale_sample_offset_y"]
    outer = alliance_outer(preset)
    room = min(outer[0], native.GEOM[preset]["screen"][0]-outer[2])
    # One capture cut lengthwise: the lower cut (flipped so its cut face is at the bottom) goes right,
    # the upper cut (cut face already at the bottom) goes left. Both share source columns.
    source = lower.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
    bounds = source.getchannel("A").getbbox()
    def scaled(scale, half=source):
        size = tuple(round(n*scale) for n in half.size)
        return half.transform(size, Image.Transform.AFFINE, (1/scale, 0, 0, 0, 1/scale, sample_y/scale),
                              Image.Resampling.BICUBIC)
    if preset in KEPT_SCALE_PRESETS:
        kept = json.loads(subprocess.check_output(["git", "-C", str(native.ROOT), "show", PRE_R356+":"+record_path]))
        scale = next(r["weapon"]["common_scale"] for r in kept if r["preset"] == preset)
        right = scaled(scale)
        blade = round(BLADE_START*scale)
        rule = dict(scale_rule="kept_pre_r356", scale_source_revision=PRE_R356,
                    reference="scale recorded at "+PRE_R356+"; blade tip on the last screen column, the rest under the frame")
    else:
        # Largest uniform scale with the blade start on the outer surround edge and the tip on screen.
        scale = room/(bounds[2]-BLADE_START)
        while True:
            right = scaled(scale)
            blade = round(BLADE_START*scale)
            if max(right.getchannel("A").getbbox()[2], scaled(scale, upper).getchannel("A").getbbox()[2])-blade <= room:
                break
            scale -= 1e-4
        rule = dict(scale_rule="blade_start_at_outer_edge",
                    reference="blade start on the widened surround's outer edge, blade tip on the last screen column")
    proof = dict(**rule, source_blade_start_x=BLADE_START, blade_start_offset_px=blade,
                 tip_offset_px=right.getchannel("A").getbbox()[2], room_px=room,
                 level_angle_degrees=angle, level_size=list(level.size), level_grip_cut_y=cut,
                 scale_sample_offset_y=sample_y, sampling="bicubic rotation and isotropic bicubic scaling")
    proof["registered_level_cutouts"] = {key:dict(file=r["file"], sha256=r["sha256"]) for key,r in cutouts.items()}
    left = scaled(scale, upper).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return (left, right), scale, proof


def hammer_band(image, side):
    """Locate the two horizontal bevels and the exterior of the riveted metal strap."""
    frontal = image if side == "left" else image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    pixels = np.asarray(frontal)
    ratio = frontal.width / 537
    # The polished face between the centre and inner rivets stays visible even at 1080p.
    face = pixels[:, round(455*ratio):round(499*ratio), :3].astype(float)
    profile = np.median(face.mean(axis=2), axis=1)
    gradient = np.diff(profile)
    lo, hi = round(39*ratio), round(51*ratio)
    upper = lo + int(np.argmax(gradient[lo:hi])) + 1
    lo, hi = round(67*ratio), round(79*ratio)
    lower = lo + int(np.argmin(gradient[lo:hi])) + 1
    if gradient[upper-1] <= 10 or gradient[lower-1] >= -10:
        raise ValueError("Cannot identify both bevels of the pale riveted band")
    columns = np.nonzero(pixels[upper:lower, :, 3])[1]
    inner = int(columns.max())+1
    return upper, lower, inner if side == "left" else frontal.width-inner


def hammer_faces(whole, scale, cut):
    width, height = whole.size
    boxes = ((0, 0, width, cut), (0, cut, width, height))
    faces = [whole.resize((round(width*scale), round((b[3]-b[1])*scale)),
                          Image.Resampling.BILINEAR, box=b) for b in boxes]
    return faces[0], faces[1].transpose(Image.Transpose.ROTATE_180)


def fit_band_pair(whole, target):
    # With an odd number of source rows the handle centre passes through the middle pixel.
    cut = whole.height / 2
    original = hammer_faces(whole, 1, cut)
    distances = [im.height-hammer_band(im, side)[0] for im, side in zip(original, ("left", "right"))]
    nominal = whole.width * target / np.mean(distances)
    widths = sorted(range(round(nominal)-14, round(nominal)+15), key=lambda w: abs(w-nominal))
    for width in widths:
        scale = width/whole.width
        pair = hammer_faces(whole, scale, cut)
        landmarks = [hammer_band(im, side) for im, side in zip(pair, ("left", "right"))]
        if all(im.height-band[0] == target for im, band in zip(pair, landmarks)):
            return pair, landmarks, scale, cut
    raise ValueError(f"No shared isotropic hammer scale places both band edges {target} px above the rail")


def settle_on_rail(layer, rail_row):
    """Move a cut half down so the lowest row of its opaque body meets the rail top, then clear
    what overlaps the rail rows and every texel not connected to that body.
    Returns the layer, the drop in px and the two cleared texel counts."""
    from scipy import ndimage
    pixels = np.array(layer)
    eight = np.ones((3, 3), bool)
    opaque, _ = ndimage.label(pixels[:rail_row, :, 3] >= 200, structure=eight)
    body = opaque == 1+int(np.argmax(np.bincount(opaque.ravel())[1:]))
    drop = rail_row-1-int(np.nonzero(body.any(axis=1))[0].max())
    moved = np.zeros_like(pixels)
    moved[drop:] = pixels[:pixels.shape[0]-drop]
    rail_cleared = int(np.count_nonzero(moved[rail_row:, :, 3]))
    moved[rail_row:] = 0
    anchor = np.zeros(pixels.shape[:2], bool)
    anchor[drop:drop+rail_row] = body[:pixels.shape[0]-drop]
    inked, _ = ndimage.label(moved[:, :, 3] > 0, structure=eight)
    detached = (inked > 0) & ~np.isin(inked, np.unique(inked[anchor]))
    moved[detached] = 0
    return Image.fromarray(moved), drop, rail_cleared, int(detached.sum())


def mounted_weapon(theme, preset, outer=None):
    g = native.GEOM[preset]
    x1, y1, x2, y2 = map(int, g["desired_surround_outer"] if outer is None else outer)
    width = g["screen"][0]
    rail, split = g["ribbon"][1], g["surface_bounds"]["split"]
    whole, proof = load_weapon(theme)
    sides = ("left", "right")
    if theme == "horde":
        pieces, bands, scale, cut = fit_band_pair(whole, rail-y1)
        inner_edges = [band[2] for band in bands]
        proof.update(source_cut_y=cut, sampling="bilinear", reference="three-copper-rivet pale band")
    else:
        pieces, scale, sword_record = fit_sword_pair(whole, preset)
        proof.update(sword_record)
        proof["copies_per_half"] = {"upper": 1, "lower": 1}
        blade = sword_record["blade_start_offset_px"]
        if sword_record["scale_rule"] == "kept_pre_r356":
            # Tips on the first and last screen columns.
            inner_edges = [x1+pieces[0].getchannel("A").getbbox()[0], x2-(width-pieces[1].getchannel("A").getbbox()[2])]
        else:
            inner_edges = [pieces[0].width-blade, blade]
    world_top = min(y1, rail-max(piece.height for piece in pieces))
    images, positions = {}, {}
    for i, (side, piece, inner) in enumerate(zip(sides, pieces, inner_edges)):
        left = side == "left"
        edge = x1 if left else x2
        bounds = piece.getchannel("A").getbbox()
        wx, wy = edge-inner, rail-piece.height
        start = 0 if left else min(x2, wx+bounds[0])
        stop = max(x1, wx+bounds[2]) if left else width
        cleared = 0
        if theme == "alliance":
            # Everything between the surround's outer edges, at every height, goes under the frame:
            # the layer stops at the outer edge, so no hilt shows between buttons or above the roof.
            start, stop = (0, x1) if left else (x2, width)
            columns = np.arange(wx, wx+piece.width)
            cleared = int(np.count_nonzero(np.asarray(piece)[:, (columns >= x1) & (columns < x2), 3]))
        layer = Image.new("RGBA", (stop-start, split-world_top))
        layer.alpha_composite(piece, (wx-start, wy-world_top))
        settle = None
        if theme == "alliance" and left:
            # The upper cut's blade body ends above a transparent band and a thin strip:
            # seat the body on the rail and keep only what is joined to it.
            layer, drop, rail_cleared, detached = settle_on_rail(layer, rail-world_top)
            wy += drop
            settle = dict(vertical_settle_px=drop, rail_overlap_cleared_texels=rail_cleared,
                          detached_cleared_texels=detached)
        if theme == "horde":
            # The side jamb occludes the central boss. Only the cap wraps above the border.
            occlusion = (x1-start, y1-world_top, stop-start, split-world_top) if left else (0, y1-world_top, x2-start, split-world_top)
            layer.paste((0, 0, 0, 0), occlusion)
        positions[side] = dict(source_half="upper" if left else "lower",
                               transform=(("identity" if left else "rotate-180") if theme=="horde" else
                                          ("upper cut mirrored left-right" if left else "lower cut flipped top-bottom")),
                               world_xy=[wx, wy], native_half_size=list(piece.size), uniform_scale=scale,
                               scaled_alpha_bounds=list(bounds), mount_xy=[start,world_top],
                               cut_face="bottom", cut_face_y=rail, full_alpha30_height=alpha_measure(piece)["height"])
        if theme == "alliance":
            shipped = layer.getchannel("A").getbbox()
            positions[side].update(blade_start_world_x=wx+(piece.width-blade if left else blade), surround_outer_x=edge,
                                   tip_world_x=start+(shipped[0] if left else shipped[2]-1),
                                   under_frame_cleared_texels=cleared, **(settle or {}))
        if theme == "horde":
            upper, lower, end = bands[i]
            positions[side].update(band_top_y=wy+upper, band_bottom_y_exclusive=wy+lower,
                                   surround_top_y=y1, band_end_x=wx+end, surround_outer_x=edge)
        images[side] = layer
    proof.update(surround_outer_height=y2-y1, native_placements=positions,
                 straight_bottom_cut_faces=True, common_scale=scale)
    return images, proof


def register_mounts(theme, preset, pack, corners, proof):
    g = native.GEOM[preset]
    screen, split = g["screen"][0], g["surface_bounds"]["split"]
    registrations = []
    for side, canvas in corners.items():
        wx, wy = proof["native_placements"][side]["mount_xy"]
        span, height = canvas.size
        # Split at the official end-box boundary without resampling either tile.
        limit = min(native.LIMITS[preset], span)
        cut = 0 if side=="left" else span-limit
        end, padded = native.packed_ornament(theme,preset,"end_"+side,
                                             canvas.crop((cut,0,cut+limit,height)),
                                             [0 if side=="left" else -limit,wy-split])
        if any(e["anchor"] == end["anchor"] for e in pack["entries"]):
            pack["entries"] = [end if e["anchor"]==end["anchor"] else e for e in pack["entries"]]
        else:
            pack["entries"].append(end)
        pack["ornaments"][end["anchor"]] = padded
        if span > limit:
            start, stop = (limit, span) if side=="left" else (0, span-limit)
            filename = f"{preset}-proposal-join-{side}.png"
            join = canvas.crop((start,0,stop,height))
            pack["proposals"][filename] = join
            registrations.append(dict(file=filename,side=side,x=wx+start,y=wy,width=join.width,height=height))
    pack["record"]["proposals"] = registrations
    pack["record"]["native_ornament_placements"] = [
        dict(anchor=e["anchor"], position=list(native.product_position(e,g)), drawn=[e["width"],e["height"]])
        for e in pack["entries"]]
    pack["corners"] = corners
    pack["record"].update(weapon=proof, registration_name="mounted_weapons")
    return pack


def bare_corners(preset):
    g = native.GEOM[preset]
    x, y, _, _ = map(int, g["desired_surround_outer"])
    return {s:Image.new("RGBA",(x,g["surface_bounds"]["split"]-y)) for s in ("left","right")}


def pack_alliance(preset, chat):
    from alliance_band import NAVY_CROP, GLASS_ALPHA, body_end, ship_parts
    from shipped_ornament_samples import extension
    declaration=extension("alliance")
    g=native.GEOM[preset]
    t=declaration["surround"][preset]
    l,y,r,b=map(int,g["desired_surround_inner"])
    outer=[l-t,y-t,r+t,b+t]
    names=native.runtime.hud_parts.load_parts()["shipped"]["alliance"][preset]
    parts={name:native.baseline_image("alliance",preset,name,ALLIANCE_REVISION)
           for name in names if name not in declaration["parts"]}
    frame=redraw_frame(parts,preset)
    ship_parts(preset,parts,t,outer)
    frame.update(native_chat_alpha=GLASS_ALPHA,requested_chat_alpha=GLASS_ALPHA,
                 navy_crop=list(NAVY_CROP),glass_parts=list(declaration["parts"]),
                 thickness_px=t,surround_outer=outer,textInset=declaration["textInset"][preset])
    record=dict(preset=preset,source=ALLIANCE_BAND.relative_to(native.ROOT).as_posix(),
                source_sha256=hashlib.sha256(ALLIANCE_BAND.read_bytes()).hexdigest(),
                preserved_product_revision=ALLIANCE_REVISION,chat_frame=frame,
                method="Original casting and unmodified navy RGB cut into shipped Parts and Ornaments")
    pack=dict(parts=parts,entries=[],ornaments={},proposals={},redrawn_parts=(*FRAME_PARTS,*declaration["parts"]),
              record=record)
    swords,proof=mounted_weapon("alliance",preset,outer)
    rail,split=g["ribbon"][1],g["surface_bounds"]["split"]
    corners={}
    for side,sword in swords.items():
        x,y=proof["native_placements"][side]["mount_xy"]
        pack["proposals"][f"{preset}-round2-weapon-{side}.png"]=sword
        # Keep only the rail segment of the original casting outside the frame;
        # the slope above the rail is gone.
        span=outer[0] if side=="left" else g["screen"][0]-outer[2]
        casting=np.array(body_end(side,span,y,outer[1],rail,split))
        casting[:rail-y]=0
        body=Image.new("RGBA",sword.size)
        body.paste(Image.fromarray(casting),(0 if side=="left" else outer[2]-x,0))
        body.alpha_composite(sword)
        corners[side]=body
    return register_frame_pages(preset,register_mounts("alliance",preset,pack,corners,proof))


def pack_split_preset(theme,preset,chat):
    if theme=="horde":
        from horde_packing import pack_horde_preset
        return pack_horde_preset(preset,chat)
    if theme=="alliance":
        return pack_alliance(preset,chat)
    raise ValueError("unknown faction: "+theme)


def build_split_faction(theme,chat,**kwargs):
    return native.build_imagegen(theme,chat,pack_preset=pack_split_preset,source_record_name="round2-sources.json",**kwargs)
