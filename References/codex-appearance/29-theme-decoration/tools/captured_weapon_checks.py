"""Verify the shipped shoulders against the registered, unmasked capture halves."""
import json

import numpy as np
from PIL import Image

import native_redraw as packing
from native_redraw_verify import artifact_folder, digest, ornament_position, proposal_records


def source_piece(name, side):
    half = "upper" if side == "left" else "lower"
    filename = "shalamayne-r301-lower.png" if name == "shalamayne" else f"{name}-{half}.png"
    path = packing.HERE/"Codex/weapons"/filename
    with Image.open(path) as raw:
        piece = raw.convert("RGBA")
    if name == "shalamayne":
        piece = piece.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
        if side == "left":
            piece = piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    elif side == "right":
        piece = piece.transpose(Image.Transpose.ROTATE_180)
    return path, piece


def artwork_layer(theme, preset, g, entries):
    folder = artifact_folder(theme)
    top = g["surface_bounds"]["top"]
    layer = Image.new("RGBA", (g["screen"][0], g["surface_bounds"]["split"]-top))
    from ornament_page_checks import runtime_entries
    for entry in runtime_entries(packing.runtime.APPEARANCE,theme)[preset]:
        if entry["anchor"].startswith("end_"):
            with Image.open(packing.runtime.APPEARANCE/entry["file"]) as raw:
                x, y = ornament_position(entry, g)
                layer.alpha_composite(raw.convert("RGBA").crop((0, 0, entry["width"], entry["height"])), (x, y-top))
    return layer


def verify_hammer(theme, checks, geometry, fingerprints, rows, manifest, registry):
    from split_weapon_redraw import hammer_band

    findings = {}
    source_path = packing.HERE/"Codex/weapons/doomhammer-whole.png"
    with Image.open(source_path) as src:
        whole = src.convert("RGBA")
    sha = digest(source_path.read_bytes())
    fingerprints[source_path.relative_to(packing.ROOT).as_posix()] = sha
    for row in rows:
        preset = row["preset"]
        g = geometry[preset]
        x1, y1, x2, y2 = map(int, g["desired_surround_outer"])
        ax1, ay1, ax2, ay2 = map(int, g["desired_surround_inner"])
        top, rail = g["surface_bounds"]["top"], g["ribbon"][1]
        actual = artwork_layer(theme, preset, g, manifest[preset])
        roof = y1-top
        cut = whole.height/2
        observed = {}
        scales = []
        for side in ("left", "right"):
            left = side == "left"
            pos = row["weapon"]["native_placements"][side]
            wx, wy = pos["world_xy"]
            ox, oy = pos["mount_xy"]
            scale = pos["uniform_scale"]
            scales.append(scale)
            size = (round(whole.width*scale), round(cut*scale))
            box = (0,0,whole.width,cut) if left else (0,cut,whole.width,whole.height)
            fitted = whole.resize(size, Image.Resampling.BILINEAR, box=box)
            if not left:
                fitted = fitted.transpose(Image.Transpose.ROTATE_180)
            edge = x1 if left else x2
            band = hammer_band(fitted, side)
            # Reassemble the shipped TGA and joins, then measure the actual RGB step on the strap.
            inspection = actual.crop((wx, wy-top, wx+size[0], wy-top+size[1]))
            measured = hammer_band(inspection, side)
            world_band = [wy+measured[0], wx+measured[2]]
            expected_image = Image.new("RGBA", actual.size)
            expected_image.alpha_composite(fitted, (wx, wy-top))
            raw = np.asarray(expected_image)[:,:,3]
            raw_buttons = int(np.count_nonzero(raw[ay1-top:ay2-top, ax1:ax2]))
            raw_band_in_frame = int(np.count_nonzero(raw[wy+band[0]-top:wy+band[1]-top, x1:x2]))
            expected_image.paste((0,0,0,0), (x1, roof, x2, y2-top))
            weapon_layer = Image.new("RGBA", actual.size)
            folder = artifact_folder(theme)
            with Image.open(folder/f"{preset}-round2-weapon-{side}.png") as saved:
                weapon_layer.alpha_composite(saved.convert("RGBA"), (ox,oy-top))
            different_weapon = int(np.count_nonzero(np.any(np.asarray(expected_image)!=np.asarray(weapon_layer), axis=2)))
            ref = Image.new("RGBA", actual.size)
            with Image.open(folder/f"{preset}-round2-base-{side}.png") as base:
                ref.alpha_composite(base.convert("RGBA"), (ox,oy-top))
            ref.alpha_composite(expected_image)
            bounds = (0,0,actual.width//2,actual.height) if left else (actual.width//2,0,actual.width,actual.height)
            different_shipped = int(np.count_nonzero(np.any(np.asarray(actual.crop(bounds))!=np.asarray(ref.crop(bounds)), axis=2)))
            cap_wrap = int(np.count_nonzero(raw[:roof,x1:x2]))
            flag = row["painted_flags"][side]
            with Image.open(folder/f"{preset}-round2-flag-{side}.png") as layer:
                flag_box = layer.getchannel("A").getbbox()
            observed[side] = dict(band_top_y=world_band[0], surround_top_border_y=y1,
                                  band_end_x=world_band[1], surround_outer_x=edge,
                                  band_end_pixel_x=world_band[1]-int(left), band_end_gap_px=abs(world_band[1]-edge),
                                  band_overlap_pixels=raw_band_in_frame, cap_wrap_pixels=cap_wrap,
                                  unclipped_action_button_overlap=raw_buttons, cut_face_y=wy+size[1], rail_y=rail,
                                  scale=scale, source_cut_y=cut, native_half_size=list(size),
                                  different_weapon_rgba_pixels=different_weapon,
                                  different_shipped_composite_pixels=different_shipped,
                                  source_sha256=sha, flag_visible_width=(flag_box[2]-flag_box[0] if flag_box else 0))
            ok = (sha == registry["weapons"]["doomhammer"]["sha256"]["whole"] and
                  world_band == [y1,edge] and [wy+band[0],wx+band[2]] == world_band and
                  pos["band_top_y"] == y1 and pos["band_end_x"] == edge and
                  wy+size[1] == rail and raw_band_in_frame == raw_buttons == different_weapon == different_shipped == 0 and
                  cap_wrap > 0 and flag["native_size"][0]<=x1//3 and bool(flag_box)==(flag["visible_grip_width"]>0))
            checks.add(f"{preset}-doomhammer-band-{side}", ok, observed[side],
                       "Riveted band meets the top and outside edge, cut face on rail, identical captured pixels outside jamb occlusion")
        checks.add(f"{preset}-doomhammer-common-scale", scales[0]==scales[1]==row["weapon"]["common_scale"],
                   scales, "identical isotropic scale on both shoulders")
        findings[preset] = observed
    return findings


def verify_faction(theme, checks, geometry, fingerprints):
    folder = artifact_folder(theme)
    rows = json.loads((folder/"round2-sources.json").read_text(encoding="utf8"))
    manifest = json.loads((packing.HERE/"ornaments.json").read_text(encoding="utf8"))["themes"][theme]
    registry = json.loads((packing.HERE/"Codex/weapons/registration.json").read_text(encoding="utf8"))
    name = {"horde":"doomhammer", "alliance":"shalamayne"}[theme]
    if theme == "horde":
        return verify_hammer(theme, checks, geometry, fingerprints, rows, manifest, registry)
    findings = {}
    whole_path = packing.HERE/"Codex/weapons/shalamayne-whole.png"
    with Image.open(whole_path) as image:
        whole = image.convert("RGBA")
    original_digest = digest(whole_path.read_bytes())
    fingerprints[whole_path.relative_to(packing.ROOT).as_posix()] = original_digest
    uhd_scale = next(row["weapon"]["common_scale"] for row in rows if row["preset"]=="uhd")
    for row in rows:
        preset = row["preset"]
        g = geometry[preset]
        screen, height = g["screen"]
        x1, _, x2, _ = map(int, g["desired_surround_outer"])
        rail, top = g["ribbon"][1], g["surface_bounds"]["top"]
        proof = row["weapon"]
        level = whole.rotate(proof["level_angle_degrees"], Image.Resampling.BICUBIC, expand=True)
        cut = proof["level_grip_cut_y"]
        upper = level.crop((0,0,level.width,cut))
        lower = level.crop((0,cut,level.width,level.height))
        files_ok = original_digest == registry["weapons"][name]["sha256"]["whole"]
        for key, im in (("whole",level),("upper",upper),("lower",lower)):
            path = whole_path.parent/proof["registered_level_cutouts"][key]["file"]
            with Image.open(path) as archived:
                files_ok &= archived.convert("RGBA").tobytes() == im.tobytes() and archived.size == im.size
            sha = digest(path.read_bytes())
            files_ok &= sha == proof["registered_level_cutouts"][key]["sha256"]
            fingerprints[path.relative_to(packing.ROOT).as_posix()] = sha
        record = registry["weapons"][name]["r301"]
        files_ok &= (record["source_sha256"] == original_digest and record["source"] == whole_path.name and
                     record["level_angle_degrees"] == proof["level_angle_degrees"] and record["cut_y"] == cut and
                     all(record["cutouts"][key]["file"] == value["file"] and
                         record["cutouts"][key]["sha256"] == value["sha256"]
                         for key,value in proof["registered_level_cutouts"].items()))
        rotated_alpha = np.asarray(level)[:,:,3]
        x0, _, xe, _ = level.getchannel("A").getbbox()
        cut_hits_both = bool(np.all(rotated_alpha[cut-1:cut+1][:,[x0,xe-1]]))
        checks.add(f"{preset}-sword-complementary-source-halves", files_ok and cut_hits_both and abs(proof["level_angle_degrees"])<1,
                   dict(level_angle_degrees=proof["level_angle_degrees"], cut_y=cut, both_extremities_on_both_sides=cut_hits_both),
                   "complementary upper and lower cuts down the length of the grip, through the pommel and inclined blade point")
        actual = artwork_layer(theme, preset, g, manifest[preset])
        observed = {}
        for side in ("left","right"):
            left = side=="left"
            source = lower.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            pos = proof["native_placements"][side]
            wx, wy = pos["world_xy"]
            scale = pos["uniform_scale"]
            size = tuple(round(n*scale) for n in source.size)
            offset_y = proof["scale_sample_offset_y"]
            piece = source.transform(size, Image.Transform.AFFINE,
                                     (1/scale, 0, 0, 0, 1/scale, offset_y/scale), Image.Resampling.BICUBIC)
            if left:
                piece = piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            bx0, _, bx1, _ = piece.getchannel("A").getbbox()
            tip_x = wx+(bx0 if left else bx1-1)
            solid = np.nonzero(np.asarray(piece)[:,:,3] >= 200)[1]
            pommel_x = wx+(int(solid.max())+1 if left else int(solid.min()))
            expected = Image.new("RGBA", actual.size)
            expected.alpha_composite(piece, (wx,wy-top))
            fringe = np.asarray(expected)[:,x1:x2,3]
            covered = int(np.count_nonzero(fringe))
            opaque_under_frame = int(np.count_nonzero(fringe >= 200))
            expected.paste((0,0,0,0), (x1,0,x2,actual.height))
            region = (0,0,screen//2,actual.height) if left else (screen//2,0,screen,actual.height)
            shipped = actual.crop(region)
            # The sword stops exactly at the first native bottom-edge row.
            shipped.paste((0,0,0,0), (0, rail-top, shipped.width, shipped.height))
            different = int(np.count_nonzero(np.any(np.asarray(shipped)!=np.asarray(expected.crop(region)),axis=2)))
            all_pixels = int(np.count_nonzero(np.asarray(piece)[:,:,3]))
            visible = int(np.count_nonzero(np.asarray(shipped)[:,:,3]))
            bbox = shipped.getchannel("A").getbbox()
            edge = x1 if left else x2
            solid_shipped = np.nonzero(np.asarray(shipped)[:,:,3] >= 200)[1]
            measured_pommel = region[0]+(int(solid_shipped.max())+1 if left else int(solid_shipped.min()))
            measured_tip = region[0]+(bbox[0] if left else bbox[2]-1)
            clipped = all_pixels-visible
            different_layer = Image.new("RGBA", actual.size)
            with Image.open(folder/f"{preset}-round2-weapon-{side}.png") as layer:
                ox,oy = pos["mount_xy"]
                different_layer.alpha_composite(layer.convert("RGBA"), (ox,oy-top))
            layer_errors = int(np.count_nonzero(np.any(np.asarray(expected)!=np.asarray(different_layer),axis=2)))
            inside = int(np.count_nonzero(np.asarray(expected)[:,x1:x2,3]))
            cap_clear = True
            for cap in ("band_cap_left","band_cap_right"):
                with Image.open(packing.runtime.APPEARANCE/f"Themes/{theme}/Parts/{preset}/{cap}.tga") as im:
                    cap_clear &= not np.any(np.asarray(im)[:rail-top,:,3])
            outer = 0 if left else screen-1
            observed[side] = dict(scale=scale, uhd_scale=uhd_scale, screen_height=height, hilt_end_x=measured_pommel,
                                  surround_outer_x=edge, blade_tip_before_viewport_x=tip_x,
                                  visible_outermost_pixel_x=measured_tip, screen_edge_pixel_x=outer,
                                  alpha200_contact_column=measured_pommel-int(left), hilt_gap_px=abs(measured_pommel-edge),
                                  occluded_soft_fringe_pixels=covered, opaque_pixels_under_frame=opaque_under_frame,
                                  viewport_clipped_weapon_pixels=clipped-covered, blade_tip_inset_px=abs(outer-measured_tip),
                                  clipped_weapon_pixels=clipped, different_shipped_composite_pixels=different,
                                  different_weapon_rgba_pixels=layer_errors, surround_overlap_pixels=inside,
                                  cut_face_y=wy+size[1], rail_y=rail, native_half_size=list(size))
            ok = (pos["source_half"] == "lower" and
                  scale==uhd_scale*height/geometry["uhd"]["screen"][1]==proof["common_scale"] and
                  list(size)==pos["native_half_size"] and wy+size[1]==rail and pommel_x==measured_pommel==edge and
                  different==layer_errors==inside==opaque_under_frame==0 and cap_clear and
                  (preset!="uhd" or (tip_x == measured_tip == outer and clipped == 0 and covered == 0)))
            checks.add(f"{preset}-shalamayne-mounted-{side}",ok,observed[side],
                       "alpha ≥200 at the jamb, registered capture pixels, both UHD tips exactly at the screen edge with zero clipped pixels")
        findings[preset] = observed
        left_half = np.asarray(actual)[:rail-top, :screen//2]
        right_half = np.asarray(actual)[:rail-top, screen//2:]
        different = int(np.any(left_half != right_half[:, ::-1], axis=2).sum())
        checks.add(f"{preset}-swords-screen-reflection", different == 0,
                   dict(centre_x=screen/2, mirrored_rgba_differences=different,
                        lower_source=record["cutouts"]["lower"]["file"]),
                   "both complete shipped ornament halves are exact reflections at screen pixel centres")
    return findings
