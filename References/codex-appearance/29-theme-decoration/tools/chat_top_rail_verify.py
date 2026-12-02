"""Measure the registered chat-band boundary in a Lua-composited footer."""
import json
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
        x1, y1, x2, _ = map(int, g["desired_surround_outer"])
        for side, items in mounts["presets"][preset].items():
            surface = Image.new("RGBA", (x1, g["surface_bounds"]["split"]-y1))
            for name, placement in items.items():
                with Image.open(sources/placement["source"]) as image:
                    piece = image.convert("RGBA")
                if name == "shalamayne":
                    op = Image.Transpose.FLIP_LEFT_RIGHT if side == "left" else Image.Transpose.FLIP_TOP_BOTTOM
                    piece = piece.transpose(op)
                elif side == "right":
                    piece = piece.transpose(Image.Transpose.ROTATE_180)
                size = tuple(round(n*placement["uniform_scale"]) for n in piece.size)
                surface.alpha_composite(piece.resize(size, Image.Resampling.LANCZOS), tuple(placement["world_local_xy"]))
            layer.alpha_composite(surface, (0 if side == "left" else x2, y1-top))
    return layer


def measure(checks, theme, preset, g, placed, images, base, decorations, product, folder, sources):
    """Search each displayed column for its native row signature, including authored occlusion."""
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
