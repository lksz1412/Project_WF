"""Pack the Alliance paintings and captured sword, or refresh just the rail caps."""
import argparse
import numpy as np
from PIL import Image

import native_redraw as native
from alliance_band import replace_caps, update_product_caps
from split_weapon_redraw import pack_alliance


def pack_preset(theme, preset, chat):
    packed = pack_alliance(preset, chat)
    parts = packed["parts"]
    replace_caps(parts, preset)
    if preset == "fhd":
        g = native.GEOM[preset]
        b, sizes = g["border"], g["part_sizes"]
        joint = np.array(parts["deck_joint"])
        fill = np.asarray(parts["deck_fill"])
        xs = np.arange(sizes["joint"]) - sizes["joint"]//2 - sizes["cap"]
        samples = [fill[:b, (xs+x) % sizes["fill"], :3] for x in g["joints"]]
        visible = joint[:b, :, 3] != 0
        joint[:b, :, :3][visible] = np.rint(np.median(samples, axis=0))[visible]
        parts["deck_joint"] = Image.fromarray(joint)

    if preset in ("fhd", "qhd"):
        g = native.GEOM[preset]
        b = g["border"]
        inner = g["desired_surround_inner"]
        row = int(inner[3]-inner[1])-1
        for side, col in (("left", b-1), ("right", 0)):
            name = "surround_edge_"+side
            edge = np.array(parts[name])
            edge[row, col, :3] = np.rint(edge[[row-1, row+1], col, :3].mean(axis=0))
            parts[name] = Image.fromarray(edge)
    return packed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--caps-only", action="store_true")
    if parser.parse_args().caps_only:
        update_product_caps()
    else:
        native.build_imagegen("alliance", "#2A4A9A", pack_preset=pack_preset, source_record_name="round2-sources.json")
