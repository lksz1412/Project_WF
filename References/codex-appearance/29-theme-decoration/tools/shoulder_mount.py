"""Pack shoulder paintings in game coordinates, including the overhang above a corner."""
import hashlib
import numpy as np
from PIL import Image

import native_redraw as native


def register(result, preset, mounts, details):
    g = native.GEOM[preset]
    screen = g["screen"][0]
    split = g["surface_bounds"]["split"]
    top = g["surface_bounds"]["top"]
    proposals = []
    for side, painting in mounts.items():
        # The native rail stops at the jamb. Only the upper silhouette continues over it.
        rail = result["corners"][side]
        combined = painting.copy()
        rail_x = 0 if side == "left" else combined.width-rail.width
        combined.alpha_composite(rail, (rail_x, combined.height-rail.height))
        result["corners"][side] = combined
        end = min(combined.width, native.LIMITS[preset])
        cut = 0 if side == "left" else combined.width-end
        entry, page = native.packed_ornament(result["record"]["theme"], preset, "end_"+side,
            combined.crop((cut, 0, cut+end, combined.height)), [0 if side == "left" else -end, top-split])
        index = next(i for i, item in enumerate(result["entries"]) if item["anchor"] == entry["anchor"])
        result["entries"][index] = entry
        result["ornaments"][entry["anchor"]] = page
        if combined.width > end:
            name = f"{preset}-proposal-join-{side}.png"
            x = end if side == "left" else 0
            patch = combined.crop((x, 0, x+combined.width-end, combined.height))
            result["proposals"][name] = patch
            proposals.append(dict(file=name, side=side, x=end if side=="left" else screen-combined.width,
                                  y=top, width=patch.width, height=patch.height))
    result["record"]["proposals"] = proposals
    result["record"]["mounts"] = details
    result["record"]["native_ornament_placements"] = [
        dict(anchor=e["anchor"], position=list(native.product_position(e, g)), drawn=[e["width"],e["height"]])
        for e in result["entries"]]
    return result


def clean_sprite(cell):
    pixels = np.array(cell.convert("RGBA"))
    pixels[pixels[:,:,3] < 12] = 0
    return Image.fromarray(pixels)


def paint_info(path):
    return dict(source=path.relative_to(native.ROOT).as_posix(), sha256=hashlib.sha256(path.read_bytes()).hexdigest())
