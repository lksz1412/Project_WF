"""Turn each preset's original painted rail around its two outside corners."""
import json
import numpy as np
from PIL import Image

import native_redraw as native
from chat_top_rail import cap_sample_rows


def cap_from_fill(fill, preset, side):
    g = native.GEOM[preset]
    spec = native.SIZES[preset]
    width, height = g["part_sizes"]["cap"], g["part_sizes"]["band"]
    period = spec["band_fill"]["width"]
    columns = np.arange(1-width, 1) if side == "left" else np.arange(width)
    straight = np.asarray(fill)[:height, columns % period].copy()
    metal_top = height - g["border"]
    radius = round(1.75 * g["border"])
    # Bend the native transverse section through a circular corner. Pixel centres
    # outside the bend keep their source scanline, including its texture and alpha.
    top = g["surface_bounds"]["top"]
    y = top + metal_top + np.arange(g["border"])[:, None]
    x = np.arange(radius)[None, :]
    sample = cap_sample_rows(x, y, g) - top
    sample = np.clip(sample, metal_top-1, height-1)
    indices = np.arange(radius) if side == "left" else width-1-np.arange(radius)
    lo = np.floor(sample).astype(int)
    hi = np.minimum(lo+1, height-1)
    weight = (sample-lo)[:, :, None]
    curved = (1-weight)*straight[lo, indices] + weight*straight[hi, indices]
    straight[metal_top:, indices] = np.rint(curved).astype(np.uint8)
    dims = spec["band_cap_"+side]
    canvas = Image.new("RGBA", (dims["canvasWidth"], dims["canvasHeight"]))
    canvas.paste(Image.fromarray(straight))
    return canvas


def replace_caps(parts, preset):
    for side in ("left", "right"):
        parts["band_cap_"+side] = cap_from_fill(parts["band_fill"], preset, side)


def update_product_caps():
    entries = json.loads((native.HERE/"ornaments.json").read_text(encoding="utf8"))["themes"]["alliance"]
    background = native.capture(native.CAPTURE)
    out = native.output_for("alliance")
    for preset in native.GEOM:
        folder = native.runtime.APPEARANCE / "Themes/alliance/Parts" / preset
        with Image.open(folder/"band_fill.tga") as original:
            fill = original.convert("RGBA")
        for side in ("left", "right"):
            cap = cap_from_fill(fill, preset, side)
            native.write(folder/f"band_cap_{side}.tga", native.runtime.hud_parts.tga_bytes(cap))
        native.previews("alliance", preset, entries[preset], out, background, native.native_guide(preset))
