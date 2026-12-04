"""Measure the native Undercity pools, overflow pillars and continuous chat rail."""
import io
import json
import sys

import numpy as np
from PIL import Image, ImageDraw

from native_redraw import HERE, ROOT, complete_layer, output_for
from native_redraw_verify import digest, main, old_bytes, rectangle


def green_water(pixels):
    red, green, blue, alpha = pixels.astype(int).transpose(2, 0, 1)
    return (green >= 72) & (green-red >= 17) & (green-blue >= 27) & (alpha >= 72)


def runs(mask):
    indices = np.flatnonzero(mask)
    return [s for s in np.split(indices, np.flatnonzero(np.diff(indices) != 1)+1) if len(s)]


def check_pools(checks, preset, geometry, layer, record):
    top = geometry["surface_bounds"]["top"]
    screen = geometry["screen"][0]
    seat = geometry["ribbon"][1]
    width = int(geometry["desired_surround_outer"][0])
    scale = geometry["screen"][1]/2160
    target = round(96*scale)
    # Probe each crown from the shore toward the dock. Wrist widths and water
    # levels come from final pixels in each window, including the separate join.
    windows = ([(.14,.32),(.37,.56),(.68,.93)] if preset == "fhd"
               else [(.085,.233),(.30,.46),(.54,.666),(.729,.90)])
    masks = {}
    for side, x0 in (("left", 0), ("right", screen-width)):
        exterior = rectangle(layer, (x0, top, x0+width, seat), top)
        yy, xx = np.nonzero(exterior[:, :, 3] >= 72)
        if not len(xx):
            checks.add(f"{preset}-pool-{side}", False, {"visible_pixels": 0}, "visible native pool")
            continue
        box = [x0+int(xx.min()), top+int(yy.min()), x0+int(xx.max())+1, seat]
        masks[side] = exterior[:, :, 3] >= 96
        pixels = exterior if side == "left" else exterior[:, ::-1]
        wet = green_water(pixels)
        red, green, blue, alpha = pixels.astype(int).transpose(2, 0, 1)
        skin = (alpha >= 140) & (abs(red-green) < 34) & (abs(blue-green) < 42) & (red >= 32)
        peaks = []
        windows=record["waterworks"]["backplates"][side]["hand_windows"]
        for lo, hi in np.rint(np.asarray(windows)*width).astype(int):
            ys, xs = np.nonzero(skin[:, lo:hi])
            floor = len(wet)-round(target*.35)
            water_rows = np.nonzero(wet[floor:, lo:hi])[0]
            if not len(ys) or not len(water_rows):
                continue
            y = int(ys.min())
            tips = xs[ys == y]
            x = int(tips[len(tips)//2]+lo)
            water = floor+int(np.median(water_rows))
            height = water-y
            thickness = [max((len(run) for run in runs(alpha[row,lo:hi] >= 140)), default=0)
                         for row in range(y+round(.4*height), y+round(.72*height))]
            if thickness:
                peaks.append((x, y, water, height, int(np.median(thickness))))

        separate = []
        for (x1, y1, w1, _, _), (x2, y2, w2, _, _) in zip(peaks, peaks[1:]):
            cut = min(w1, w2, max(y1,y2)+max(2,round(target*.05)))
            if cut <= max(y1,y2):
                separate.append(False)
                continue
            silhouette = Image.fromarray((alpha[:cut] >= 96).astype("uint8"))
            ImageDraw.floodfill(silhouette, (x1, y1), 2)
            separate.append(silhouette.getpixel((x2,y2)) == 1)
        heights = [pk[3] for pk in peaks]
        widths = [pk[4] for pk in peaks]
        run = runs(alpha[:, -1] >= 230)
        rim = len(run[0]) if len(run) == 1 else 0
        outer_rim = int(np.count_nonzero(alpha[:, max(1,round(.055*width))] >= 230))
        bottom_columns = np.flatnonzero((alpha[-max(2,round(10*scale)):] >= 230).any(axis=0))
        dock_gap = width-1-int(bottom_columns[-1]) if len(bottom_columns) else width
        drips = int(wet[:len(wet)-round(.45*target)].sum())
        wet_rows = int(np.count_nonzero(wet.sum(axis=1) >= .20*width))
        registered = record["waterworks"]["shoulder_boxes"][side]
        valid_hands = (len(peaks) == len(windows) and all(separate) and
                       90*scale-1 <= max(heights) <= 100*scale+1 and 32*scale <= min(heights) <= 49*scale and
                       min(np.diff(heights)) >= max(2,round(5*scale)) and max(widths) >= 14*scale)
        aligned = (abs(box[1]-registered[1]) <= 3 and box[2]-box[0] >= width*.96 and dock_gap == 0
                   and len(run) == 1 and run[0][-1] == len(alpha)-1
                   and round(24*scale)-1 <= rim <= round(30*scale)+1 and outer_rim < rim*.55)
        if preset=="uhd":
            checks.add(f"{preset}-third-hand-and-water-{side}",len(widths)>=3 and widths[2]>=14 and 20<=wet_rows<=24,
                       dict(third_hand_median_width=widths[2] if len(widths)>2 else None,water_core_rows=wet_rows),
                       "third reaching hand at least 14 native pixels wide, water core 22 ± 2 rows")
        world = lambda x: x0+x if side == "left" else screen-1-x
        checks.add(f"{preset}-pool-{side}",
                   valid_hands and aligned and wet_rows >= 2 and wet.any(axis=0).sum() >= width*.6 and drips > 0,
                   dict(measured_box=box, registered_box=registered, dock_x=world(width-1),
                        gap_to_surround_px=dock_gap, dock_rim_height_px=rim, outer_toe_height_px=outer_rim,
                        hand_tips_world_xy=[[world(x),top+y] for x,y,_,_,_ in peaks],
                        local_waterline_y=[top+pk[2] for pk in peaks], hand_heights_px=heights,
                        median_solid_hand_widths_px=widths, separate_hand_crowns=separate,
                        green_water_columns=int(wet.any(axis=0).sum()), water_core_rows=wet_rows, high_green_drip_texels=drips),
                   "distinct, thick reaching hands measured to local green water, graded heights, low outer toe and a continuous stone docking face against the frame")
    if len(masks) == 2:
        left, right = masks["left"], masks["right"][:, ::-1]
        h, w = max(left.shape[0],right.shape[0]), max(left.shape[1],right.shape[1])
        a, b = np.zeros((h,w), bool), np.zeros((h,w), bool)
        a[-len(left):,-left.shape[1]:], b[-len(right):,-right.shape[1]:] = left, right
        different = int(np.count_nonzero(a ^ b))
        union = int(np.count_nonzero(a | b))
        checks.add(preset+"-independent-hands", different >= .03*union and min(left.shape[1],right.shape[1]) >= .85*w,
                   dict(mirror_different_silhouette_pixels=different, silhouette_union_pixels=union),
                   "comparable pool spans with visibly distinct hand outlines after reflection")


def check_pillars(checks, preset, geometry, layer):
    border = geometry["border"]
    top = geometry["surface_bounds"]["top"]
    split = geometry["surface_bounds"]["split"]
    left, upper, right, bottom = map(int, geometry["desired_surround_outer"])
    posts = {f"divider{i}": [x-border-1, split+border, x+border+1, geometry["status"][1]-border]
             for i, x in enumerate(geometry["joints"], 1)}
    posts.update(surround_left=[left,upper,left+border,bottom-border],
                 surround_right=[right-border,upper,right,bottom-border])
    for name, box in posts.items():
        wet = green_water(rectangle(layer, box, top))
        height, width = wet.shape
        strands = wet[:, 0].astype(int) + ((~wet[:, :-1]) & wet[:, 1:]).sum(axis=1)
        fifths = [float(part.mean()) for part in np.array_split(wet, 5)]
        active = np.flatnonzero(wet.any(axis=1))
        widths = [len(group) for row in wet[round(.12*height):round(.70*height)] for group in runs(row)]
        histogram = {str(k): widths.count(k) for k in sorted(set(widths))}
        if preset == "uhd":
            checks.add(f"{preset}-stream-widths-{name}",
                       all(k in widths for k in (2,4,6)),
                       dict(width_px_occurrences=histogram, excluded="cap and bottom 30 percent"),
                       "separate green runs of 2, 4 and 6 pixels occur on the post face")
        # Outside the stone, the alpha-frozen HUD must not acquire liquid.
        spill = 0
        for x in (box[0]-1, box[2]):
            spill += int(green_water(rectangle(layer, (x,box[1],x+1,box[3]), top)).sum())
        ok = (len(active) > 0 and active[0] < border and active[-1] >= height*.55
              and (strands >= 2).sum() >= max(2, height//20) and (width < 8 or strands.max() >= 3)
              and fifths[-1] < .65*fifths[0] and spill == 0)
        checks.add(f"{preset}-overflow-{name}", ok,
                   dict(world_box=box, max_separate_strands=int(strands.max()), rows_with_multiple_strands=int((strands>=2).sum()),
                        first_wet_row=int(active[0]) if len(active) else None, last_wet_row=int(active[-1]) if len(active) else None,
                        water_fraction_top_to_bottom=fifths, adjacent_green_pixels=spill),
                   "water at the stone cap branches down the face, narrows towards the foot and stays within the post")


def rail_signal(pixels, first_y, probes):
    rgb = pixels[:, :, :3].astype(float)
    light = rgb @ [.2126, .7152, .0722]
    # Median by world x mod 64 captures repeated dots and their harmonics. The
    # Fourier amplitude of the mean by phase measures the 64 px wave itself.
    cycles = light.reshape(len(light), -1, 64)
    phases = np.median(cycles, axis=1)
    fundamental = 2*np.abs(np.fft.rfft(cycles.mean(axis=1), axis=1)[:, 1])/64
    signal = dict(phase64_luma_span=np.ptp(phases, axis=1).round(6).tolist(),
                  fundamental64_luma_amplitude=fundamental.round(6).tolist(),
                  row_luma_std=light.std(axis=1).round(6).tolist(),
                  row_max_rgb_std=rgb.std(axis=1).max(axis=1).round(6).tolist(),
                  row_max_rgb_span=np.ptp(rgb, axis=1).max(axis=1).astype(int).tolist())
    if probes:
        signal["reported_dots"] = []
        for y, x in probes:
            row = y-first_y
            residual = phases[row, x]-np.median(light[row])
            signal["reported_dots"].append(dict(world_y=y, world_x_mod64=x,
                                                phase_minus_row_median_luma=round(float(residual), 6)))
    return signal


def check_rails(checks, preset, geometry, layer, fingerprints):
    folder = output_for("undead")
    bottom = int(geometry["desired_surround_outer"][3])
    border = geometry["border"]
    split, top = geometry["surface_bounds"]["split"], geometry["surface_bounds"]["top"]
    first_y, end_y = bottom-border-8, split+border+8
    current = rectangle(layer, (0, first_y, layer.width, end_y), top)
    before_path = folder/f"{preset}-rails-0256-1x.png"
    proof_path = folder/f"{preset}-rails-1x.png"
    for path in (before_path, proof_path):
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
    with Image.open(before_path) as reference, Image.open(proof_path) as pair:
        before = np.array(reference.convert("RGBA"))
        proof = np.asarray(pair.convert("RGBA"))
    if before.shape != current.shape:
        raise ValueError(f"{preset}: 02:56 reference is not the full-width native rail crop")
    proof_matches = (len(proof) == 2*len(current)+4 and np.array_equal(proof[:len(current)], before)
                     and np.array_equal(proof[len(current)+4:], current))
    left, _, right, _ = map(int, geometry["desired_surround_inner"])
    unchanged = np.ones(layer.width, bool)
    unchanged[:border] = unchanged[-border:] = False
    for centre in geometry["joints"]:
        unchanged[centre-border-1:centre+border+1] = False
    # The eight context rows now contain authored pools and pillars. Check
    # exact historical pixels in the button opening and unchanged panel fills.
    from undead_backplates import glass_rgb
    rows,cols=np.indices((8,layer.width))
    expected=before[-8:].copy()
    glass=expected[:,:,3]==92
    expected[glass,:3]=glass_rgb(preset,cols[glass]-geometry["part_sizes"]["cap"],rows[glass])
    context_matches=(np.array_equal(before[:8,left:right],current[:8,left:right]) and
                     np.array_equal(expected[:,unchanged],current[-8:,unchanged]))
    checks.add(preset+"-native-rail-comparison", proof_matches and context_matches,
               dict(world_box=[0, first_y, layer.width, end_y], before_0256=before_path.name, comparison=proof_path.name,
                    unscaled_pair_matches=proof_matches, adjacent_context_matches=context_matches),
               "02:56 above the current Lua composite, separated by four pixels, with eight context rows on each side")

    for name, y0, y1 in (("straight-surround-bottom", bottom-border, bottom), ("chat-top-64px-repeat", bottom, split+border)):
        surround = name == "straight-surround-bottom"
        probes = [(860, 34), (861, 31)] if preset == "fhd" and not surround else []
        earlier, later = before[y0-first_y:y1-first_y], current[y0-first_y:y1-first_y]
        old = rail_signal(earlier, y0, probes)
        new = rail_signal(later, y0, probes)
        luma = [.2126, .7152, .0722]
        median_shift = np.abs(np.median(earlier[:, :, :3] @ luma, axis=1)
                              - np.median(later[:, :, :3] @ luma, axis=1)).max()
        alpha_min = int(later[:, :, 3].min())
        span_limit = 4 if surround else 2
        ok = (alpha_min == 255 and median_shift <= 1 and max(new["row_max_rgb_span"]) <= 4
              and max(new["phase64_luma_span"]) <= span_limit and max(new["fundamental64_luma_amplitude"]) <= .5)
        limits = dict(method="Luma uses 0.2126R + 0.7152G + 0.0722B. Each row records the span of its 64 phase "
                             "medians and the Fourier peak amplitude at 1/64 cycles per pixel.",
                      phase64_luma_span_max=span_limit, fundamental64_luma_amplitude_max=.5, row_rgb_span_max=4,
                      max_row_median_luma_change=1, alpha_min=255)
        if surround:
            ok = ok and min(new["row_luma_std"]) > 0 and max(new["row_max_rgb_std"]) <= 4
            limits.update(row_luma_std_must_be_positive=True, row_max_rgb_std=4)
        checks.add(preset+"-"+name, ok,
                   dict(world_box=[0, y0, layer.width, y1], first_world_y=y0, cycles_per_row=layer.width//64,
                        before_0256=old, after=new, max_row_median_luma_change=float(median_shift), alpha_min=alpha_min),
                   limits)


def check_samples(checks, preset, g, folder, fingerprints, boxes):
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    width, height = g["screen"]
    left, upper, right, _ = map(int, g["desired_surround_outer"])
    b, centre = g["border"], g["joints"][0]
    crops = {"corner-left-1x": (0, max(top,min(upper-2*b,boxes["left"][1]-b))-top, left+12*b, split+6*b-top),
             "corner-right-1x": (right-12*b, max(top,min(upper-2*b,boxes["right"][1]-b))-top, width, split+6*b-top),
             "divider-1x": (centre-7*b, g["ribbon"][1]-top, centre+7*b, g["status"][3]-top)}
    scene_path = folder/f"{preset}-gameplay-sample.png"
    fingerprints[scene_path.relative_to(ROOT).as_posix()] = digest(scene_path.read_bytes())
    with Image.open(scene_path) as scene:
        checks.add(preset+"-native-gameplay-sample", scene.size == (width, height-top), list(scene.size), [width,height-top])
        for name, box in crops.items():
            path = folder/f"{preset}-{name}.png"
            fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
            with Image.open(path) as zoom:
                identical = np.array_equal(np.asarray(zoom), np.asarray(scene.crop(box)))
                checks.add(f"{preset}-{name}", identical, dict(box_in_sample=box, size=list(zoom.size)),
                           "pixel-identical 1:1 crop of the same native gameplay simulation")


def check_review_paint(checks, preset, g, folder, fingerprints, prompts, record):
    from scipy import ndimage
    from shipped_ornament_samples import load_rgba, manifest, scene
    from undead_streams import ART, fhd_shoulder, divider_face, source_cells
    from native_redraw import runtime

    app = runtime.APPEARANCE
    review = prompts["review_220x"]
    registered = record["review_220x"]
    actual, base, ring, under, over, _ = scene("undead", preset)
    product = base.copy()
    for plane in (under, ring, over):
        product.alpha_composite(plane)
    top, split = (g["surface_bounds"][k] for k in ("top","split"))
    b = g["border"]
    with Image.open(folder/f"{preset}-gameplay-sample.png") as saved:
        checks.add(preset+"-live-pixel-comparison",saved.tobytes()==actual.tobytes(),
                   dict(native_size=list(actual.size),sha256=digest(actual.tobytes())),
                   "same scene from all visible current Lua Parts and Ornaments on the registered gameplay capture")
    with Image.open(folder/f"{preset}-native-paint.png") as saved:
        checks.add(preset+"-shipped-layer",saved.tobytes()==product.tobytes(),digest(product.tobytes()),
                   "saved transparent art equals the actual game placements")
    entries = {e["anchor"]: e for e in manifest("undead",preset)}
    cells, original = source_cells(preset+"-dividers")
    fingerprints[(ART/original["paint"]).relative_to(ROOT).as_posix()] = original["sha256"]
    info = []
    names = []
    strips = []
    joint = load_rgba(app / "Themes/undead/Parts" / preset / "deck_joint.tga")
    joint_hash = digest((app / "Themes/undead/Parts" / preset / "deck_joint.tga").read_bytes())
    checks.add(preset+"-preserved-shared-shaft",joint_hash==prompts["review_232x"]["shared_shaft_sha256"][preset],
               joint_hash,"the complete shared pillar equals the approved pre-review TGA")
    joint_width = g["part_sizes"]["joint"]
    shaft = np.asarray(joint)[3*b:g["status"][1]-split-b]
    wear_green = float(np.percentile(shaft[:,:,1][green_water(shaft)],95))
    for i, (x, cell) in enumerate(zip(g["joints"], cells),1):
        key = f"divider{i}_top"
        row = entries[key]
        path = app/row["file"]
        names.append(path.name)
        w,h = row["width"],row["height"]
        pixels = np.asarray(load_rgba(path))
        face = pixels[b:h,:w]
        calibrated, outlet_height = divider_face(cell,i,w,h,b,joint,joint_width)
        native = np.asarray(calibrated)
        exact = np.array_equal(face[:,:,:3],native)
        pad = (joint_width-w)//2
        boundary = actual.crop((x-w//2,split+h-1-top,x-w//2+w,split+h+1-top))
        underlying = np.asarray(joint.crop((pad,h,pad+w,h+1)).convert("RGB"))
        seam = int(np.any(np.asarray(boundary)!=underlying,axis=2).sum())
        visible=product.crop((x-w//2,split+b-top,x-w//2+w,split+h+1-top))
        liquid=green_water(np.asarray(visible))
        labels,_=ndimage.label(liquid,structure=np.ones((3,3)))
        mouths=runs(liquid[-1])
        connected=[bool(set(labels[0]) & (set(labels[-1,run])-{0})) for run in mouths]
        checks.add(f"{preset}-{key}-shaft-seam",seam==0 and len(mouths)>=2 and all(connected),
                   dict(compared_pixel_rows=2,differing_pixels=seam,
                        native_x_runs=[[int(run[0]),int(run[-1])+1] for run in mouths],
                        continuous_from_top_lip=connected,world_boundary_y=split+h),
                   "identical native colour and width at the join; every exposed shaft stream connects back to liquid at the lip")
        retained = digest(pixels[:,:,3].tobytes())==review["preserved_alpha"][row["file"].split("Themes/undead/")[1]]
        wet = green_water(face[:outlet_height])
        ys,xs = np.where(wet)
        if not len(xs):
            raise ValueError(f"Missing visible water on {path}")
        start = int(ys.min())
        bright = float(np.percentile(face[:outlet_height,:,1][wet],90))
        length = int(ys.max()-start+1)
        centre = int(np.argmax(face[:max(2,(h-b)//4),:,1].mean(axis=0)))
        local = (x-w//2,split+b-top,x-w//2+w,split+h-top)
        exposed = np.array_equal(np.asarray(actual.crop(local)),face[:,:,:3])
        info.append(dict(anchor=key,file=path.name,median_x=centre,first_wet_row=start,
                         stream_extent_px=length,wet_rows=int(wet.any(axis=1).sum()),face_width=w,face_height=outlet_height,
                         different_from_source_rgb_px=int(np.any(face[:,:,:3]!=native,axis=2).sum()),
                         alpha_retained=retained,visible_in_gameplay=exposed,outlet_green_p90=round(bright,1),
                         shaft_green_p95=round(wear_green,1)))
        checks.add(f"{preset}-{key}-source-registration", exact and retained and exposed
                   and registered["dividers"][key]["file"]==row["file"] and path.name==key+".tga",
                   info[-1],"distinct native source painting, frozen alpha and an unobstructed registered divider head")
        box = (x-7*b,g["ribbon"][1]-top,x+7*b,g["status"][3]-top)
        zoom = folder/f"{preset}-divider{i}-1x.png"
        with Image.open(zoom) as saved:
            checks.add(f"{preset}-{key}-full-zoom",saved.tobytes()==actual.crop(box).tobytes(),
                       dict(box=list(box),size=list(saved.size)),"native full-height crop of this particular divider")
        strips.append(actual.crop((x-2*b-1,split-top,x+2*b+1,split-top+5*b)))
    med = [r["median_x"] for r in info]
    lengths = [r["stream_extent_px"] for r in info]
    distinct = (len(set(names))==4 and len(set(med))==4 and len(set(lengths))>=3
                and med[0]<med[1]<med[3]<med[2]
                and all(r["first_wet_row"]==0 for r in info))
    checks.add(preset+"-four-different-watercourses", distinct,info,
               "four independent file names, wet positions and outlet-to-terminal lengths on the actual product")
    checks.add(preset+"-outlets-visible-over-shared-stone",all(r["outlet_green_p90"]-wear_green>=50 for r in info),
               dict(shaft_green_p95=round(wear_green,1),outlets_green_p90=[r["outlet_green_p90"] for r in info]),
               "each independent outflow remains substantially brighter than the shared wet shaft below")
    with Image.open(folder/f"{preset}-divider-streams-1x.png") as sheet:
        checks.add(preset+"-four-outlet-contact-sheet",
                   np.array_equal(np.asarray(sheet),np.concatenate([np.asarray(p) for p in strips],axis=1)),
                   dict(size=list(sheet.size)),"the four adjacent native crops at unchanged scale")
    right=int(g["desired_surround_outer"][2])
    shoulder=np.asarray(product)[:,right:]
    # Three independent vertical windows between hands, above each receiving pool.
    if preset=="fhd":
        shoulder=shoulder[g["ribbon"][1]-top-60:]
    windows={"fhd":[(5,29,14,48),(16,36,23,48),(27,40,35,50)],
             "qhd":[(11,84,21,109),(57,90,66,110),(112,100,124,113)],
             "uhd":[(21,120,32,150),(79,125,91,157),(181,145,195,156)]}
    water=green_water(shoulder)
    verified=[]
    for left,y,right_edge,end in windows[preset]:
        spot=water[y:end,left:right_edge]
        labels,_=ndimage.label(spot,np.ones((3,3)))
        spanning=(set(labels[0])&set(labels[-1]))-{0}
        verified.append(dict(local_box=[left,y,right_edge,end],rows=end-y,
                             continuous=bool(spanning),green_texels=int(spot.sum())))
    checks.add(preset+"-visible-right-bank-streams",all(r["continuous"] for r in verified),
               dict(visible_count=sum(r["continuous"] for r in verified),measured=verified),
               "three horizontally separated painted falls remain connected down the visible bank in the final native composite")
    if preset != "fhd":
        evidence = {key:digest((app/"Themes/undead"/key).read_bytes())==value
                    for key,value in review["preserved_large_shoulders"].items() if "/"+preset+"/" in key and "left" in key}
        checks.add(preset+"-retained-left-shoulder",len(evidence)==3 and all(evidence.values()),evidence,
                   "the left shoulder, cap and join remain byte-identical to the approved shoulder")
        return

    masks = []
    for side in ("left","right"):
        sprite, source = fhd_shoulder(side)
        fingerprints[(ART/source["paint"]).relative_to(ROOT).as_posix()] = source["sha256"]
        x0,y0,x1,y1 = registered["shoulders"][side]["world_box"]
        crop = product.crop((x0,y0-top,x1,y1-top))
        a = np.asarray(crop)
        # Fully transparent product pixels have no visible RGB. All premultiplied colour and alpha must agree.
        exact = np.array_equal(np.asarray(crop.convert("RGBa")), np.asarray(sprite.convert("RGBa")))
        outside = product.crop((x0,0,x1,y0-top)).getchannel("A").getbbox()
        land = review["fhd_landmarks"][side]
        wet = green_water(a)
        r,green,blue,alpha = a.astype(int).transpose(2,0,1)
        skin = (alpha>=115)&(np.abs(r-green)<35)&(np.abs(blue-green)<42)&(green>=31)
        crowns = []
        labels, _ = ndimage.label(alpha[:36]>=128, structure=np.ones((3,3)))
        for left,right,upper,lower in land["hands"]:
            sample = skin[upper:lower,left:right]
            ys,xs = np.where(sample)
            tip = upper+int(ys.min())
            segment = labels[upper:min(lower,36),left:right]
            counts = np.bincount(segment.ravel())
            label = int(np.argmax(counts[1:])+1)
            widths = [max((len(run) for run in runs(line)),default=0) for line in sample]
            crowns.append(dict(window=[left,right,upper,lower],tip_row=tip,connected_crown=label,
                               tip_to_pool_px=int(a.shape[0]*.89)-tip,
                               widest_skin_row=int(max(widths)),visible_skin_px=len(xs)))
        flows = []
        for left,right,upper,lower in land["streams"]:
            water = wet[upper:lower,left:right]
            widths = [max((len(run) for run in runs(line)),default=0) for line in water]
            flows.append(dict(window=[left,right,upper,lower],rows_at_least_2px=sum(v>=2 for v in widths),
                              median_width=int(np.median(widths)),peak_width=max(widths)))
        dry = (alpha>=128)&(blue>=green+2)&(blue>=r-5)&(green>=27)
        edges = [int(np.where(dry[:,x])[0].min()) for x in land["rim_columns"]]
        skull = np.asarray(crop.crop(tuple(land["skull"])))[:,:,:3].astype(float) @ [.2126,.7152,.0722]
        dock_column = -1 if side=="left" else 0
        dock = max((len(run) for run in runs(alpha[:,dock_column]>=230)),default=0)
        visible = (outside is None and exact and sprite.width==55 and len(set(c["connected_crown"] for c in crowns))==2
                   and abs(crowns[0]["tip_row"]-crowns[1]["tip_row"])>=10
                   and all(c["widest_skin_row"]>=4 and c["visible_skin_px"]>35 for c in crowns)
                   and all(f["median_width"]>=3 and f["rows_at_least_2px"]>=6 for f in flows)
                   and ((edges[0]>edges[1]>edges[2]) if side=="left" else (edges[0]<edges[1]<edges[2]))
                   and max(edges)-min(edges)>=22 and float(np.ptp(skull))>65 and dock>=b)
        checks.add("fhd-two-hands-and-falls-"+side,visible,
                   dict(world_box=[x0,y0,x1,y1],exact_source_at_dock=exact,hand_crowns=crowns,
                        streams=flows,backplate_edge_xy=list(map(list,zip(land["rim_columns"],edges))),
                        skull_luma_span=round(float(np.ptp(skull)),1),opaque_dock_run=dock),
                   "two separate reaching hands, sloped stone outline, two thick falls, a skull and a flush docking face at 55px")
        masks.append(np.asarray(product.crop((x0,0,x1,y1-top)).getchannel("A"))>=128)
    mirror_difference = int(np.count_nonzero(masks[0]!=masks[1][:,::-1]))
    checks.add("fhd-independent-native-shoulders",mirror_difference>140,
               dict(mirror_different_silhouette_pixels=mirror_difference),
               "two independently painted gestures and plate outlines at the same displayed scale")


def check_undead(checks, geometry, fingerprints):
    manifest = json.loads((HERE/"ornaments.json").read_text(encoding="utf8"))["themes"]["undead"]
    folder = output_for("undead")
    art = HERE/"artwork/race-redraw/undead"
    prompt_file = art/"prompt-set.json"
    registration = folder/"native-sources.json"
    for path in (prompt_file, registration):
        fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
    prompts = json.loads(prompt_file.read_text(encoding="utf8"))
    designs = prompts[prompts["current_art"]]["presets"]
    records = {r["preset"]: r for r in json.loads(registration.read_text(encoding="utf8"))}
    all_sources = []
    for preset, g in geometry.items():
        _, layer = complete_layer("undead", preset, manifest[preset], folder)
        source_fields = set()
        design = designs[preset]
        paintings = {p["paint"]: p for p in [design, *design["shoulder_paint"]]}
        for source in records[preset]["waterworks"]["sources"]:
            path = art/source["file"]
            painting = paintings[path.name]
            actual = digest(path.read_bytes())
            fingerprints[path.relative_to(ROOT).as_posix()] = actual
            all_sources.append(actual)
            source_fields.update(source["cells"])
            matches = actual == painting["sha256"] == source["sha256"] and painting["cells"] == source["cells"]
            checks.add(f"{preset}-source-{path.stem}", matches and f"-{preset}-" in path.name,
                       dict(file=path.name, sha256=actual, cells=source["cells"]), "registered original for this resolution")
        checks.add(preset+"-authored-islands", source_fields == {"left","right","divider","surround"},
                   sorted(source_fields), ["divider","left","right","surround"])
        from ornament_page_checks import audit
        import native_redraw_verify as native
        audit(checks,"undead",preset,g,native.APPEARANCE,folder,manifest[preset])
        check_review_paint(checks, preset, g, folder, fingerprints, prompts, records[preset])
        if preset != "fhd":
            fronts=Image.new("RGBA",layer.size)
            seat=g["ribbon"][1]-g["surface_bounds"]["top"]
            for side,x in (("left",0),("right",int(g["desired_surround_outer"][2]))):
                with Image.open(folder/f"{preset}-pool-front-{side}.png") as source:
                    front=source.convert("RGBA")
                with Image.open(folder/f"{preset}-backplate-{side}.png") as source:
                    bank=source.convert("RGBA")
                fronts.alpha_composite(front,(x,0))
                combined=Image.alpha_composite(bank,front)
                diff=int(np.any(np.array(layer)[:seat,x:x+bank.width]!=np.asarray(combined)[:seat],axis=2).sum())
                record=prompts["R324"]["presets"][preset]
                reg=record["registration"][side]
                wet=green_water(np.asarray(bank))
                occluded=np.asarray(front)[:,:,3]
                outlets=[]
                for cx in reg["outlet_native_x"]:
                    band=max(2,round(4*g["screen"][1]/2160))
                    a,b=max(0,cx-band),min(bank.width,cx+band+1)
                    visible=wet[:,a:b] & (occluded[:,a:b]<128)
                    sampled=np.nonzero(visible)[0]
                    outlets.append(dict(x=x+cx,wet_pixels=int(visible.sum()),visible_rows=len(np.unique(sampled)),
                                        width_px_by_row=sorted({len(run) for row in visible for run in runs(row)})))
                skull=records[preset]["waterworks"]["backplates"][side]["skull_box"]
                skull_pixels=np.asarray(front.crop(tuple(skull)))[:,:,:3].astype(int)
                sha=digest((art/record["paint"]).read_bytes())
                fingerprints[(art/record["paint"]).relative_to(ROOT).as_posix()]=sha
                checks.add(f"{preset}-bank-{side}",sha==record["sha256"] and diff==0 and len(outlets)==reg["streams"]
                           and all(o["visible_rows"]>=max(2,round(5*g["screen"][1]/2160)) for o in outlets),
                           dict(visible_streams=outlets,shipped_rgba_differences=diff,source_sha256=sha,skull_box=skull,
                                skull_channel_range=np.ptp(skull_pixels,axis=(0,1)).tolist()),
                           "painted bank behind the hand-and-skull foreground, distinct streams visible in the delivered composite")
            check_pools(checks, preset, g, fronts, records[preset])
        check_pillars(checks, preset, g, layer)
        check_rails(checks, preset, g, layer, fingerprints)
        check_samples(checks, preset, g, folder, fingerprints, records[preset]["waterworks"]["shoulder_boxes"])
    checks.add("distinct-native-paintings", len(all_sources) == len(set(all_sources)),
               dict(files=len(all_sources), distinct_sha256=len(set(all_sources))), "all original sheets are distinct")

    # Compare the approved masks again, including all of the status rows, and
    # the original feet. The free ornament contours now follow the painted hands.
    revision = "910f4e87"
    differences = {}
    for name in fingerprints:
        path = ROOT/name
        if path.suffix == ".tga" and (path.stem.startswith(("deck_", "surround_"))
                                       or path.stem in ("band_fill", "rivet") or path.stem.endswith("_foot")):
            with Image.open(path) as current, Image.open(io.BytesIO(old_bytes(path, revision))) as previous:
                actual = np.asarray(current.getchannel("A"))
                original = np.asarray(previous.getchannel("A"))
                differences[name] = int(np.count_nonzero(actual != original)) if actual.shape == original.shape else None
    checks.add("undead-reviewed-fixed-alpha", bool(differences) and all(n == 0 for n in differences.values()),
               dict(revision=revision, images_compared=len(differences), changed_alpha_pixels=differences),
               "reviewed deck, surround, rivet, band fill and divider feet keep their complete pixel alpha")


if __name__ == "__main__":
    sys.exit(main("undead", additional_checks=check_undead))
