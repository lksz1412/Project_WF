"""Continue the native Dominos bottom tile beyond its two outside corners."""
import numpy as np
from PIL import Image


def extend(image, xy, geometry, tile, foreground=None):
    """Replace only exterior bottom-edge rows. Foreground uses the same origin as image."""
    x, y = xy
    left, _, right, bottom = map(int, geometry["desired_surround_outer"])
    border = geometry["border"]
    start_y = bottom - border
    period = geometry["part_sizes"]["edge"]
    samples = np.asarray(tile)[:border, :period]
    if samples.shape != (border, period, 4) or np.any(samples[:, :, 3] != 255):
        raise ValueError("Expected a fully opaque native bottom-edge tile")
    result = image.copy()
    for start, end in ((0, left), (right, geometry["screen"][0])):
        x0, x1 = max(start, x), min(end, x + image.width)
        y0, y1 = max(start_y, y), min(bottom, y + image.height)
        if x0 >= x1 or y0 >= y1:
            continue
        phase = (np.arange(x0, x1) - left - border) % period
        face = Image.fromarray(samples[y0-start_y:y1-start_y, phase])
        box = (x0-x, y0-y, x1-x, y1-y)
        if foreground is not None:
            face.alpha_composite(foreground.crop(box))
        result.paste(face, box[:2])
    return result
