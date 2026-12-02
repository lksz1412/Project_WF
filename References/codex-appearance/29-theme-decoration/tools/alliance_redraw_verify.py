"""Verify the Alliance sword and the physical row profile of both chat rail joins."""
import sys
import numpy as np
from PIL import Image

import native_redraw_verify as native
from captured_weapon_checks import verify_faction


def relative_luminance(column):
    rgb = column[:, :3].astype(float) / 255
    linear = np.where(rgb <= .04045, rgb/12.92, ((rgb+.055)/1.055)**2.4)
    return linear @ [.2126, .7152, .0722]


def verify_alliance(checks, geometry, fingerprints):
    sword = verify_faction("alliance", checks, geometry, fingerprints)
    profiles = {}
    for preset, g in geometry.items():
        w, h = g["part_sizes"]["cap"], g["part_sizes"]["band"]
        top = g["surface_bounds"]["top"]
        folder = native.APPEARANCE/"Themes/alliance/Parts"/preset
        with Image.open(folder/"band_fill.tga") as image:
            fill = np.array(image.convert("RGBA"))[:h]
        profiles[preset] = {}
        for side in ("left", "right"):
            with Image.open(folder/f"band_cap_{side}.tga") as image:
                cap = np.array(image.convert("RGBA"))[:h, :w]
            left = side == "left"
            edge = cap[:, -1 if left else 0]
            delta = relative_luminance(edge) - relative_luminance(fill[:, 0])
            # Inspect the face as well as its last column. The old left join had
            # one matched column over a visibly displaced silver highlight.
            margin = 2*g["border"]
            xs = np.arange(margin, w) if left else np.arange(w-margin)
            cols = (xs - w + 1 if left else xs) % fill.shape[1]
            different = int(np.count_nonzero(np.any(cap[:, xs] != fill[:, cols], axis=2)))
            actual_x = 0 if left else (g["screen"][0]-2*w-1) % fill.shape[1]
            actual_delta = relative_luminance(edge)-relative_luminance(fill[:, actual_x])
            corner = cap[:, :margin] if left else cap[:, -margin:]
            outer_column = 0 if left else -1
            bent = bool(np.any(corner[h-g["border"]:, outer_column] != edge[h-g["border"]:]))
            frame_x = w-1 if left else g["screen"][0]-w
            observed = dict(first_sample_y=0, first_screen_y=top, rows=h, cap_inner_screen_x=frame_x,
                            reference_fill_x=0, actual_adjacent_fill_x=actual_x,
                            luminance="linear sRGB, Rec.709, normalized 0..1, cap minus fill",
                            row_delta=delta.tolist(), max_abs_delta=float(np.abs(delta).max()),
                            row_delta_at_displayed_join=actual_delta.tolist(),
                            max_abs_displayed_delta=float(np.abs(actual_delta).max()),
                            different_inner_rgba_rows=int(np.count_nonzero(np.any(edge != fill[:, 0], axis=1))),
                            different_straight_face_pixels=different, native_rounded_end=bent)
            checks.add(f"{preset}-band-cap-profile-{side}", np.array_equal(edge, fill[:, 0]) and different==0 and bent,
                       observed, "identical row RGBA at inner edge and across straight section, rounded outside corner")
            profiles[preset][side] = observed
    return dict(sword=sword, band_cap_seams=profiles)


if __name__ == "__main__":
    sys.exit(native.main("alliance", additional_checks=verify_alliance))
