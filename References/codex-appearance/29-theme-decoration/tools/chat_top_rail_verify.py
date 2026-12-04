"""Measure the registered chat-band boundary in a Lua-composited footer."""
import json
import math
import numpy as np
from PIL import Image


def foreground(theme, preset, g, folder, sources):
    top = g["surface_bounds"]["top"]
    layer = Image.new("RGBA", (g["screen"][0], g["surface_bounds"]["split"] - top))
    if theme in ("alliance", "horde"):
        mounts = json.loads((folder/"round2-sources.json").read_text(encoding="utf8"))
        proof = next(r for r in mounts if r["preset"] == preset)["weapon"]
        for side, placement in proof["native_placements"].items():
            x, y = placement["mount_xy"]
            labels = ("flag", "weapon") if theme == "horde" else ("weapon",)
            for label in labels:
                with Image.open(folder/f"{preset}-round2-{label}-{side}.png") as piece:
                    layer.alpha_composite(piece.convert("RGBA"), (x, y-top))
    elif theme == "devil2":
        mounts = json.loads((folder/"weapon-registration.json").read_text(encoding="utf8"))
        for side, items in mounts["presets"][preset].items():
            for placement in items.values():
                donor = (folder/placement["native_layer"] if "native_layer" in placement else
                         folder.parent/placement["reference_theme"]/f"{preset}-round2-weapon-{side}.png")
                with Image.open(donor) as image:
                    x, y = placement["mount_xy"]
                    layer.alpha_composite(image.convert("RGBA"), (x, y-top))
    return layer


def measure(checks, theme, preset, g, placed, images, base, decorations, product, folder, sources):
    """Search each displayed column for its native row signature, including authored occlusion."""
    if theme == "alliance":
        return measure_alliance_header(checks, preset, g, placed, images, product, folder)
    if theme != "horde":
        return measure_continuous(checks, theme, preset, g, placed, images, base, decorations, product, folder, sources)
    width = product.width
    top = g["surface_bounds"]["top"]
    edges = [p for p in placed if p["part"] == "surround_edge_bottom"]
    origin = int(min(p["x"] for p in edges))
    period = int(max(p["width"] for p in edges))
    y = int(edges[0]["y"])
    height = int(edges[0]["height"])
    bottom = y + height
    left, _, right, expected_y = map(int, g["desired_surround_outer"])
    texture = np.asarray(images["surround_edge_bottom"])[:height, :period]
    # Take the two mitred corners from the actual frame assembly. Outside the
    # frame, walk the same native bottom tile in the phase of the Lua placements.
    template = np.asarray(base.crop((0, y-top, width, bottom-top))).copy()
    exterior = np.r_[0:left, right:width]
    template[:, exterior] = texture[:, (exterior-origin) % period]
    front = foreground(theme, preset, g, folder, sources).crop((0, y-top, width, bottom-top))
    expected = Image.fromarray(template)
    expected.alpha_composite(front)
    expected = np.asarray(expected)
    ornament = np.asarray(decorations)[y-top:bottom-top, exterior]
    bad_texels = int(np.count_nonzero(np.any(ornament != expected[:, exterior], axis=2)))
    actual = np.asarray(product)
    matched = []
    # A shifted, cropped or missing strip must not pass just because its registered box lines up.
    for offset in range(-height, height+1):
        window = actual[y-top+offset:bottom-top+offset]
        matched.append(np.all(window == expected, axis=(0, 2)))
    matches = np.asarray(matched)
    counts = matches.sum(axis=0)
    matched_y = {str(bottom+k-height): int(row.sum()) for k, row in enumerate(matches) if row.any()}
    seams = {}
    for side, x in (("left", left), ("right", right)):
        rows = actual[y-top-1:bottom-top+2, x-1:x+1]
        seams[side] = dict(columns=[x-1, x], first_row_y=y-1,
                           left_rgba=rows[:, 0].tolist(), right_rgba=rows[:, 1].tolist(),
                           absolute_row_delta=np.abs(rows[:, 0].astype(int)-rows[:, 1]).tolist())
    alpha = np.asarray(front)[:, :, 3]
    result = dict(width_px=width, edge_rows=[y, bottom], edge_thickness_px=height,
                  tile_world_origin_x=origin, tile_period_px=period, tested_columns=width,
                  band_top_y_histogram=matched_y, unmatched_columns=int((counts == 0).sum()),
                  ambiguous_columns=int((counts > 1).sum()), exterior_ornament_rgba_mismatches=bad_texels,
                  foreground_covered_texels=int((alpha > 0).sum()), fully_occluded_columns=int((alpha == 255).all(axis=0).sum()),
                  proposal_width_per_side_px=max(0, left-{"fhd":160,"qhd":214,"uhd":320}[preset]),
                  seam_profiles=seams)
    checks.add(f"{preset}-chat-top-full-width", height == g["border"] and bottom == expected_y and
               matched_y == {str(expected_y): width} and bad_texels == 0, result,
               "exact native bottom-edge rows across the registered end ornaments, joins and Lua surround, underneath the original foreground")


def measure_alliance_header(checks, preset, g, placed, images, product, folder):
    top, start = g["surface_bounds"]["top"], g["ribbon"][1]
    width, border = product.width, g["border"]
    from alliance_band import header, surround_tiles
    yy,xx=np.indices((border,width))
    template=np.empty((border,width,4),dtype=np.uint8)
    template[:,:,:3]=header(g,xx,yy+start)
    template[:,:,3]=255
    tiles=surround_tiles(preset,border)
    for p in placed:
        if p["part"] not in ("surround_edge_bottom","surround_corner_bl","surround_corner_br"):
            continue
        x,w=int(p["x"]),int(p["width"])
        template[:,x:x+w,:3]=tiles[p["part"]][:,:w]
    rgba = np.asarray(product)
    offsets = range(-border, border+1)
    hits = np.stack([np.all(rgba[start-top+k:start-top+k+border] == template, axis=(0,2)) for k in offsets])
    hist = {str(start+k): int(row.sum()) for k,row in zip(offsets,hits) if row.any()}
    counts = hits.sum(axis=0)
    checks.add(f"{preset}-chat-top-full-width", hist == {str(start):width} and np.all(counts==1),
               dict(band_top_y_histogram=hist, tested_columns=width, ambiguous_or_missing=int((counts!=1).sum())),
               "each displayed column uniquely matches its painted ring signature at the same world y")
    check_jamb_ends(checks,"alliance",preset,g,placed,images,rgba)


def measure_continuous(checks, theme, preset, g, placed, images, base, decorations, product, folder, sources):
    edges = [p for p in placed if p["part"] == "surround_edge_bottom"]
    origin, y = int(edges[0]["x"]), int(edges[0]["y"])
    width, height = product.width, int(edges[0]["height"])
    period = max(int(p["width"]) for p in edges)
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    bottom = y + height
    left, _, right, registered_bottom = map(int, g["desired_surround_outer"])
    texture = np.asarray(images["surround_edge_bottom"])[:height, :period]
    line = np.zeros((split-y, width, 4), dtype=np.uint8)
    line[:height] = texture[:, (np.arange(width)-origin) % period]
    if theme == "dwarf":
        from dwarf_redraw import exterior_rail
        line[:height, np.r_[0:left, right:width], :3] = exterior_rail(preset)
    radius = round(height*1.75) if theme == "alliance" else 0
    # Invert the cap's circle independently at physical pixel centres. Coverage
    # uses the fractional first and final row of the original horizontal strip.
    centre_y = split-height+radius
    for distance in range(radius):
        for row in range(y, split):
            radial = math.hypot(radius-distance-.5, centre_y-row-.5)
            sample = centre_y-radial-.5-y
            alpha = round(255*max(0, min(1, sample+1, height-sample)))
            index = max(0, min(height-1, sample))
            low, high = math.floor(index), math.ceil(index)
            for x in (distance, width-1-distance):
                phase = (x-origin)%period
                colour = (1-(index-low))*texture[low,phase,:3]+(index-low)*texture[high,phase,:3]
                line[row-y,x] = [*np.rint(colour).astype(np.uint8), alpha] if alpha else 0
    foreground_layer = foreground(theme, preset, g, folder, sources).crop((0, y-top, width, split-top))
    reference = base.crop((0, y-top, width, split-top))
    reference.alpha_composite(Image.fromarray(line))
    reference.alpha_composite(foreground_layer)
    expected = np.asarray(reference)
    actual = np.asarray(product)
    observed = actual[y-top:split-top]
    matches = np.stack([np.all(actual[y-top+k:bottom-top+k] == expected[:height], axis=(0,2))
                        for k in range(-height, height+1)])
    histogram = {str(bottom+k-height):int(hit.sum()) for k,hit in enumerate(matches) if hit.any()}
    counts = matches.sum(axis=0)
    exterior = np.r_[0:left, right:width]
    expected_ornament = Image.fromarray(line)
    expected_ornament.alpha_composite(foreground_layer)
    ornament = np.asarray(decorations)[y-top:bottom-top, exterior]
    misregistered = np.any(ornament != np.asarray(expected_ornament)[:height,exterior], axis=2)
    corners, profiles, cap_profiles = {}, {}, {}
    for side, seam, x in (("left",left,left), ("right",right,right-height)):
        rgba = observed[:height,x:x+height]
        native = texture[:, (np.arange(x,x+height)-origin) % period]
        corners[side] = dict(box=[x,y,x+height,bottom],
                             different_rgb_pixels=int(np.any(rgba[:,:,:3] != native[:,:,:3], axis=2).sum()),
                             different_alpha_pixels=int(np.count_nonzero(rgba[:,:,3] != native[:,:,3])))
        rows = actual[y-top-1:bottom-top+2, seam-1:seam+1]
        profiles[side] = dict(columns=[seam-1,seam],first_row_y=y-1,left_rgba=rows[:,0].tolist(),
                              right_rgba=rows[:,1].tolist(),absolute_row_delta=np.abs(rows[:,0].astype(int)-rows[:,1]).tolist())
        outer = 0 if side=="left" else width-1
        end_width = radius or 2*height
        one = slice(0,end_width) if side=="left" else slice(width-end_width,width)
        depth = split-y if radius else height
        end_difference = int(np.any(observed[:depth,one] != expected[:depth,one],axis=2).sum())
        cap_profiles[side] = dict(screen_x=outer, first_y=y, rgba=observed[:,outer].tolist(),
                                  rounded_width_px=radius, inspected_end_pixels=end_width*depth,
                                  different_curve_pixels=end_difference)
    covered = np.asarray(foreground_layer)[:height,:,3]
    measured = dict(width_px=width, tested_columns=width, edge_rows=[y,bottom], edge_thickness_px=height,
                    tile_world_origin_x=origin, tile_period_px=period, band_top_y_histogram=histogram,
                    unmatched_columns=int((counts==0).sum()), ambiguous_columns=int((counts>1).sum()),
                    exterior_ornament_rgba_mismatches=int(misregistered.sum()), surround_bottom_corners=corners,
                    screen_ends=cap_profiles, seam_profiles=profiles, foreground_covered_texels=int((covered>0).sum()),
                    fully_occluded_columns=int((covered==255).all(axis=0).sum()))
    ok = (height==g["border"] and bottom==registered_bottom and histogram=={str(bottom):width}
          and not misregistered.any() and all(v["different_rgb_pixels"]==v["different_alpha_pixels"]==0 for v in corners.values())
          and all(v["different_curve_pixels"]==0 for v in cap_profiles.values()))
    checks.add(f"{preset}-chat-top-full-width",ok,measured,
               "each actual column matches one registered baseline, including the cap turn if present; both full corner squares match the horizontal tile")
    check_jamb_ends(checks, theme, preset, g, placed, images, actual)
    if theme != "alliance" or preset == "fhd":
        check_divider_faces(checks, theme, preset, g, placed, images, actual)


def check_jamb_ends(checks, theme, preset, g, placed, images, actual):
    left, _, right, lower = map(int, g["desired_surround_inner"])
    top = g["surface_bounds"]["top"]
    for side, x in (("left", left-1), ("right", right)):
        name = "surround_edge_"+side
        jamb = max((p for p in placed if p["part"] == name), key=lambda p: p["y"])
        col, row = x-int(jamb["x"]), lower-1-int(jamb["y"])
        tile = np.asarray(images[name])[:g["part_sizes"]["edge"], col, :3]
        above = actual[lower-2-top, x, :3]
        after = tile[(row+1) % len(tile)]
        pixel = actual[lower-1-top, x, :3].astype(int)
        reference = np.rint((above.astype(float)+after)/2).astype(int)
        excess = float((pixel - np.maximum(above, after)) @ [.2126, .7152, .0722])
        # A lone tip brighter than the two flanking native samples is visible
        # on a dark jamb. Normal highlights along the jamb retain their texture.
        ok = excess <= 32
        checks.add(f"{preset}-inner-corner-dot-{side}", ok,
                   dict(x=x,y=lower-1,rgb=pixel.tolist(),previous_rgb=above.tolist(),
                        next_native_rgb=after.tolist(),interpolated_rgb=reference.tolist(),
                        positive_luminance_excess=excess),
                   "native jamb colour at the last inner pixel; no isolated bright tip")


def check_divider_faces(checks, theme, preset, g, placed, images, actual):
    top, split = g["surface_bounds"]["top"], g["surface_bounds"]["split"]
    b = g["border"]
    tile = np.asarray(images["deck_fill"])[:b, :g["part_sizes"]["fill"], :3]
    fill_origin = min(int(p["x"]) for p in placed if p["part"] == "deck_fill")
    footprints = [np.arange(x-b-1,x+b+1) for x in g["joints"]]
    underlying = [tile[:, (x-fill_origin) % tile.shape[1]] for x in footprints]
    common = np.rint(np.median(underlying, axis=0)).astype(np.uint8)
    for i, (xs, under) in enumerate(zip(footprints, underlying), 1):
        observed = actual[split-top:split-top+b, xs, :3]
        expected = common if theme == "alliance" else under
        difference = observed.astype(int)-under.astype(int)
        bias = (difference @ [.2126, .7152, .0722]).mean(axis=1)
        count = int(np.any(observed != expected, axis=2).sum())
        # Approved Devil parts retain their hand-painted iron grain at the four posts.
        ok = np.max(np.abs(bias)) <= 24 if theme == "devil2" else count == 0
        checks.add(f"{preset}-divider{i}-band-colour", ok,
                   dict(box=[int(xs[0]),split,int(xs[-1]+1),split+b],row_luminance_bias=bias.tolist(),
                        different_from_reference_pixels=count),
                   "per-row painted iron within 24 luma levels" if theme == "devil2" else
                   ("exact common median of the four underlying bands" if theme == "alliance" else "exact underlying painted band at this placement"))
