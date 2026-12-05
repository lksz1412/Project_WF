"""Measure the staged weapons, their source pixels and the foreground in each native sample."""
import argparse
import io
import json
from pathlib import Path
import sys

import numpy as np
from PIL import Image, ImageOps

import native_redraw_verify as native
from native_redraw import CAPTURE, capture, gameplay
from split_weapon_redraw import BLADE_START, KEPT_SCALE_PRESETS, PRE_R356, hammer_band
from ornament_page_checks import flat_blocks, runtime_entries
from shipped_ornament_samples import registered_layers

HERE = native.HERE
STAGE = HERE/"devil2-staging"
FOLDER = HERE/"faction-redraw/devil2"
DEVIL = "d4bcae92"
PREVIOUS = "cc2563a0"


def rgba(data):
    with Image.open(io.BytesIO(data)) as image:
        return image.convert("RGBA")


def assembled(g, entries, joins, image_data, join_data):
    top = g["surface_bounds"]["top"]
    result = Image.new("RGBA", (g["screen"][0], g["surface_bounds"]["split"]-top))
    for entry in entries:
        x, y = native.ornament_position(entry, g)
        im = rgba(image_data(entry["file"]))
        result.alpha_composite(im.crop((0, 0, entry["width"], entry["height"])), (x, y-top))
    for join in joins:
        result.alpha_composite(rgba(join_data(join["file"])), (join["x"], join["y"]-top))
    return result


def world_box(mask, top):
    y, x = np.nonzero(mask)
    return [int(x.min()), top+int(y.min()), int(x.max())+1, top+int(y.max())+1] if x.size else None


def examine_sword(checks, preset, g, entries, record, cut, expected, fingerprints, placed):
    width, height = g["screen"]
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    _, roof, outer, _ = map(int, g["desired_surround_outer"])
    seat, border = g["ribbon"][1], g["border"]
    path = HERE/"Codex/weapons"/cut["file"]
    source = rgba(path.read_bytes())
    flipped = ImageOps.flip(source)
    bounds = flipped.getchannel("A").getbbox()
    kept = preset in KEPT_SCALE_PRESETS
    if kept:
        # FHD keeps the scale recorded before R356; the sword's last column is the last screen column.
        before = json.loads(native.old_bytes(FOLDER/"weapon-registration.json", PRE_R356))
        scale = before["presets"][preset]["right"]["shalamayne"]["uniform_scale"]
        native_size = tuple(round(n*scale) for n in (bounds[2]-bounds[0], bounds[3]-bounds[1]))
        x = width-native_size[0]
    else:
        # The blade start sits on the outer surround edge and the whole 410-column blade fits
        # between that edge and the last screen column, at one uniform scale.
        scale = (width-outer) / (bounds[2]-BLADE_START)
        while True:
            native_size = tuple(round(n*scale) for n in (bounds[2]-bounds[0], bounds[3]-bounds[1]))
            x = outer-round((BLADE_START-bounds[0])*scale)
            if x+native_size[0] <= width:
                break
            scale -= 1e-4
    sword = flipped.crop(bounds).resize(native_size, Image.Resampling.LANCZOS)
    y = seat-sword.height
    # The frame hides everything left of its outer right edge, at every height.
    cleared = np.array(sword)
    under_frame = int(np.count_nonzero(cleared[:, :max(0, outer-x), 3]))
    cleared[:, :max(0, outer-x)] = 0
    sword = Image.fromarray(cleared)
    ref = Image.new("RGBA", expected.size)
    ref.paste(sword, (x,y-top))
    expected.alpha_composite(ref)
    alpha = np.asarray(ref.getchannel("A"))
    tip_box = world_box(alpha > 0, top)
    image_path = FOLDER/f"{preset}-shalamayne-right.png"
    mask_paths = [FOLDER/f"{preset}-{name}-mask-right.png" for name in ("shalamayne","weapon")]
    for item in (path, image_path, *mask_paths):
        fingerprints[item.relative_to(native.ROOT).as_posix()] = native.digest(item.read_bytes())
    exact_source = path.read_bytes() == native.old_bytes(path, PREVIOUS) and native.digest(path.read_bytes()) == cut["sha256"]
    with Image.open(image_path) as saved:
        true_colour = np.array_equal(np.asarray(saved.convert("RGBA")),np.asarray(sword))
    mask_delta = 0
    for item in mask_paths:
        with Image.open(item) as raw:
            mask_delta += int(np.count_nonzero(np.asarray(raw.convert("L")) != alpha))
    blade_x = x+round((BLADE_START-bounds[0])*scale)
    entry = next(e for e in entries if e["anchor"] == "end_right")
    ex, ey = native.ornament_position(entry, g)
    with Image.open(native.APPEARANCE/entry["file"]) as texture:
        stored = np.asarray(texture.convert("RGBA"))
        hilt = stored[y-ey:seat-ey,x-ex:outer-ex]
        above_roof_left = int(np.count_nonzero(stored[:max(0, roof-ey), :max(0, outer-ex), 3]))
    # Source-over transparent black also canonicalizes RGB where alpha is zero.
    original_hilt = np.asarray(Image.alpha_composite(Image.new("RGBA", sword.size), sword))[:, :outer-x]
    hilt_delta = int(np.any(hilt != original_hilt, axis=2).sum()) if hilt.shape == original_hilt.shape else -1
    footprint = np.zeros_like(alpha, dtype=bool)
    footprint[ey-top:ey-top+entry["height"],ex:ex+entry["width"]] = True
    clipped = int(np.count_nonzero(np.asarray(sword.getchannel("A")))-np.count_nonzero(alpha[footprint]))
    offscreen = max(0,x+sword.width-width)
    beyond = np.asarray(sword.getchannel("A"))[:,width-x:]
    viewport_loss = int(np.count_nonzero(beyond))
    props = dict(uniform_scale=scale, unclipped_tip_world_x=x+sword.width-1, clipped_width_px=offscreen,
                 offscreen_nonzero_texels=viewport_loss, lost_inside_viewport=clipped-viewport_loss,
                 scaled_size=list(native_size), source_alpha_bounds_after_flip=list(bounds), source_blade_start_x=BLADE_START,
                 world_tip_x=tip_box[2]-1, screen_last_x=width-1, blade_start_world_x=blade_x, surround_outer_x=outer,
                 cut_face_y=seat, world_bounds_xyxy=tip_box, ornament_box=[ex,ey,ex+entry["width"],ey+entry["height"]],
                 grip_inside_px=outer-x, retained_nonzero_grip_texels=int(np.count_nonzero(original_hilt[:,:,3])),
                 under_frame_cleared_texels=under_frame, shipped_texels_above_roof_left_of_edge=above_roof_left,
                 scale_rule="kept_pre_r356" if kept else "blade_start_at_outer_edge",
                 raw_grip_rgba_differences=hilt_delta, clipped_alpha_texels=clipped, saved_mask_differences=mask_delta,
                 native_layer_matches_cut=true_colour, outermost_tip_alpha=int(alpha[:,-1].max()))
    pose = (record["source"] == cut["file"] and record["sha256"] == cut["sha256"] and
            record["source_half"] == "lower" and record["transform"] == "flip-top-bottom" and
            record["uniform_scale"] == scale and record["world_xy"] == record["mount_xy"] == [x,y] and
            record["native_half_size"] == list(native_size) and record["cut_face_y"] == seat and
            record["source_blade_start_x"] == BLADE_START and record["blade_start_world_x"] == blade_x and
            record["tip_world_x"] == x+sword.width-1 and record["screen_last_x"] == width-1 and
            record["tucked_width"] == outer-x and record["clipped_width_px"] == offscreen and
            record["clipped_alpha_texels"] == viewport_loss and record["under_frame_cleared_texels"] == under_frame and
            record["scale_rule"] == props["scale_rule"] and record.get("scale_source_revision") == (PRE_R356 if kept else None) and
            entry.get("layer") == "below_surround_and_buttons")
    placed_ok = (x+sword.width == width and blade_x < outer) if kept else blade_x == outer
    checks.add(f"{preset}-right-shalamayne-{'kept-pre-r356-scale' if kept else 'blade-start'}",
               pose and placed_ok and exact_source and true_colour and hilt_delta == mask_delta == 0 and clipped == viewport_loss and
               offscreen == viewport_loss == above_roof_left == 0 and tip_box[2:] == [width,seat] and
               ex <= x < outer and ex+entry["width"] == width, props,
               ("scale recorded at "+PRE_R356+", sword tip on the last screen column, blade start under the frame"
                if kept else "uniform scale with the blade start on the outer surround edge, the whole blade on screen")
               +"; nothing drawn left of the surround's outer right edge at any height")

    scene_path = FOLDER/f"{preset}-gameplay-sample.png"
    zoom_path = FOLDER/f"{preset}-corner-right-1x.png"
    for item in (scene_path, zoom_path):
        fingerprints[item.relative_to(native.ROOT).as_posix()] = native.digest(item.read_bytes())
    with Image.open(scene_path) as raw:
        sample = raw.convert("RGB")
    # The approved sample has pristine button cells and a foreground frame.
    # Compare the delivered PNG, including its right-hand frame, to those bytes.
    clean = np.asarray(rgba(native.old_bytes(scene_path, PREVIOUS)).convert("RGB"))
    actual = np.asarray(sample)
    altered = np.any(actual != clean, axis=2)
    cells = []
    covered = np.zeros(alpha.shape, dtype=bool)
    for bar in g["bars"]:
        for number, button in enumerate(bar["buttons"],1):
            left, upper, right, bottom = map(int,button["onyx_alpha"])
            covered[upper-top:bottom-top,left:right] = True
            full = button["full_button"]
            bx,by = np.floor(full[:2]).astype(int)
            br,bb = np.ceil(full[2:]).astype(int)
            cells.append(dict(bar=bar["id"], button=number,
                              changed_button_pixels=int(altered[by-top:bb-top,bx:br].sum())))
    cover_parts = {name: rgba(native.old_bytes(native.APPEARANCE/f"Themes/devil/Parts/{preset}"/(name+".tga"), DEVIL))
                   for name in sorted({p["part"] for p in placed})}
    ring = native.compose([p for p in placed if p["frame"]=="DevilForever_CompositionSurround"], cover_parts, sample.size, top)
    ring_alpha = np.asarray(ring.getchannel("A"))[:alpha.shape[0]]
    covered |= ring_alpha == 255
    inside = (alpha[:,:outer] > 0)
    exposed_hilt = int(np.count_nonzero(inside & ~covered[:,:outer]))
    changed_ring = int(np.count_nonzero(altered[:alpha.shape[0]] & (ring_alpha == 255)))
    # Reconstruct the exposed blade from the capture and the approved ground.
    # This also rejects a stale sample even if all its button cells are pristine.
    for name in ("band_cap_left", "band_cap_right"):
        trimmed = np.array(cover_parts[name])
        trimmed[:seat-top, :, 3] = 0
        cover_parts[name] = Image.fromarray(trimmed)
    lua = native.compose(placed, cover_parts, sample.size, top)
    lua.alpha_composite(expected)
    wall = ImageOps.fit(capture(CAPTURE).crop(gameplay.WALL),sample.size,Image.Resampling.LANCZOS).convert("RGBA")
    wall.alpha_composite(lua)
    visible_box = (outer,y-top,width,seat-top)
    external_diff = int(np.any(np.asarray(wall.crop(visible_box).convert("RGB")) != np.asarray(sample.crop(visible_box)),axis=2).sum())
    crop_top = min(roof-2*border,min(native.ornament_position(e,g)[1] for e in entries)-border)
    zoom_box = (outer-12*border,crop_top-top,width,split-top+6*border)
    with Image.open(zoom_path) as zoom:
        exact_zoom = np.array_equal(np.asarray(zoom),np.asarray(sample.crop(zoom_box)))
    zoom_matches = {"right":bool(exact_zoom)}
    left = int(g["desired_surround_outer"][0])
    joint = g["joints"][0]
    for label, box in (("corner-left",(0,crop_top-top,left+12*border,split-top+6*border)),
                       ("divider",(joint-7*border,seat-top,joint+7*border,g["status"][3]-top))):
        path = FOLDER/f"{preset}-{label}-1x.png"
        fingerprints[path.relative_to(native.ROOT).as_posix()] = native.digest(path.read_bytes())
        with Image.open(path) as zoom:
            zoom_matches[label] = bool(np.array_equal(np.asarray(zoom),np.asarray(sample.crop(box))))
    visible_mask = (alpha>0) & (np.arange(width)>=outer)
    flat_visible_blade = flat_blocks(actual[:alpha.shape[0]],visible_mask)
    cell_delta = sum(v["changed_button_pixels"] for v in cells)
    evidence = dict(compared_button_cells=len(cells), per_cell=cells, visible_button_overlap_pixels=cell_delta,
                    visible_grip_inside_frame_pixels=exposed_hilt, changed_frame_pixels=changed_ring,
                    exposed_blade_sample_differences=external_diff, visible_crop=visible_box, exact_native_zoom=exact_zoom,
                    all_native_crops=zoom_matches, visible_blade_10x5_flat_windows=flat_visible_blade)
    checks.add(f"{preset}-right-sword-foreground-and-sample",
               len(cells)==36 and cell_delta==changed_ring==exposed_hilt==external_diff==flat_visible_blade==0 and all(zoom_matches.values()) and
               sample.size==(width,height-top), evidence,
               "saved native sample has the complete exposed cut, uninterrupted foreground ring and all 36 protected button cells")
    return dict(**props, **evidence)


def examine_hammer(checks, preset, g, actual, expected, before, rec, capture_record, fingerprints):
    side, theme, revision, name = "left", "horde", "6c1ea488", "doomhammer"
    top = g["surface_bounds"]["top"]
    x1, y1 = map(int, g["desired_surround_outer"][:2])
    folder = HERE/"faction-redraw"/theme
    source_file = folder/"round2-sources.json"
    proof = next(r["weapon"] for r in json.loads(native.old_bytes(source_file, revision)) if r["preset"] == preset)
    pos = proof["native_placements"][side]
    donor_path = folder/f"{preset}-round2-weapon-{side}.png"
    raw = native.old_bytes(donor_path, revision)
    source = rgba(raw)
    ox, oy = pos["mount_xy"]
    ref = Image.new("RGBA", actual.size)
    ref.alpha_composite(source, (ox, oy-top))
    expected.alpha_composite(ref)
    pixels = np.asarray(ref)
    reference_mask = pixels[:, :, 3]
    manifest = json.loads((HERE/"ornaments.json").read_bytes())["themes"][theme][preset]
    donor_art = assembled(g, runtime_entries(native.APPEARANCE,theme)[preset], [],
                          lambda n: (native.APPEARANCE/n).read_bytes(), None)
    donor_replay = Image.new("RGBA", actual.size)
    base_path = folder/f"{preset}-round2-base-{side}.png"
    donor_replay.alpha_composite(rgba(native.old_bytes(base_path, revision)), (ox, oy-top))
    donor_replay.alpha_composite(ref)
    occupied = reference_mask > 0
    donor_diff = int(np.any(np.asarray(donor_art)[occupied] != np.asarray(donor_replay)[occupied], axis=1).sum())
    expected_file = "doomhammer-upper.png"
    source_path = HERE/"Codex/weapons"/expected_file
    source_sha = native.digest(source_path.read_bytes())
    registered_sha = capture_record["sha256"]["upper"]
    mask_path = FOLDER/f"{preset}-{name}-mask-{side}.png"
    with Image.open(mask_path) as image:
        mask = np.array(image.convert("L"))
    with Image.open(FOLDER/f"{preset}-weapon-mask-{side}.png") as image:
        union_ok = np.array_equal(mask, np.asarray(image.convert("L")))
    for path in (donor_path, source_path, mask_path):
        fingerprints[path.relative_to(native.ROOT).as_posix()] = native.digest(path.read_bytes())
    alpha_delta = int(np.count_nonzero(mask != reference_mask))
    opaque = reference_mask == 255
    colour_diff = int(np.any(np.asarray(actual)[opaque] != pixels[opaque], axis=1).sum())
    outside = int(np.count_nonzero((reference_mask > 0) & (np.asarray(before)[:, :, 3] < 230)))
    observation = dict(reference_theme=theme, reference_revision=revision, source=expected_file,
                       reference_layer_sha256=native.digest(raw), source_sha256=source_sha, uniform_scale=pos["uniform_scale"],
                       world_xy=pos["world_xy"], native_half_size=pos["native_half_size"], mask_origin=[0, top],
                       reference_world_bounds_xyxy=world_box(reference_mask, top),
                       staged_world_bounds_xyxy=world_box(mask, top), alpha_different_world_pixels=alpha_delta,
                       occupied_world_pixels=int(occupied.sum()), opaque_weapon_pixels=int(opaque.sum()),
                       different_pixels_in_shipped_faction_weapon=donor_diff,
                       different_opaque_rgba_pixels=colour_diff, outside_devil_ornament_pixels=outside)
    wx, wy = pos["world_xy"]
    w, h = pos["native_half_size"]
    measured = hammer_band(actual.crop((wx, wy-top, wx+w, wy-top+h)), side)
    landmarks = [wy+measured[0], wx+measured[2]]
    observation.update(hammer_band_top_y_end_x=landmarks, surround_top_y_outer_x=[y1, x1])
    contact_ok = landmarks == [y1, x1]
    pose_ok = (all(rec[k] == pos[k] for k in ("world_xy", "mount_xy", "native_half_size", "uniform_scale",
                                                "source_half", "transform", "cut_face_y"))
               and rec["reference_revision"] == revision and rec["reference_theme"] == theme
               and rec["reference_layer"] == donor_path.relative_to(native.ROOT).as_posix()
               and rec["source"] == expected_file and rec["source_half"] == "upper"
               and rec["weapon_mask"] == mask_path.name and rec["mask_origin"] == [0, top])
    checks.add(f"{preset}-{side}-{name}-faction-pixels",
               pose_ok and contact_ok and union_ok and donor_path.read_bytes() == raw
               and source_sha == rec["sha256"] == registered_sha and alpha_delta == colour_diff == donor_diff == 0,
               observation, "same screen coordinates, alpha, opaque RGB, transform, scale and landmarks as the approved faction")
    return observation



def examine_pages(checks, preset, g, entries, proposals, placed, edge, tile, captured_mask):
    """Account for each visible texel before summing pages, including the buried grip."""
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    width = g["screen"][0]
    left, _, right, bottom = map(int, g["desired_surround_outer"])
    border = g["border"]
    zones = dict(surround=g["desired_surround_outer"], aux=g["aux"], status=g["status"])
    zones.update({name: panel["inner"] for name, panel in g["panels"].items()})
    ring_parts = [p for p in placed if p["frame"] == "DevilForever_CompositionSurround"]
    parts = {p["part"]: rgba((native.APPEARANCE/f"Themes/devil2/Parts/{preset}"/(p["part"]+".tga")).read_bytes())
             for p in ring_parts}
    ring = native.compose(ring_parts, parts, (width,split-top), top)
    occluder = np.asarray(ring)[:,:,3] == 255
    for bar in g["bars"]:
        for n, button in enumerate(bar["buttons"],1):
            zones[f"bar{bar['id']}-button{n}"] = button["full_button"]
            x0,y0,x1,y1 = map(int,button["onyx_alpha"])
            occluder[y0-top:y1-top,x0:x1] = True

    rail = np.zeros((split-top,width,4),dtype=np.uint8)
    for x in (left,right-border):
        phase = (np.arange(x,x+border)-int(edge["x"])) % g["part_sizes"]["edge"]
        rail[bottom-border-top:bottom-top,x:x+border] = tile[:border,phase]
    cast = np.asarray(captured_mask) > 0
    live = runtime_entries(native.APPEARANCE,"devil2")[preset]
    pages = [(e["file"],native.APPEARANCE/e["file"],*native.ornament_position(e,g),e["width"],e["height"],
              e.get("layer")) for e in live]
    flats = {}
    total_visible = 0
    observed = {}
    for name,path,x,y,w,h,layer in pages:
        pixels = np.asarray(rgba(path.read_bytes()))[:h,:w]
        ink = pixels[:,:,3] > 0
        flats[name] = flat_blocks(pixels,ink)
        ys,xs = slice(y-top,y-top+h),slice(x,x+w)
        exact_rail = (rail[ys,xs,3]>0) & np.all(pixels==rail[ys,xs],axis=2)
        hidden = np.zeros_like(ink)
        if layer=="below_surround_and_buttons":
            hidden = occluder[ys,xs] & cast[ys,xs] & (np.arange(x,x+w)<right)
        unexpected = ink & ~hidden & ~exact_rail
        by_zone = {}
        for label,box in zones.items():
            x0,y0 = np.floor(box[:2]).astype(int)
            x1,y1 = np.ceil(box[2:]).astype(int)
            sl = (slice(max(0,y0-y),max(0,min(h,y1-y))),slice(max(0,x0-x),max(0,min(w,x1-x))))
            visible = int(unexpected[sl].sum())
            total_visible += visible
            by_zone[label] = dict(raw=int(ink[sl].sum()),occluded_grip=int((ink & hidden)[sl].sum()),
                                  registered_rail=int(exact_rail[sl].sum()),visible_new_ink=visible)
        observed[name] = by_zone
    checks.add(f"{preset}-all-pages-protected", len(observed)==len(pages) and total_visible==0,
               dict(manifest_pages=len(entries),generated_join_pages=len(live)-len(entries),zones_per_page=len(zones),pages=observed),
               "zero visible new ink in each protected rectangle on each page, including the 36 full button footprints")

    raw_flat, glass_flat = {}, {}
    for path in sorted((native.APPEARANCE/f"Themes/devil2/Parts/{preset}").glob("*.tga")):
        pixels = np.asarray(rgba(path.read_bytes()))
        occupied = pixels[:,:,3] > 0
        glass = np.all(pixels==[17,19,20,92],axis=2)
        raw_flat[path.stem] = flat_blocks(pixels,occupied)
        glass_flat[path.stem] = flat_blocks(pixels,glass)
        flats[path.stem] = flat_blocks(pixels,occupied & ~glass)
    blade = np.asarray(rgba((FOLDER/f"{preset}-shalamayne-right.png").read_bytes()))
    flats["uncropped_sword_capture"] = flat_blocks(blade,blade[:,:,3]>0)
    checks.add(f"{preset}-painted-flat-blocks",
               not any(flats.values()) and raw_flat==glass_flat,
               dict(painted=flats,all_native_part_windows=raw_flat,approved_glass_windows=glass_flat),
               "no constant-colour 10 by 5 window in painted material; count the approved uniform RGBA(17,19,20,92) backing separately")


def examine_preset(checks, preset, g, entries, baseline, approved_joins, registry, captures, fingerprints):
    width = g["screen"][0]
    top = g["surface_bounds"]["top"]
    x1, y1, x2, y2 = map(int, g["desired_surround_outer"])
    b = g["border"]
    devil_root = native.APPEARANCE/"Themes/devil/Parts"/preset
    before = assembled(g, baseline, approved_joins,
                       lambda n: native.old_bytes(native.APPEARANCE/n, DEVIL),
                       lambda n: native.old_bytes(HERE/"devil-redraw"/n, DEVIL))
    live = runtime_entries(native.APPEARANCE,"devil2")[preset]
    actual = assembled(g,live,[],lambda n:(native.APPEARANCE/n).read_bytes(),None)
    # Independent expected silhouette: the two registered weapons and the sampled native bottom rail.
    base = np.zeros_like(np.asarray(before))
    placed, _, _ = native.runtime.runtime("devil", preset)
    edge = min((p for p in placed if p["part"] == "surround_edge_bottom"), key=lambda p:p["x"])
    tile = np.asarray(rgba(native.old_bytes(devil_root/"surround_edge_bottom.tga", DEVIL)))
    for start, stop in ((0, x1+b), (x2-b, width)):
        phase = (np.arange(start, stop)-int(edge["x"])) % g["part_sizes"]["edge"]
        base[y2-b-top:y2-top, start:stop] = tile[:b, phase]
    expected = Image.fromarray(base)
    staged_rgba = np.asarray(actual)
    with Image.open(FOLDER/f"{preset}-shalamayne-mask-right.png") as mask:
        examine_pages(checks,preset,g,entries,registry["proposals"][preset],placed,edge,tile,mask.convert("L"))
    records = registry["presets"][preset]
    required = {"left": ["doomhammer"], "right": ["shalamayne"]}
    assignment = {side: sorted(items) for side, items in records.items()}
    checks.add(f"{preset}-shoulder-weapon-assignment", assignment == required, assignment, required)
    files = sorted(p.name for p in FOLDER.glob(f"{preset}-*-mask-*.png"))
    required_files = sorted(f"{preset}-{label}-mask-{side}.png"
                            for side, (name,) in required.items() for label in (name, "weapon"))
    checks.add(f"{preset}-weapon-mask-inventory", files == required_files, files, required_files)
    left = examine_hammer(checks, preset, g, actual, expected, before, records["left"]["doomhammer"],
                          captures["doomhammer"], fingerprints)
    observations = {"left": left}
    left_entry = next(e for e in entries if e["anchor"]=="end_left")
    ex, ey = native.ornament_position(left_entry, g)
    left_art = rgba((native.APPEARANCE/left_entry["file"]).read_bytes())
    inside = left_art.crop((0, 0, left_entry["width"], left_entry["height"])).getchannel("A").crop(
        (x1-ex, y1-ey, x2-ex, y2-ey))
    checks.add(f"{preset}-left-end-inside-surround", inside.getbbox() is None,
               int(np.count_nonzero(np.asarray(inside))), "zero nonzero-alpha texels inside the surround's outer box")
    hammer_mask = FOLDER/f"{preset}-doomhammer-mask-left.png"
    checks.add(f"{preset}-left-hammer-preserved",hammer_mask.read_bytes()==native.old_bytes(hammer_mask,PREVIOUS),
               native.digest(hammer_mask.read_bytes()),"byte-identical approved hammer silhouette")
    observations["right"] = examine_sword(checks,preset,g,entries,records["right"]["shalamayne"],
                                          captures["shalamayne"]["r301"]["cutouts"]["lower"],expected,fingerprints,placed)
    difference = np.any(staged_rgba != np.asarray(expected), axis=2)
    expected_changes = np.any(np.asarray(expected) != base, axis=2)
    actual_changes = np.any(staged_rgba != base, axis=2)
    delta = int(difference.sum())
    changed_coordinates = int(np.count_nonzero(actual_changes != expected_changes))
    checks.add(f"{preset}-complete-staged-ornament-replay", delta == changed_coordinates == 0,
               dict(compared_screen_pixels=int(difference.size), rgba_different_pixels=delta,
                    changed_coordinate_differences=changed_coordinates, subopaque_pixels_included=True),
               "all staged and join pixels equal the approved hammer and the independently scaled lower sword, with its hilt cleared under the frame, over the continuous native rail on transparent black")
    return observations


def extra_checks(checks, geometry, fingerprints):
    manifest = HERE/"ornaments.json"
    previous = json.loads(native.old_bytes(manifest, DEVIL))["themes"]["devil"]
    entries = json.loads(manifest.read_bytes())["themes"]["devil2"]
    registry_path = FOLDER/"weapon-registration.json"
    registry = json.loads(registry_path.read_bytes())
    captures_path = HERE/"Codex/weapons/registration.json"
    captures = json.loads(captures_path.read_bytes())["weapons"]
    for path in (registry_path, captures_path):
        fingerprints[path.relative_to(native.ROOT).as_posix()] = native.digest(path.read_bytes())
    joins = json.loads(native.old_bytes(HERE/"devil-redraw/sources.json", DEVIL))
    result, measured, equal_bytes, own_caps = {}, 0, 0, 0
    names = native.runtime.hud_parts.load_parts()["required"]
    for preset, g in geometry.items():
        for name in names:
            part = Path(preset)/(name+".tga")
            shipped_path = native.APPEARANCE/"Themes/devil/Parts"/part
            raw = (STAGE/"Themes/devil2/Parts"/part).read_bytes()
            shipped, approved = shipped_path.read_bytes(), native.old_bytes(shipped_path, DEVIL)
            delivered = (native.APPEARANCE/"Themes/devil2/Parts"/part).read_bytes()
            expected = approved
            if name in ("band_cap_left", "band_cap_right"):
                px = np.array(rgba(approved))
                px[:g["ribbon"][1]-g["surface_bounds"]["top"], :, 3] = 0
                expected = native.runtime.hud_parts.tga_bytes(Image.fromarray(px))
                own_caps += int(expected != approved)
            same = shipped == approved and delivered == raw == expected
            measured += 1
            equal_bytes += int(delivered == approved)
            checks.add(f"{preset}-part-raw-bytes-{name}", same and native.digest(raw)==registry["staged_parts"][part.as_posix()],
                       dict(staged_sha256=native.digest(raw), approved_sha256=native.digest(approved), shipped_sha256=native.digest(shipped)),
                       "both Devil2 copies match the approved bytes with only above-rail cap alpha cleared")
        result[preset] = examine_preset(checks, preset, g, entries[preset], previous[preset],
                                         next(r["proposals"] for r in joins if r["preset"] == preset),
                                         registry, captures, fingerprints)
    art_record = HERE/"artwork/faction-redraw/devil2/prompt-set.json"
    art = json.loads(art_record.read_bytes())
    fingerprints[art_record.relative_to(native.ROOT).as_posix()] = native.digest(art_record.read_bytes())
    live = native.APPEARANCE/"Themes/devil2"
    staged = STAGE/"Themes/devil2"
    def inventory(tree):
        return {p.relative_to(tree).as_posix():native.digest(p.read_bytes()) for p in tree.rglob("*") if p.is_file()}
    checks.add("devil2-stage-mirror",inventory(live)==inventory(staged),
               dict(shipped_files=len(inventory(live)),staged_files=len(inventory(staged))),"every shipped file matches staging byte for byte")
    checks.add("devil2-part-ownership", measured==48 and equal_bytes==42 and own_caps==6,
               dict(measured=measured, identical_to_devil=equal_bytes, native_caps=own_caps),
               "42 unchanged parts and six native left/right end caps")
    backing = {}
    for preset,g in geometry.items():
        base,_,_,_,_,_ = registered_layers("devil2",preset)
        top=g["surface_bounds"]["top"]
        stop=g["ribbon"][1]-top
        x0,_,x1,_=map(int,g["desired_surround_outer"])
        cap = np.asarray(base)[:stop,:,3]
        sides={}
        for side,left,right in (("left",0,x0),("right",x1,base.width)):
            with Image.open(FOLDER/f"{preset}-weapon-mask-{side}.png") as mask:
                weapon=np.asarray(mask.convert("L"))[:stop,left:right]
            exposed=(cap[:,left:right]>0)&(weapon==0)
            yy,xx=np.where(exposed)
            bounds=([int(xx.min()+left),int(yy.min()+top),int(xx.max()+left+1),int(yy.max()+top+1)]
                    if len(xx) else None)
            sides[side]=dict(outside_weapon_and_rail=int(exposed.sum()),screen_bounds=bounds,
                             under_partial_weapon=int(((cap[:,left:right]>0)&(weapon>0)&(weapon<255)).sum()))
        backing[preset]=sides
    clean = all(not (s["outside_weapon_and_rail"] or s["under_partial_weapon"])
                for p in backing.values() for s in p.values())
    checks.add("exposed-shoulder-plate", clean, backing, "no plate ink above either rail")
    return dict(approved_revision=DEVIL, presets=result,base_cap_pixels=backing, exterior_completely_transparent=clean)


def run(output=None):
    return native.run("devil2", output, baseline_theme="devil",
                      artifact_dir=FOLDER, additional_checks=extra_checks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, metavar="FILE")
    sys.exit(1 if run(parser.parse_args().output)["failed"] else 0)
