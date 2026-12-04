"""Verify that the shipped shoulders are complementary halves of the registered anvil."""
import json

import numpy as np
from PIL import Image

import native_redraw as art
from dwarf_redraw import ART, OUT, RAIL_PAINT
from native_redraw_verify import digest, main
from ornament_page_checks import audit
from shipped_ornament_samples import load_rgba, manifest, scene


def check_rail_grain(checks, preset, g, piece, sample):
    b = g["border"]
    rail = g["ribbon"][1]
    start = rail - g["surface_bounds"]["top"]
    rows = slice(start, start+b)
    left, _, right, _ = map(int, g["desired_surround_outer"])
    sizes = g["part_sizes"]
    luma = [.2126, .7152, .0722]
    shown = sample[rows, :, :3] @ luma
    regions = {
        "native-bottom": piece("surround_edge_bottom")[:b, :sizes["edge"], :3] @ luma,
        "native-band": piece("band_fill")[rows, :sizes["fill"], :3] @ luma,
        "native-cap-left": piece("band_cap_left")[rows, :sizes["cap"], :3] @ luma,
        "native-cap-right": piece("band_cap_right")[rows, :sizes["cap"], :3] @ luma,
        "displayed-left-shoulder": shown[:, :left],
        "displayed-ring": shown[:, left:right],
        "displayed-right-shoulder": shown[:, right:],
        "displayed-full-width": shown,
    }
    for name, values in regions.items():
        sigma = values.std(axis=1)
        checks.add(f"{preset}-rail-grain-{name}", np.all((sigma >= 2) & (sigma <= 3.5)),
                   dict(width=values.shape[1], world_y_half_open=[rail, rail+b],
                        luminance_std_per_row=sigma.tolist()),
                   "2–3.5 luminance levels of variation in each active row")

    for side, x in (("left", left), ("right", right)):
        width = min(sizes["edge"], x, shown.shape[1]-x)
        before, after = shown[:, x-width:x], shown[:, x:x+width]
        sigmas = np.stack((before.std(axis=1), after.std(axis=1)))
        contrast_step = np.abs(sigmas[0] - sigmas[1]).max()
        tone_step = np.abs(before.mean(axis=1) - after.mean(axis=1)).max()
        checks.add(f"{preset}-rail-grain-junction-{side}",
                   np.all((sigmas >= 2) & (sigmas <= 3.5)) and contrast_step <= 1 and tone_step <= 1.5,
                   dict(world_x=x, window_px_each_side=width, world_y_half_open=[rail, rail+b],
                        left_row_std=sigmas[0].tolist(), right_row_std=sigmas[1].tolist(),
                        max_row_std_difference=float(contrast_step), max_row_mean_difference=float(tone_step)),
                   "native windows straddling the join have row std 2–3.5, std step ≤1 and mean step ≤1.5")


def check_forge(checks, geometry, fingerprints):
    registration = {r["preset"]:r for r in json.loads((OUT/"native-sources.json").read_bytes())}
    sampled = json.loads((OUT/"sample-sources.json").read_bytes())["presets"]
    sources = {}
    proportions = []
    grain_hash = digest(RAIL_PAINT.read_bytes())
    fingerprints[RAIL_PAINT.relative_to(art.ROOT).as_posix()] = grain_hash
    material = json.loads((ART/"prompt-set.json").read_bytes())["00-0x-materials"]
    checks.add("registered-rail-paint", material["source"] == RAIL_PAINT.name and material["sha256"] == grain_hash,
               grain_hash, "shipped rail's master matches the registered paint source")
    for preset,g in geometry.items():
        b = g["border"]
        top,rail = g["surface_bounds"]["top"],g["ribbon"][1]
        left,table,right,_ = map(int,g["desired_surround_outer"])
        record = registration[preset]
        cut_info = record["split_anvil"]
        p = ART/f"r336-{preset}-anvil.png"
        source = load_rgba(p)
        sources[preset] = digest(p.read_bytes())
        fingerprints[p.relative_to(art.ROOT).as_posix()] = sources[preset]
        expected = np.array(source.crop(tuple(cut_info["source_crop"])).resize(tuple(cut_info["native_size"]),Image.Resampling.LANCZOS))
        expected[expected[:,:,3]<6] = 0
        original = expected.copy()
        from dwarf_redraw import native_anvil
        expected = np.asarray(native_anvil(preset)[0])
        checks.add(preset+"-unchanged-anvil-silhouette",np.array_equal(expected[:,:,3],original[:,:,3]),
                   int(np.count_nonzero(expected[:,:,3]!=original[:,:,3])),"the source alpha survives the local fissure grade")

        scene_rgb,base,ring,lower,upper,plan = scene("dwarf",preset)
        shown = np.asarray(Image.alpha_composite(lower,upper))
        cut = cut_info["vertical_cut"]
        h,w = expected.shape[:2]
        native_sample = np.asarray(load_rgba(OUT/f"{preset}-gameplay-sample.png").convert("RGB"))
        checks.add(preset+"-shipped-sample",np.array_equal(native_sample,np.asarray(scene_rgb)),
                   dict(width=scene_rgb.width,height=scene_rgb.height,visible_lua_pages=len(plan["ornaments"])),
                   "recomposed from displayed Lua textures and the registered gameplay capture")
        for key,box in sampled[preset]["crops"].items():
            saved = load_rgba(OUT/f"{preset}-{key}.png").convert("RGB")
            checks.add(preset+"-"+key,np.array_equal(np.asarray(saved),np.asarray(scene_rgb.crop(tuple(box)))),
                       dict(actual_size=list(saved.size),box=box),"pixel-identical crop of native sample")
        proportions.append([w/h,cut/w])
        for side,x,width,half in (("left",0,left,expected[:,:cut]),("right",right,g["screen"][0]-right,expected[:,cut:])):
            outside = shown[:rail-top,x:x+width]
            wanted = np.zeros_like(outside)
            origin = width-cut if side=="left" else 0
            wanted[table-top:table-top+h,origin:origin+half.shape[1]] = half
            solid = outside[:,:,3]>=230
            finger = np.flatnonzero(solid[:,-1 if side=="left" else 0])
            body_y = finger+top
            visible = np.where(outside[:,:,3]>30)
            bare = int(visible[1].min()) if side=="left" else int(width-1-visible[1].max())
            delta = np.any(outside!=wanted,axis=2) & ((outside[:,:,3]!=0)|(wanted[:,:,3]!=0))
            sx = int(left if side=="left" else right-1)
            edge = np.asarray(ring)[table-top:table-top+b,sx,:3].astype(int)
            shoulder = outside[table-top:table-top+b,-1 if side=="left" else 0,:3].astype(int)
            junction = int(np.abs(edge-shoulder).max())
            checks.add(f"{preset}-{side}-anvil",not delta.any() and len(body_y)>=h-1
                       and body_y[0]==table and bare>0 and junction<=2,
                       dict(source_half="horn" if side=="left" else "heel with hardy hole",
                            world_affixed_column=left-1 if side=="left" else right,
                            top=table,first_opaque_y=int(body_y.min()),last_opaque_y=int(body_y.max()),
                            opaque_cut_rows=len(body_y),gap_px=int(table-body_y.min()),
                            exterior_pixel_differences=int(delta.sum()),top_joint_max_rgb_delta=junction,
                            bare_space_to_screen_edge=bare),
                       "each exterior above the rail equals exactly its half of one painting; level native face and zero-gap contact")
        audit(checks,"dwarf",preset,g,art.runtime.APPEARANCE,OUT,manifest("dwarf",preset))
        parts = art.runtime.APPEARANCE/f"Themes/dwarf/Parts/{preset}"
        def piece(name):
            return np.asarray(load_rgba(parts/(name+".tga"))).astype(int)
        def orange(p):
            r,gc,bc,a=np.moveaxis(p,2,0)
            return (a>=180)&(r>=85)&(r-gc>=27)&(gc-bc>=9)
        sides = [piece("surround_edge_"+side)[:64,:b] for side in ("left","right")]
        marks = [int(orange(side).sum()) for side in sides]
        checks.add(preset+"-iron-sides",np.array_equal(*sides) and marks==[0,0],
                   dict(orange_texels=marks,mirrored_or_different_texels=int(np.any(sides[0]!=sides[1],axis=2).sum())),
                   "identical cuts of black hammered iron on both jambs")
        checks.add(preset+"-pillar-runes",orange(piece("deck_joint")).sum()>=b,
                   int(orange(piece("deck_joint")).sum()),"forge-orange runes remain on the chat divider")
        for side,half in (("horn",expected[:,:cut]),("heel",expected[:,cut:])):
            count=int(orange(half.astype(int)).sum())
            checks.add(f"{preset}-{side}-embers",0<count<.07*np.count_nonzero(half[:,:,3]),
                       dict(visible_orange_texels=count),"small warm fissures on each native anvil half")
        check_rail_grain(checks, preset, g, piece, native_sample)
        checks.add(preset+"-original-matches-registration",record["shoulder_painting"]["sha256"]==sources[preset],
                   sources[preset],"current original painting matches its registered SHA-256")
    delta=np.ptp(proportions,axis=0)
    checks.add("consistent-native-pose",len(set(sources.values()))==3 and delta[0]<.025 and delta[1]<.012,
               dict(native_width_per_height_and_cut=proportions,source_sha256=sources),
               "three independent paintings with the same level angle and vertical cut ratio")
    return dict(native_anvil_paintings=sources)


if __name__ == "__main__":
    raise SystemExit(main("dwarf",additional_checks=check_forge))
