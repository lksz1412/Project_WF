"""Pack registered full-assembly painting pixels without resizing artwork."""
import json

import numpy as np
from PIL import Image


class NativeSource:
    def __init__(self, preset, pack):
        self.pack = pack
        self.path = pack.ARTWORK / f"{preset}-paint.png"
        self.layout_path = pack.ARTWORK / "native-layout.json"
        self.registration_path = pack.ARTWORK / "native-registration.json"
        document = json.loads(self.layout_path.read_text(encoding="utf8"))
        self.layout = document["presets"][preset]
        geometry = pack.GEOMETRY[preset]
        physical = geometry["desired_surround_outer"]
        extent = [int(physical[0]), geometry["surface_bounds"]["split"]-int(physical[1])]
        assert self.layout["border"] == geometry["border"]
        for key in ("left_box", "right_box"):
            box = self.layout[key]
            assert [box[2]-box[0], box[3]-box[1]] == extent, (preset, key)
        assert self.layout["split"]-self.layout["outer"][3] == 4
        assert self.layout["outer"][3]-self.layout["outer"][1] == physical[3]-physical[1]
        self.registration = json.loads(self.registration_path.read_text(encoding="utf8"))["presets"][preset]
        self.sha = pack.digest(self.path.read_bytes())
        if self.registration["paint_sha256"] != self.sha:
            raise ValueError("native registration paint hash differs: " + preset)
        self.image = Image.open(self.path).convert("RGBA")
        assert list(self.image.size) == document["canvas"] == [1536, 1024]
        pixels = np.array(self.image)
        self.mask_sha = None
        if "exterior_mask" in self.registration:
            mask_path = pack.ARTWORK / self.registration["exterior_mask"]
            self.mask_sha = pack.digest(mask_path.read_bytes())
            assert self.mask_sha == self.registration["exterior_mask_sha256"]
            mask = Image.open(mask_path)
            assert mask.mode == "L" and mask.size == self.image.size
            pixels[:, :, 3] = np.minimum(pixels[:, :, 3], np.asarray(mask))
        pixels[pixels[:, :, 3] < 8] = 0
        self.image = Image.fromarray(pixels)
        self.trace = []

    def crop(self, label, box):
        assert all(isinstance(x, int) for x in box), (label, box)
        x1, y1, x2, y2 = box
        assert 0 <= x1 < x2 <= self.image.width and 0 <= y1 < y2 <= self.image.height, (label, box)
        art = self.image.crop(box)
        self.trace.append(dict(label=label, source_box=list(box), source_size=list(art.size),
                               output_size=list(art.size), scale=[1, 1], operation="integer-crop",
                               rgba_sha256=self.pack.digest(art.tobytes())))
        return art


def repeat_strip(pixels, axis):
    """Finish only a straight strip's wrap seam, keeping its native transverse section."""
    result = pixels.astype(float).copy()
    work = np.moveaxis(result, axis, 1)
    reach = min(8, work.shape[1] // 4)
    edge = (work[:, 0] + work[:, -1]) / 2
    for x in range(reach):
        weight = (1-(x+.5)/reach)**2
        work[:, x] = work[:, x]*(1-weight)+edge*weight
        work[:, -1-x] = work[:, -1-x]*(1-weight)+edge*weight
    return np.clip(np.rint(np.moveaxis(work, 1, axis)), 0, 255).astype("uint8")


def produce(preset, appearance, output, pack):
    original_resize = Image.Image.resize
    attempts = [0]

    def reject_resize(*args, **kwargs):
        attempts[0] += 1
        raise AssertionError("native artwork resizing is forbidden")

    Image.Image.resize = reject_resize
    try:
        return pack_native(preset, appearance, output, pack, attempts)
    finally:
        Image.Image.resize = original_resize


def pack_native(preset, appearance, output, pack, attempts):
    native = NativeSource(preset, pack)
    layout, registration = native.layout, native.registration
    v = pack.GEOMETRY[preset]
    sizes = v["part_sizes"]
    border, cap, band = sizes["border"], sizes["cap"], sizes["band"]
    width = v["screen"][0]
    split = v["surface_bounds"]["split"]
    status_y = v["status"][1]-split
    native_width = int(v["desired_surround_outer"][0])
    support_height = split-int(v["desired_surround_outer"][1])
    dx, dy = registration["dx"], registration["dy"]
    assert all(isinstance(x, int) for x in (dx, dy, registration["split_y"], registration["left_flush_x"], registration["right_flush_x"], registration["post_x"]))
    source_split = registration["split_y"]
    left, right = registration["left_flush_x"], registration["right_flush_x"]
    source_top = registration.get("outer_top_y", source_split-support_height)
    source_bottom = source_split-4
    source_origin = left-native_width
    source_end = right+native_width
    rail_x = registration.get("rail_x", layout["rail_x"]+dx)
    source_status = registration.get("status_y", source_split+status_y)
    source_floor = source_status-border
    post_x = registration["post_x"]
    period = 64

    # These consecutive rows are one painted supporting beam, divided by existing layers.
    cross_box = (rail_x, source_split-border-4, rail_x+period, source_split+border)
    cross_raw = np.array(native.crop("crossbeam-section", cross_box).convert("RGB"))
    cross = repeat_strip(cross_raw, 1)
    upper = repeat_strip(np.array(native.crop("surround-top", (rail_x, source_top, rail_x+period, source_top+border)).convert("RGB")), 1)
    floor = repeat_strip(np.array(native.crop("deck-bottom", (rail_x, source_floor, rail_x+period, source_status)).convert("RGB")), 1)
    status_height = sizes["deck"]-status_y
    status_art = np.array(native.crop("status", (rail_x, source_status, rail_x+period, source_status+status_height)))
    metal_y = registration.get("status_metal_y", source_status+status_height-10)
    metal = np.array(native.crop("status-metal", (rail_x, metal_y, rail_x+period, metal_y+8)))
    assert np.all(metal[:, :, 3] >= 150), "status metal sample includes exterior shadow"
    status_rgb = status_art[:, :, :3].astype(float)
    opaque = status_art[:, :, 3] >= 150
    replacement = metal[np.arange(status_height) % 8, :, :3]
    status_rgb[~opaque] = replacement[~opaque]
    metal_rgb = metal[:, :, :3].astype(float)
    centre = np.median(metal_rgb.reshape(-1, 3), axis=0)
    luma = status_rgb @ np.array([.299, .587, .114])
    compression = min(1., 28/max(1., float(luma.max()-luma.min())))
    status_rgb = centre + (status_rgb-np.median(status_rgb.reshape(-1,3),axis=0))*compression
    status = repeat_strip(np.clip(np.rint(status_rgb),0,255).astype("uint8"), 1)
    bottom_pixels = metal[-1, :, :3]
    bottom_median = np.median(bottom_pixels,axis=0)
    bottom_colour = bottom_pixels[np.abs(bottom_pixels.astype(float)-bottom_median).sum(axis=1).argmin()]
    status[-1] = bottom_colour
    status_finish = dict(metal_source_rows=[metal_y,metal_y+8], replaced_exterior_pixels=int((~opaque).sum()),
                         rgb_centre=centre.tolist(), luminance_scale=compression,
                         operation="native RGB centred on opaque dark metal; contrast compressed; alpha unchanged",
                         final_line_rgb=bottom_colour.tolist())
    flat = status[len(status)//2, period//2]
    post_width = 2*border+2
    post = np.array(native.crop("divider-post", (post_x-post_width//2, source_split, post_x+post_width//2, source_split+sizes["deck"])).convert("RGB"))
    caps = {
        "left": np.array(native.crop("left-wall", (source_origin, source_split, source_origin+cap, source_split+sizes["deck"])).convert("RGB")),
        "right": np.array(native.crop("right-wall", (source_end-cap, source_split, source_end, source_split+sizes["deck"])).convert("RGB")),
    }
    side_height = registration["edge_sample_height"]
    sides = {}
    for side, x in (("left", left), ("right", right-border)):
        x = registration[side+"_edge_x"]
        y = registration[side+"_edge_y"]
        sample = np.array(native.crop("surround-side-"+side, (x, y, x+border, y+side_height)).convert("RGB"))
        sample = repeat_strip(sample, 0)
        sides[side] = repeat_strip(sample[np.arange(64) % len(sample)], 0)
    corners = {}
    for suffix, x, y in (("tl", left, source_top), ("tr", right-border, source_top),
                          ("bl", left, source_bottom-border), ("br", right-border, source_bottom-border)):
        box = tuple(registration["corner_boxes"][suffix])
        assert box[2]-box[0] == box[3]-box[1] == border
        corner = np.array(native.crop("surround-corner-"+suffix, box).convert("RGB"),dtype=float)
        is_right, is_bottom = suffix.endswith("r"), suffix.startswith("b")
        outer = v["desired_surround_outer"]
        x_phase = int(outer[2]-border-1 if is_right else outer[0]+border) % period
        horizontal = (cross[:border] if is_bottom else upper)[:,x_phase]
        side_phase = int(outer[3]-outer[1]-2*border-1) % 64 if is_bottom else 0
        side_pixels = sides["right" if is_right else "left"]
        inner_column = 0 if is_right else border-1
        if outer[3]-outer[1]-2*border <= 64:
            side_pixels[side_phase,inner_column] = horizontal[0 if is_bottom else border-1]
        vertical = side_pixels[side_phase]
        weights = np.zeros((border,border),dtype=float)
        colours = np.zeros_like(corner)
        for distance in range(min(3,border)):
            weight = (1-distance/3)**2
            column = distance if is_right else border-1-distance
            row = distance if is_bottom else border-1-distance
            colours[:,column] += horizontal*weight
            weights[:,column] += weight
            colours[row] += vertical*weight
            weights[row] += weight
        amount = np.minimum(weights,1)
        blend = np.divide(colours,weights[:,:,None],out=np.zeros_like(colours),where=weights[:,:,None]>0)
        corner = corner*(1-amount[:,:,None])+blend*amount[:,:,None]
        column, row = (0 if is_right else border-1), (0 if is_bottom else border-1)
        corner[:,column] = horizontal
        corner[row] = vertical
        corner[row,column] = (horizontal[row].astype(float)+vertical[column])/2
        corners[suffix] = np.clip(np.rint(corner),0,255).astype("uint8")
    full_support, support_records, cap_ownership = {}, {}, {}
    for side, x in (("left", source_origin), ("right", right)):
        box = (x, source_split-support_height, x+native_width, source_split)
        art = native.crop("end-"+side, box)
        full_support[side] = art
        support_records[side] = dict(source_box=list(box), uniform_scale=1, scaled_size=list(art.size),
                                     top_edge_trim=0, size=list(art.size), native_copy=True)
        art.save(output/f"{preset}-support-{side}.png")
    band_caps = {}
    for side, x in (("left", source_origin), ("right", source_end-cap)):
        band_caps[side] = np.array(native.crop("band-base-"+side, (x, source_split-border, x+cap, source_split)).convert("RGB"))

    for name in pack.PARTS["required"]:
        spec = pack.SIZES[preset][name]
        w, h = spec["width"], spec["height"]
        alpha = pack.frozen_alpha(preset, name)
        pixels = np.zeros((alpha.height, alpha.width, 4), dtype="uint8")
        pixels[:, :, 3] = np.array(alpha)
        if name == "rivet":
            pixels[:] = 0
        elif name.startswith("band_"):
            pixels[:, :, 3] = 0
            pixels[h-border-4:h-border, :w, 3] = 88
            pixels[h-border:h, :w, 3] = 255
            pixels[h-border-4:h-border, :w, :3] = flat
            if name == "band_fill":
                pixels[h-border:h, :w, :3] = cross[4:border+4, (np.arange(w)+cap) % period]
            else:
                side = "right" if name.endswith("right") else "left"
                pixels[h-border:h, :w, :3] = band_caps[side]
        elif name.startswith(("deck_fill", "deck_cap")):
            pixels[:h, :w, :3] = pack.CHAT_BACKGROUND
            if name == "deck_fill":
                phase = (np.arange(w)+cap) % period
                pixels[:border, :w, :3] = cross[border+4:, phase]
                pixels[status_y-border:status_y, :w, :3] = floor[:, phase]
                pixels[status_y:h, :w, :3] = status[:, phase]
            else:
                side = "right" if name.endswith("right") else "left"
                pixels[:h, :w, :3] = caps[side]
                mask = pixels[:h, :w, 3] == 92
                pixels[:h, :w, :3][mask] = pack.CHAT_BACKGROUND
                phase = (np.arange(w)+(width-cap if side=="right" else 0)) % period
                pixels[status_y:h, :w, :3] = status[:,phase]
        elif name == "deck_joint":
            offset = (w-post_width)//2
            pixels[:h, offset:offset+post_width, :3] = post
            pixels[status_y:h, offset:offset+post_width, :3] = status[:,np.arange(post_width)%period]
        elif "surround_corner" in name:
            pixels[:h, :w, :3] = corners[name.rsplit("_", 1)[1]]
        elif name in ("surround_edge_top", "surround_edge_bottom"):
            start_x = int(v["desired_surround_outer"][0])+border
            sample = upper if name.endswith("top") else cross[:border]
            pixels[:h, :w, :3] = sample[:, (np.arange(w)+start_x) % period]
        elif name in ("surround_edge_left", "surround_edge_right"):
            pixels[:h, :w, :3] = sides["right" if name.endswith("right") else "left"]
        # Join only the three native columns touching another existing part.
        if name in ("band_cap_left","band_cap_right","deck_cap_left","deck_cap_right","deck_joint"):
            right_cap = name.endswith("right")
            if name == "deck_joint":
                offset = (w-post_width)//2
                endpoints = []
                for right_edge in (False,True):
                    columns = [(x+border+1 if right_edge else x-border-2) % period for x in v["joints"]]
                    endpoints.append(dict(right=right_edge,column=offset+post_width-1 if right_edge else offset,
                                          top=np.mean(cross[border+4:,columns],axis=1),bottom=np.mean(floor[:,columns],axis=1)))
                ranges = [(0,border,"top"),(status_y-border,status_y,"bottom")]
            else:
                world = width-cap-1 if right_cap else cap
                endpoints = [dict(right=not right_cap,column=0 if right_cap else w-1,
                                  top=(cross[4:border+4] if name.startswith("band") else cross[border+4:])[:,world%period],
                                  bottom=floor[:,world%period])]
                ranges = [(h-border,h,"top")] if name.startswith("band") else [(0,border,"top"),(status_y-border,status_y,"bottom")]
            for endpoint in endpoints:
                for distance in range(3):
                    column = endpoint["column"]+(-distance if endpoint["right"] else distance)
                    weight = (1-distance/3)**2
                    for y1,y2,key in ranges:
                        value = pixels[y1:y2,column,:3].astype(float)*(1-weight)+endpoint[key]*weight
                        pixels[y1:y2,column,:3] = np.clip(np.rint(value),0,255).astype("uint8")
        pixels[pixels[:, :, 3] == 0] = 0
        image = Image.fromarray(pixels)
        if name.startswith("band_cap"):
            side = "right" if name.endswith("right") else "left"
            art = full_support[side]
            x0 = 0 if side == "left" else native_width-cap
            free_height = max(0, art.height-border-4)
            crop = art.crop((x0, 0, x0+cap, free_height))
            own = Image.new("RGBA", art.size)
            own.paste(crop, (x0, 0))
            cap_ownership[side] = own
            image.alpha_composite(crop, (0, band-art.height))
        pack.write_tga(appearance/f"Themes/alliance/Parts/{preset}/{name}.tga", image)

    relative = f"Collection/AddOns/DevilForever_Appearance/Themes/alliance/Parts/{preset}/deck_crest.tga"
    crest = pack.subprocess.check_output(["git", "-C", str(pack.ROOT), "show", "9313a13a:"+relative])
    assert (pack.ROOT/relative).read_bytes() == crest
    (appearance/f"Themes/alliance/Parts/{preset}/deck_crest.tga").write_bytes(crest)
    entries, proposals = [], []
    for side in ("left", "right"):
        art = full_support[side]
        remaining = np.array(art).copy()
        remaining[np.array(cap_ownership[side].getchannel("A")) > 0] = 0
        limit = min(native_width, pack.LIMITS[preset])
        x0 = 0 if side == "left" else native_width-limit
        official = Image.fromarray(remaining).crop((x0, 0, x0+limit, art.height))
        canvas = Image.new("RGBA", (1<<(limit-1).bit_length(), 1<<(art.height-1).bit_length()))
        canvas.paste(official)
        path = appearance/f"Themes/alliance/Ornaments/{preset}/end_{side}.tga"
        pack.write_tga(path, canvas)
        entries.append(dict(anchor="end_"+side, file=path.relative_to(appearance).as_posix(), width=limit,
                            height=art.height, canvas=list(canvas.size), offset=[0 if side=="left" else -limit, -art.height]))
        extra = native_width-limit
        if extra:
            start = limit if side=="left" else 0
            filename = f"{preset}-proposal-join-{side}.png"
            Image.fromarray(remaining).crop((start, 0, start+extra, art.height)).save(output/filename)
            proposals.append(dict(file=filename, x=limit if side=="left" else width-native_width,
                                  y=split-art.height, width=extra, height=art.height, side=side))
    return entries, dict(preset=preset, source=native.path.relative_to(pack.ROOT).as_posix(), source_sha256=native.sha,
                         source_mode="native-full-assembly", supports=support_records, proposals=proposals,
                         materials=dict(native_crops=native.trace, horizontal_period=period, seam_blend_columns=8, corner_rgb_join_pixels=3, status_finish=status_finish),
                         native=dict(layout_sha256=pack.digest(native.layout_path.read_bytes()),
                                     registration_sha256=pack.digest(native.registration_path.read_bytes()),
                                     registration=registration, resampling_attempts=attempts[0],
                                     transparent_alpha_cutoff=8, exterior_mask_sha256=native.mask_sha,
                                     bridge_source_rows=[source_split-border-4, source_split+border],
                                     bridge_parts_rows=[border, 4, border]),
                         chat_background_rgba=list(pack.CHAT_BACKGROUND)+[92], status_background_alpha=162)


def verify_record(record, pack):
    native = NativeSource(record["preset"], pack)
    rows = record["materials"]["native_crops"]
    required = {"end-left", "end-right", "crossbeam-section", "divider-post", "left-wall", "right-wall",
                "status", "status-metal", "deck-bottom", "surround-top", "surround-side-left", "surround-side-right",
                "surround-corner-tl", "surround-corner-tr", "surround-corner-bl", "surround-corner-br",
                "band-base-left", "band-base-right"}
    failures = []
    if record["source_mode"] != "native-full-assembly" or record["native"]["resampling_attempts"] != 0:
        failures.append("native mode or no-resampling guard differs")
    if not required.issubset({r["label"] for r in rows}):
        failures.append("missing native material provenance")
    for row in rows:
        art = native.crop(row["label"], tuple(row["source_box"]))
        if row["source_size"] != row["output_size"] or row["scale"] != [1, 1] or row["operation"] != "integer-crop" or row["rgba_sha256"] != pack.digest(art.tobytes()):
            failures.append(row["label"])
    v = pack.GEOMETRY[record["preset"]]
    border = v["border"]
    width = int(v["desired_surround_outer"][0])
    height = v["surface_bounds"]["split"]-int(v["desired_surround_outer"][1])
    expected = {"end-left": [width, height], "end-right": [width, height],
                "crossbeam-section": [64, 2*border+4],
                "divider-post": [2*border+2, v["part_sizes"]["deck"]]}
    by_label = {r["label"]: r for r in rows}
    for label, size in expected.items():
        if label not in by_label or by_label[label]["output_size"] != size:
            failures.append(label+" native extent differs")
    if record["native"].get("exterior_mask_sha256") != native.mask_sha:
        failures.append("exterior mask hash differs")
    if record["native"]["bridge_parts_rows"] != [border, 4, border]:
        failures.append("supporting beam is not one consecutive native section")
    if record["native"]["layout_sha256"] != pack.digest(native.layout_path.read_bytes()) or record["native"]["registration_sha256"] != pack.digest(native.registration_path.read_bytes()):
        failures.append("registration or layout hash differs")
    return dict(passed=not failures, failures=failures, native_materials=len(rows), resampling_attempts=record["native"]["resampling_attempts"])
