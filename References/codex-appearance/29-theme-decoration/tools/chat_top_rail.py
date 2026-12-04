"""Continue the native Dominos bottom tile beyond its two outside corners."""
import numpy as np
from PIL import Image


def cap_sample_rows(x, y, geometry):
    """Transverse texture coordinate on the same circle as the outer band cap."""
    width = geometry["screen"][0]
    border = geometry["border"]
    radius = round(1.75 * border)
    centre_y = geometry["surface_bounds"]["split"] - border + radius
    dx = np.maximum(0, radius - np.minimum(x + .5, width - x - .5))
    return centre_y - np.hypot(dx, centre_y - y - .5) - .5


def horizontal_corners(parts, geometry):
    left, _, right, _ = map(int, geometry["desired_surround_outer"])
    border, period = geometry["border"], geometry["part_sizes"]["edge"]
    tile = np.asarray(parts["surround_edge_bottom"])
    for name, start in (("surround_corner_bl", left), ("surround_corner_br", right-border)):
        corner = np.array(parts[name])
        phase = (np.arange(start, start+border)-left-border) % period
        corner[:border, :border, :3] = tile[:border, phase, :3]
        parts[name] = Image.fromarray(corner)


def rounded_extension(image, xy, geometry, tile):
    """Register the bottom-edge material through the existing band cap's circular turn."""
    x, y = xy
    left, _, right, bottom = map(int, geometry["desired_surround_outer"])
    w, border = geometry["screen"][0], geometry["border"]
    period, split = geometry["part_sizes"]["edge"], geometry["surface_bounds"]["split"]
    y0, y1 = max(y, bottom-border), min(y+image.height, split)
    result = image.copy()
    for lo, hi in ((0, left), (right, w)):
        x0, x1 = max(x, lo), min(x+image.width, hi)
        if x0 >= x1 or y0 >= y1:
            continue
        xx, yy = np.arange(x0, x1)[None, :], np.arange(y0, y1)[:, None]
        t = cap_sample_rows(xx, yy, geometry) - (bottom-border)
        phase = (xx-left-border) % period
        clipped = np.clip(t, 0, border-1)
        low = np.floor(clipped).astype(int)
        blend = (clipped-low)[:, :, None]
        source = np.asarray(tile)
        rgba = np.rint(source[low, phase]*(1-blend) + source[np.minimum(low+1, border-1), phase]*blend).astype(np.uint8)
        coverage = np.clip(np.minimum(t+1, border-t), 0, 1)
        rgba[:, :, 3] = np.rint(255*coverage)
        result.alpha_composite(Image.fromarray(rgba), (x0-x, y0-y))
    return result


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
