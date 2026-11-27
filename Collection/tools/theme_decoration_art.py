"""Theme decoration art for the Devil Forever HUD (development tool, not shipped).

Usage:  python -X utf8 Collection/tools/theme_decoration_art.py [--out DIR]

Draws, for the sample themes (horde, tauren) at fhd:
  * the frame parts with a theme material (the alpha of every part whose shape is fixed is copied from the
    shipped part, so border, divider, rivet, chat fill and status zone shapes stay exact), and
  * the ornament layer (end pieces and divider caps) as separate TGA files with a manifest.
Then composes the bottom HUD with the product placement (Composition.lua Apply run in the Lua test runtime
of Collection/tests/composition/parts.py), the ornaments on top of the frame parts and below the bar surround,
and writes previews, 4x zoom crops, measured checks (report.json) and index.md.

Deterministic: no random state; textures come from integer hashes. PIL only. Shapes are drawn at SS times the
target size and reduced with premultiplied alpha. Nothing is written under Collection/AddOns.
"""

import argparse
import importlib.util
import json
import math
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import hud_parts  # noqa: E402

APPEARANCE = os.path.join(REPO, "Collection", "AddOns", "DevilForever_Appearance")
ONYX = os.path.join(REPO, "Collection", "AddOns", "Masque_Onyx", "Textures", "Base", "Frame.tga")
DEFAULT_OUT = os.path.join(REPO, "References", "claude-appearance", "80-decoration-sample")
THEMES = ("horde", "tauren")
PRESET = "fhd"
SS = 4  # supersampling factor of the ornament drawings

# Parts whose alpha stays exactly as shipped (appearance-29 §3-1); band_fill keeps its ribbon and rail rows.
FROZEN = ("deck_fill", "deck_cap_left", "deck_cap_right", "deck_joint", "rivet", "surround_corner_tl",
          "surround_corner_tr", "surround_corner_bl", "surround_corner_br", "surround_edge_top",
          "surround_edge_bottom", "surround_edge_left", "surround_edge_right")


# ----------------------------------------------------------------------------- numbers and noise

def hash01(*values):
    """Deterministic value in [0, 1) from integers."""
    h = 2166136261
    for v in values:
        h = ((h ^ (v & 0xFFFFFFFF)) * 16777619) & 0xFFFFFFFF
    h ^= h >> 13
    h = (h * 0x5BD1E995) & 0xFFFFFFFF
    h ^= h >> 15
    return h / 4294967296.0


def value_noise(x, y, cell, period_x=None, seed=0):
    """Smooth value noise; periodic in x with period_x pixels when given (a multiple of cell)."""
    gx, gy = x / cell, y / cell
    x0, y0 = int(math.floor(gx)), int(math.floor(gy))
    fx, fy = gx - x0, gy - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    wrap = (period_x // cell) if period_x else None

    def corner(ix, iy):
        if wrap:
            ix %= wrap
        return hash01(ix, iy, seed)
    a, b = corner(x0, y0), corner(x0 + 1, y0)
    c, d = corner(x0, y0 + 1), corner(x0 + 1, y0 + 1)
    return (a + (b - a) * fx) + ((c + (d - c) * fx) - (a + (b - a) * fx)) * fy


def clamp(v):
    return 0 if v < 0 else 255 if v > 255 else int(round(v))


def scale(colour, k):
    return tuple(clamp(c * k) for c in colour)


def mix(a, b, t):
    return tuple(clamp(p + (q - p) * t) for p, q in zip(a, b))


def luminance(c):
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


# ----------------------------------------------------------------------------- materials

PALETTE = {
    "horde": {
        "iron": (64, 44, 40), "iron_dark": (30, 22, 21), "copper": (196, 112, 64), "rust": (122, 52, 34),
        "leather": (88, 34, 26), "ribbon": (40, 18, 16), "rivet": (150, 96, 70),
        "status": [(44, 30, 27), (56, 38, 33)],  # low-contrast dark leather weave
    },
    "tauren": {
        "wood": (118, 72, 40), "wood_dark": (66, 38, 22), "wood_light": (170, 112, 66), "leather": (92, 56, 34),
        "bone": (230, 216, 182), "red": (150, 50, 36), "cream": (214, 190, 150), "ribbon": (46, 26, 16),
        "rivet": (190, 150, 100),
        "status": [(128, 60, 44), (140, 104, 74)],  # woven zigzag, luminance 78.5 and 111
    },
}


def wood_grain(u, v, period=256, seed=1):
    """Grain value in [0, 1] along x (u, periodic) with rings across y (v)."""
    w = 2 * math.pi * u / period
    bend = 2.2 * math.sin(w * 3 + seed) + 1.1 * math.sin(w * 7 + 2 * seed)
    ring = math.sin((v + bend) * 1.35) * 0.5 + 0.5
    fine = value_noise(u, v * 4, 8, period, seed)
    return 0.65 * ring + 0.35 * fine


def material(theme, kind, u, v):
    """RGB of a material at material coordinates u (along the run, period 256) and v (across)."""
    p = PALETTE[theme]
    if theme == "horde":
        if kind == "rail":  # dark iron with hammered spots and rust streaks
            hammer = value_noise(u, v, 4, 256, 3)
            streak = value_noise(u, v * 0.3, 16, 256, 5)
            base = mix(p["iron"], p["rust"], max(0.0, streak - 0.55) * 1.6)
            return scale(base, 0.82 + 0.3 * hammer)
        if kind == "ribbon":
            return scale(p["ribbon"], 0.9 + 0.2 * value_noise(u, v, 8, 256, 7))
        if kind == "leather":
            return scale(p["leather"], 0.85 + 0.3 * value_noise(u, v, 3, 256, 9))
    if theme == "tauren":
        if kind == "rail":
            g = wood_grain(u, v * 2.0, 256, 2)
            return mix(p["wood_dark"], p["wood_light"], 0.25 + 0.55 * g)
        if kind == "ribbon":
            return scale(p["ribbon"], 0.9 + 0.2 * wood_grain(u, v, 256, 4))
        if kind == "leather":
            return scale(p["leather"], 0.85 + 0.3 * value_noise(u, v, 3, 256, 9))
    raise KeyError((theme, kind))


def rail_colour(theme, u, t, thickness):
    """A rail of `thickness` pixels: bevel across it (t = 0 outer edge .. thickness-1 inner edge)."""
    base = material(theme, "rail", u, t)
    p = PALETTE[theme]
    edge = p["copper"] if theme == "horde" else p["wood_light"]
    if t == 0:
        return mix(base, edge, 0.55)
    if t == thickness - 1:
        return scale(base, 0.45)
    shade = 1.15 - 0.35 * t / max(1, thickness - 1)
    return scale(base, shade)


def status_colour(theme, u, row, rows):
    """Status zone RGB (alpha stays 162): a low-contrast pattern with luminance range <= 40."""
    a, b = PALETTE[theme]["status"]
    if theme == "tauren":
        # zigzag woven band: diamonds of the two colours between thin lines
        period = 16
        phase = abs((u % period) - period / 2) / (period / 2)  # 1..0..1
        centre = (row + 0.5) / rows
        band = abs(centre - 0.5) * 2
        return b if abs(band - phase) < 0.28 else a
    # horde: diagonal weave of two dark leathers
    return a if ((u + row) // 3) % 2 else b


# ----------------------------------------------------------------------------- frame parts

def shipped(theme, name):
    problems, art = hud_parts.read_tga(os.path.join(APPEARANCE, "Themes", theme, "Parts", PRESET, name + ".tga"))
    assert not problems, (theme, name, problems)
    return art


def deck_part(theme, name, geo):
    """deck_fill / deck_cap_*: shipped alpha, theme RGB by row zone."""
    old = shipped(theme, name)
    size = geo["sizes"]
    border, deck, cap = size["border"], size["deck"], size["cap"]
    status_top = deck - geo["status_rows"]  # rows [status_top, deck-1) are the status zone, the last row a rail
    out = Image.new("RGBA", old.size)
    src, dst = old.load(), out.load()
    width = old.width
    for y in range(old.height):
        for x in range(width):
            r, g, b, a = src[x, y]
            if a == 0:
                continue
            if name == "deck_fill":
                u = x
            elif name == "deck_cap_left":
                u = (x - cap) % 256
            else:
                u = (geo["width"] - 2 * cap + x) % 256
            if y < border:
                colour = rail_colour(theme, u, y, border)
            elif y >= deck - 1:
                colour = scale(rail_colour(theme, u, 0, border), 0.9)
            elif y >= status_top:
                colour = status_colour(theme, u, y - status_top, deck - 1 - status_top)
            elif a == 255 and y >= status_top - border:
                colour = rail_colour(theme, u, y - (status_top - border), border)
            elif a == 255:
                # the screen-end column of a cap: a vertical rail
                t = x if name == "deck_cap_left" else cap - 1 - x
                colour = rail_colour(theme, y % 256, min(t, border - 1), border)
            else:
                colour = (r, g, b)  # chat fill tint (alpha 92) as shipped
            dst[x, y] = colour + (a,)
    return out


def joint_part(theme, geo):
    old = shipped(theme, "deck_joint")
    out = Image.new("RGBA", old.size)
    src, dst = old.load(), out.load()
    cols = [x for x in range(old.width) if src[x, 0][3] == 255]
    left, right = cols[0], cols[-1]
    p = PALETTE[theme]
    for y in range(old.height):
        for x in range(old.width):
            a = src[x, y][3]
            if a == 0:
                continue
            t = (x - left) / max(1, right - left)  # 0..1 across the post
            if theme == "horde":
                base = material(theme, "rail", y, x * 3)
                shade = 0.7 + 0.6 * math.sin(math.pi * t)  # rounded beam
                colour = scale(base, shade)
                if x in (left, right):
                    colour = scale(p["iron_dark"], 0.8)
                elif x in (left + 1, right - 1):
                    colour = mix(colour, p["copper"], 0.45)
                if (y % 48) in (22, 23):  # bands around the beam
                    colour = mix(colour, p["copper"], 0.35 if (y % 48) == 22 else 0.0)
                    colour = scale(colour, 1.1 if (y % 48) == 22 else 0.55)
            else:
                g = wood_grain(y, x * 1.7, 256, 6)
                colour = mix(p["wood_dark"], p["wood_light"], 0.2 + 0.55 * g)
                colour = scale(colour, 0.72 + 0.45 * math.sin(math.pi * t))
                if x in (left, right):
                    colour = scale(p["wood_dark"], 0.7)
                if (y % 64) in (30, 31, 32):  # carved ring
                    colour = scale(colour, 0.6 if (y % 64) == 32 else 1.25)
            dst[x, y] = colour + (a,)
    return out


def rivet_part(theme):
    old = shipped(theme, "rivet")
    out = Image.new("RGBA", old.size)
    src, dst = old.load(), out.load()
    base = PALETTE[theme]["rivet"]
    n = old.width
    for y in range(n):
        for x in range(n):
            a = src[x, y][3]
            if a == 0:
                continue
            dx, dy = (x + 0.5 - n / 2) / (n / 2), (y + 0.5 - n / 2) / (n / 2)
            light = 1.25 - 0.55 * (dx + dy) - 0.35 * (dx * dx + dy * dy)
            colour = scale(base, light)
            if (x + 0.5 - n * 0.35) ** 2 + (y + 0.5 - n * 0.35) ** 2 < (n * 0.12) ** 2:
                colour = mix(colour, (255, 240, 210), 0.6)
            dst[x, y] = colour + (a,)
    return out


def surround_part(theme, name):
    """Edges and corners share one profile across the thickness (corners as bright as edges)."""
    old = shipped(theme, name)
    out = Image.new("RGBA", old.size)
    src, dst = old.load(), out.load()
    bbox = old.getchannel("A").getbbox()
    thick = (bbox[3] - bbox[1]) if name in ("surround_edge_top", "surround_edge_bottom") else (bbox[2] - bbox[0])
    if name.startswith("surround_corner"):
        thick = bbox[2] - bbox[0]
    for y in range(old.height):
        for x in range(old.width):
            a = src[x, y][3]
            if a == 0:
                continue
            if name == "surround_edge_top":
                t, u = y, x
            elif name == "surround_edge_bottom":
                t, u = thick - 1 - y, x
            elif name == "surround_edge_left":
                t, u = x, y
            elif name == "surround_edge_right":
                t, u = thick - 1 - x, y
            elif name == "surround_corner_tl":
                t, u = min(x, y), 0
            elif name == "surround_corner_tr":
                t, u = min(y, thick - 1 - x), 0
            elif name == "surround_corner_bl":
                t, u = min(x, thick - 1 - y), 0
            else:
                t, u = min(thick - 1 - x, thick - 1 - y), 0
            dst[x, y] = rail_colour(theme, u % 64 * 4, t, thick) + (a,)
    return out


def band_part(theme, name, geo):
    """band_fill: transparent body; ribbon (alpha 88) and rail rows keep the shipped alpha, theme RGB.
    band_cap_*: the same ribbon and rail continued, plus a short end post at the screen edge."""
    size = geo["sizes"]
    cap, band, border = size["cap"], size["band"], size["border"]
    ref = shipped(theme, "band_fill")
    rows = {y: ref.getpixel((0, y))[3] for y in range(band)}
    rail_top = min(y for y, a in rows.items() if a == 255)
    ribbon_top = min(y for y, a in rows.items() if a > 0)
    spec = hud_parts.load_parts()["size"](PRESET, name)
    out = Image.new("RGBA", (spec["canvasWidth"], spec["canvasHeight"]))
    dst = out.load()
    width = spec["width"]
    for x in range(width):
        if name == "band_fill":
            u = x
        elif name == "band_cap_left":
            u = (x - cap) % 256
        else:
            u = (geo["width"] - 2 * cap + x) % 256
        for y in range(ribbon_top, band):
            a = rows[y]
            if y < rail_top:
                colour = material(theme, "ribbon", u, y)
            else:
                colour = rail_colour(theme, u, y - rail_top, band - rail_top)
            dst[x, y] = colour + (a,)
    if name != "band_fill":
        # end post: rail-coloured column at the screen edge from the ribbon up to just above it
        post = range(0, border) if name == "band_cap_left" else range(width - border, width)
        for x in post:
            t = x if name == "band_cap_left" else width - 1 - x
            for y in range(ribbon_top - 2 * border, band):
                dst[x, y] = rail_colour(theme, y, min(t, border - 1), border) + (255,)
    return out


# ----------------------------------------------------------------------------- ornament drawing

def blank(w, h):
    return Image.new("L", (w * SS, h * SS), 0)


def poly(mask, points, fill=255):
    ImageDraw.Draw(mask).polygon([(x * SS, y * SS) for x, y in points], fill=fill)
    return mask


def ellipse(mask, box, fill=255):
    x1, y1, x2, y2 = box
    ImageDraw.Draw(mask).ellipse((x1 * SS, y1 * SS, x2 * SS - 1, y2 * SS - 1), fill=fill)
    return mask


def bezier(p0, p1, p2, p3, n=64):
    out = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        out.append((mt ** 3 * p0[0] + 3 * mt * mt * t * p1[0] + 3 * mt * t * t * p2[0] + t ** 3 * p3[0],
                    mt ** 3 * p0[1] + 3 * mt * mt * t * p1[1] + 3 * mt * t * t * p2[1] + t ** 3 * p3[1]))
    return out


def tapered(points, widths):
    """Polygon around a centre line with a half-width per point."""
    left, right = [], []
    for i, (x, y) in enumerate(points):
        a = points[max(0, i - 1)]
        b = points[min(len(points) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy) or 1
        nx, ny = -dy / length, dx / length
        w = widths[i]
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + right[::-1]


def textured(size, fn):
    """RGB image at 1x from fn(x, y), scaled up to the supersampled size."""
    w, h = size
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        for x in range(w):
            px[x, y] = fn(x, y)
    return img.resize((w * SS, h * SS), Image.Resampling.BICUBIC)


class Art:
    """A supersampled RGBA drawing built from shaded shapes, back to front."""

    def __init__(self, w, h):
        self.w, self.h = w, h
        self.image = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))

    def shape(self, mask, texture, bevel=1.0, rim=None, outline=(16, 10, 8), outline_px=1.0, light=(255, 244, 220)):
        """Paint `texture` (RGB, supersampled) inside `mask` with a bevel lit from the top left, a coloured
        rim highlight and a thin dark outline."""
        soft = mask.filter(ImageFilter.GaussianBlur(2.2 * SS))
        step = int(1.6 * SS)
        a = ImageChops.offset(soft, step, step)
        b = ImageChops.offset(soft, -step, -step)
        hi = ImageChops.multiply(ImageChops.subtract(a, b, 1.0 / max(0.01, bevel)), mask)
        lo = ImageChops.multiply(ImageChops.subtract(b, a, 1.0 / max(0.01, bevel)), mask)
        colour = texture.copy()
        colour = Image.composite(Image.new("RGB", colour.size, rim or light), colour, hi.point(lambda v: int(v * 0.55)))
        colour = Image.composite(Image.new("RGB", colour.size, (0, 0, 0)), colour, lo.point(lambda v: int(v * 0.6)))
        inner = mask.filter(ImageFilter.MinFilter(max(3, int(outline_px * SS) | 1)))
        edge = ImageChops.subtract(mask, inner)
        colour = Image.composite(Image.new("RGB", colour.size, outline), colour, edge.point(lambda v: int(v * 0.85)))
        layer = colour.convert("RGBA")
        layer.putalpha(mask)
        self.image.alpha_composite(layer)

    def flat(self, mask, rgb, alpha=255):
        layer = Image.new("RGBA", self.image.size, rgb + (alpha,))
        layer.putalpha(ImageChops.multiply(mask, Image.new("L", mask.size, alpha)))
        self.image.alpha_composite(layer)

    def dome(self, cx, cy, r, base):
        """A round rivet / bead with a soft specular spot."""
        size = int(math.ceil(r * 2 + 2))
        tex = Image.new("RGB", (size, size))
        px = tex.load()
        for y in range(size):
            for x in range(size):
                dx, dy = (x + 0.5 - size / 2) / r, (y + 0.5 - size / 2) / r
                px[x, y] = scale(base, 1.2 - 0.5 * (dx + dy) - 0.3 * (dx * dx + dy * dy))
        tex = tex.resize((size * SS, size * SS), Image.Resampling.BICUBIC)
        canvas = Image.new("RGB", self.image.size, (0, 0, 0))
        canvas.paste(tex, (int((cx - size / 2) * SS), int((cy - size / 2) * SS)))
        mask = ellipse(blank(self.w, self.h), (cx - r, cy - r, cx + r, cy + r))
        self.shape(mask, canvas, bevel=0.6, outline_px=0.7)
        spot = ellipse(blank(self.w, self.h), (cx - r * 0.55, cy - r * 0.6, cx - r * 0.05, cy - r * 0.1))
        self.flat(spot.filter(ImageFilter.GaussianBlur(SS * 0.4)), (255, 236, 205), 150)

    def result(self):
        return self.image.convert("RGBa").reduce(SS).convert("RGBA")


def full_texture(art, fn):
    return textured((art.w, art.h), fn)


# ----------------------------------------------------------------------------- ornaments

def horde_end(geo):
    """Iron shoulder bracket with spikes, copper rim and rivets (old horde art: bevelled iron shoulders with
    rivets on the bar ends, rivets along the rails)."""
    p = PALETTE["horde"]
    box = geo["boxes"]["end_left"]
    w, h = box[2] - box[0], box[3] - box[1]
    oy = box[1]
    Y = lambda y: y - oy  # screen y -> local
    art = Art(w, h)
    iron = full_texture(art, lambda x, y: material("horde", "rail", x * 2, y * 2))
    dark = full_texture(art, lambda x, y: scale(material("horde", "rail", x * 2 + 40, y * 2), 0.6))
    # spikes behind the bracket
    for base_x, tip in ((10, (20, Y(744))), (30, (44, Y(750)))):
        m = poly(blank(w, h), [(base_x, Y(776)), tip, (base_x + 20, Y(776))])
        art.shape(m, iron, bevel=1.2, rim=p["copper"])
    # the bracket: post down the screen edge and an arm over the bar row
    outer = [(0, Y(770)), (126, Y(770)), (146, Y(782)), (126, Y(795)), (66, Y(795)), (54, Y(806)),
             (54, Y(866)), (0, Y(866))]
    art.shape(poly(blank(w, h), outer), iron, bevel=1.3, rim=p["copper"])
    # recessed panels with leather inlay
    inlay = full_texture(art, lambda x, y: material("horde", "leather", x * 3, y * 3))
    art.shape(poly(blank(w, h), [(8, Y(777)), (118, Y(777)), (130, Y(782)), (118, Y(788)), (8, Y(788))]),
              inlay, bevel=-0.9, outline=(14, 8, 6))
    art.shape(poly(blank(w, h), [(8, Y(800)), (44, Y(800)), (44, Y(858)), (8, Y(858))]), dark, bevel=-0.9)
    # crossed iron straps on the post
    for a, b in (((10, Y(804)), (42, Y(852))), ((42, Y(804)), (10, Y(852)))):
        art.shape(poly(blank(w, h), tapered([a, b], [2.4, 2.4])), iron, bevel=1.0, rim=p["copper"])
    for cx, cy in ((14, Y(782)), (38, Y(782)), (66, Y(782)), (94, Y(782)), (26, Y(828)),
                   (14, Y(862)), (40, Y(862))):
        art.dome(cx + 0.5, cy + 0.5, 3.1, p["rivet"])
    return art.result(), (w, h)


def horde_divider(geo, centre):
    p = PALETTE["horde"]
    box = geo["boxes"]["divider_top"](centre)
    w, h = box[2] - box[0], box[3] - box[1]
    ox, oy = box[0], box[1]
    X = lambda x: x - ox
    Y = lambda y: y - oy
    art = Art(w, h)
    iron = full_texture(art, lambda x, y: material("horde", "rail", x * 2 + 77, y * 2))
    plate = [(X(centre - 20), Y(855)), (X(centre + 20), Y(855)), (X(centre + 20), Y(861)), (X(centre + 8), Y(866)),
             (X(centre + 7), Y(866)), (X(centre + 7), Y(877)), (X(centre - 7), Y(877)), (X(centre - 7), Y(866)),
             (X(centre - 8), Y(866)), (X(centre - 20), Y(861))]
    art.shape(poly(blank(w, h), plate), iron, bevel=1.2, rim=p["copper"])
    art.dome(X(centre) + 0.5, Y(872) + 0.0, 2.9, p["rivet"])
    for dx in (-14, 14):
        art.dome(X(centre + dx) + 0.5, Y(859) + 0.0, 2.1, p["rivet"])
    return art.result(), (w, h)


def tauren_end(geo):
    """A bull horn rising from a carved wooden post, its base bound with a broad leather wrap laced in an X
    and pinned with two bone pins, a fringe of red and cream tassels down the post, a woven zigzag inlay
    (old tauren art: horn-like end, leather X-wrap, bone pins, hanging fringe, red/cream zigzag)."""
    p = PALETTE["tauren"]
    box = geo["boxes"]["end_left"]
    w, h = box[2] - box[0], box[3] - box[1]
    oy = box[1]
    Y = lambda y: y - oy
    art = Art(w, h)
    wood = full_texture(art, lambda x, y: mix(p["wood_dark"], p["wood_light"],
                                              0.18 + 0.62 * wood_grain(y * 2.5, x * 0.9, 256, 8)))
    # carved wooden post down the screen edge, a rounded head under the horn
    post = [(0, Y(800)), (30, Y(796)), (44, Y(804)), (46, Y(866)), (0, Y(866))]
    art.shape(poly(blank(w, h), post), wood, bevel=1.3, rim=p["wood_light"])
    # woven zigzag inlay across the post
    for top in (Y(836), Y(848)):
        zig = []
        for i in range(10):
            zig.append((3 + i * 4.4, top + (0 if i % 2 else 4)))
        for i in range(9, -1, -1):
            zig.append((3 + i * 4.4, top + (0 if i % 2 else 4) + 2.6))
        art.flat(poly(blank(w, h), zig), p["red"] if top == Y(836) else p["cream"], 235)
    # the horn: rises from the post head, sweeps right and hooks up at the tip
    centre = bezier((22, Y(806)), (20, Y(764)), (74, Y(744)), (128, Y(760)), 90)
    centre += bezier((128, Y(760)), (140, Y(764)), (148, Y(760)), (152, Y(748)), 20)[1:]
    n = len(centre) - 1
    widths = [max(0.7, 17.5 * (1 - i / n) ** 0.9) for i in range(n + 1)]
    horn_mask = poly(blank(w, h), tapered(centre, widths))

    def horn_colour(x, y):
        # nearest centre-line index gives the position along the horn: dark base -> ivory tip, growth rings
        best, idx = 1e9, 0
        for i in range(0, n + 1, 3):
            cx, cy = centre[i]
            d = (cx - x) ** 2 + (cy - y) ** 2
            if d < best:
                best, idx = d, i
        t = idx / n
        base = mix(p["wood_dark"], p["bone"], min(1.0, max(0.0, (t - 0.12) * 1.35)))
        ring = 0.9 + 0.1 * math.sin(t * 70)
        return scale(base, ring * (0.95 + 0.1 * value_noise(x, y, 2, None, 11)))
    art.shape(horn_mask, full_texture(art, horn_colour), bevel=1.5, outline=(42, 26, 14), rim=(255, 246, 222))
    # broad leather wrap around the horn base, edged with stitches
    seg = centre[4:30]
    wrap = poly(blank(w, h), tapered(seg, [widths[4 + i] + 2.2 for i in range(len(seg))]))
    leather = full_texture(art, lambda x, y: material("tauren", "leather", x * 3, y * 3))
    art.shape(wrap, leather, bevel=1.1, rim=(176, 124, 82), outline=(30, 16, 8))
    for i in range(5, 30, 3):
        (x, y), wd = centre[i], widths[i] + 0.6
        for side in (-1, 1):
            a, b = centre[max(0, i - 1)], centre[min(n, i + 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            ln = math.hypot(dx, dy) or 1
            sx, sy = x - dy / ln * wd * side, y + dx / ln * wd * side
            art.flat(ellipse(blank(w, h), (sx - 0.8, sy - 0.8, sx + 0.8, sy + 0.8)), (222, 192, 140), 230)
    # X lacing over the wrap
    cx, cy = centre[17]
    lace = full_texture(art, lambda x, y: scale(p["leather"], 0.7))
    for a, b in (((cx - 14, cy - 13), (cx + 12, cy + 14)), ((cx - 13, cy + 14), (cx + 14, cy - 13))):
        art.shape(poly(blank(w, h), tapered([a, b], [2.0, 2.0])), lace, bevel=0.9, rim=(200, 150, 100))
    # two bone pins through the wrap
    bone = full_texture(art, lambda x, y: p["bone"])
    for a, b in (((cx - 26, cy - 4), (cx + 6, cy - 19)), ((cx - 4, cy + 18), (cx + 26, cy + 4))):
        art.shape(poly(blank(w, h), tapered([a, b], [2.0, 1.6])), bone, bevel=1.2, outline=(88, 66, 40))
        art.dome(a[0], a[1], 2.4, p["bone"])
    # fringe: tassels hanging from the post head, swaying a little
    for i, x in enumerate((5, 10, 15, 20, 25, 30, 35, 40)):
        colour = p["red"] if i % 2 else p["cream"]
        top, bottom = Y(810), Y(831 if i % 3 else 828)
        line = [(x + 1.2 * math.sin(k / 3 + i), top + (bottom - top) * k / 6) for k in range(7)]
        strand = poly(blank(w, h), tapered(line, [1.15] * 7))
        art.shape(strand, full_texture(art, lambda xx, yy, c=colour: c), bevel=0.6, outline=(50, 28, 18),
                  outline_px=0.6)
        art.dome(x, top, 1.8, p["bone"] if i % 2 else p["red"])
    return art.result(), (w, h)


def tauren_divider(geo, centre):
    p = PALETTE["tauren"]
    box = geo["boxes"]["divider_top"](centre)
    w, h = box[2] - box[0], box[3] - box[1]
    ox, oy = box[0], box[1]
    X = lambda x: x - ox
    Y = lambda y: y - oy
    art = Art(w, h)
    wood = full_texture(art, lambda x, y: mix(p["wood_dark"], p["wood_light"], 0.25 + 0.6 * wood_grain(x * 4 + 50, y, 256, 9)))
    cap = [(X(centre - 17), Y(856)), (X(centre + 17), Y(856)), (X(centre + 12), Y(866)), (X(centre + 7), Y(866)),
           (X(centre + 7), Y(877)), (X(centre - 7), Y(877)), (X(centre - 7), Y(866)), (X(centre - 12), Y(866))]
    art.shape(poly(blank(w, h), cap), wood, bevel=1.2, rim=p["wood_light"])
    band = poly(blank(w, h), [(X(centre - 15), Y(859)), (X(centre + 15), Y(859)), (X(centre + 14), Y(862)),
                               (X(centre - 14), Y(862))])
    art.flat(band, p["red"], 235)
    for dx in (-9, -3, 3, 9):
        art.dome(X(centre + dx), Y(860.5), 1.3, p["cream"])
    art.dome(X(centre), Y(872), 2.6, p["bone"])
    return art.result(), (w, h)


ORNAMENTS = {"horde": (horde_end, horde_divider), "tauren": (tauren_end, tauren_divider)}


# ----------------------------------------------------------------------------- geometry, compositing, checks

def load_runtime():
    spec = importlib.util.spec_from_file_location("composition_parts", os.path.join(REPO, "Collection", "tests",
                                                                                    "composition", "parts.py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def plain(value):
    if hasattr(value, "items"):
        keys = list(value.keys())
        if keys and all(isinstance(k, int) for k in keys):
            return [plain(value[k]) for k in sorted(keys)]
        return {k: plain(v) for k, v in value.items()}
    return value


def placement(runtime, theme):
    lua = runtime.onyx_session(PRESET)
    g = lua.globals()
    g.TEST_theme = theme
    lua.execute("DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    comp = g.DevilForever_Composition
    assert comp.active and comp.partsShown
    return runtime.visible_parts(lua), plain(comp.surroundPlan), plain(comp.partsPlan)


def geometry(runtime, plan, surround):
    sizes = {k: v for k, v in hud_parts.load_parts()["sizes"][PRESET].items()}
    bounds = plan["bounds"]
    width, split = int(bounds["width"]), int(bounds["split"])
    joints = [float(j) for j in plan["joints"]]
    border, cap = sizes["border"], sizes["cap"]
    reach = 160  # end box width (fhd, appearance-29 §3-2)
    boxes = {
        "end_left": (0, int(bounds["top"]), reach, split + 3 * border),
        "end_right": (width - reach, int(bounds["top"]), width, split + 3 * border),
        "divider_top": lambda c: (int(round(c)) - 40, split - 10, int(round(c)) + 40, split + 3 * border),
    }
    items = runtime.GEOMETRY[PRESET]["items"]

    def inner(key):
        it = items[key]
        x1, y1 = int(it["x"]), int(-it["y"])
        return (x1 + border, y1 + border, x1 + int(it["width"]) - border, y1 + int(it["height"]) - border)
    first, last = runtime.GEOMETRY[PRESET]["visible"][0], runtime.GEOMETRY[PRESET]["visible"][-1]
    status = items["status"]
    forbidden = {
        "chat1 inner": inner("chat1"), "chat2 inner": inner("chat2"), "chat3 inner": inner("chat3"),
        "action inner": inner("action"), "minimap inner": inner("minimap"),
        "surround inner": (int(first["x1"]), int(first["y1"]), int(last["x2"]), int(last["y2"])),
        "status strip": (0, int(-status["y"]), width, int(-status["y"] + status["height"])),
    }
    outer = surround["groups"][0]["outer"]
    return {"sizes": sizes, "width": width, "split": split, "top": int(bounds["top"]), "joints": joints,
            "boxes": boxes, "forbidden": forbidden, "status_rows": int(status["height"]),
            "surround_outer": (outer["x1"], outer["y1"], outer["x2"], outer["y2"])}


def background(size, mode):
    image = Image.new("RGBA", size)
    draw = ImageDraw.Draw(image)
    base = (151, 186, 194) if mode == "light" else (32, 53, 67)
    for y in range(size[1]):
        colour = tuple(max(0, c - round(y / max(1, size[1]) * 25)) for c in base)
        draw.line((0, y, size[0], y), fill=colour + (255,))
    for x in range(-100, size[0], 180):
        draw.polygon(((x, size[1]), (x + 100, 20), (x + 210, size[1])),
                     fill=((92, 129, 102, 255) if mode == "light" else (22, 40, 34, 255)))
    return image


def compose(runtime, theme, placed, geo, parts, ornaments, base):
    """Frame parts, ornaments, Onyx buttons, surround on `base` (RGBA, screen rows from geo top)."""
    top = geo["top"]
    image = base.copy()
    frame_items = [p for p in placed if p["frame"] != "DevilForever_CompositionSurround"]
    ring_items = [p for p in placed if p["frame"] == "DevilForever_CompositionSurround"]
    order = {"BACKGROUND": 0, "BORDER": 1, "ARTWORK": 2}

    def paste(items):
        for p in sorted(items, key=lambda p: (order[p["layer"]], p["sublevel"])):
            art = parts.get(p["part"]) or shipped(theme, p["part"])
            piece = art.crop((0, 0, int(p["width"]), int(p["height"])))
            image.alpha_composite(piece, (int(p["x"]), int(p["y"]) - top))
    paste(frame_items)
    for item in ornaments:
        image.alpha_composite(item["image"], (item["box"][0], item["box"][1] - top))
    with Image.open(ONYX) as raw:
        normal = raw.convert("RGBA").crop((8, 8, 120, 120))
    pixels = runtime.GEOMETRY[PRESET]["pixels"]
    normal = normal.resize((pixels, pixels), Image.Resampling.BILINEAR)
    draw = ImageDraw.Draw(image)
    for row in runtime.GEOMETRY[PRESET]["visible"]:
        for index in range(12):
            x, y = int(row["x1"] + index * (pixels + 2)), int(row["y1"]) - top
            draw.rectangle((x, y, x + pixels - 1, y + pixels - 1), fill=(43, 53, 64, 255))
            image.alpha_composite(normal, (x, y))
    paste(ring_items)
    return image


def sample_path(path):
    """Repository-relative path when the output is inside the repository, else the absolute path."""
    try:
        rel = os.path.relpath(path, REPO)
    except ValueError:
        return path.replace(os.sep, "/")
    return path.replace(os.sep, "/") if rel.startswith("..") else rel.replace(os.sep, "/")


def seam_check(image, row, xs):
    """Left/right column difference at each seam x on `row` against 2 x median neighbour difference + 8."""
    px = image.load()
    diffs = [sum(abs(a - b) for a, b in zip(px[x, row], px[x + 1, row])) / 4.0 for x in range(image.width - 1)]
    ordered = sorted(diffs)
    median = ordered[len(ordered) // 2]
    limit = 2 * median + 8
    return {"row": row, "median": round(median, 2), "limit": round(limit, 2),
            "seams": {str(x): round(diffs[x - 1], 2) for x in xs}, "pass": all(diffs[x - 1] <= limit for x in xs)}


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", default=DEFAULT_OUT)
    args = parser.parse_args()
    out = os.path.abspath(args.out)
    runtime = load_runtime()
    manifest = {"schema": "devil-forever-ornaments/1", "note": "sample (Step 80 part 1): files under sample_file; "
                "file = the place they take when shipped", "themes": {}}
    report = {"preset": PRESET, "simulation": True, "themes": {}}
    for theme in THEMES:
        placed, surround, plan = placement(runtime, theme)
        geo = geometry(runtime, plan, surround)
        sizes = geo["sizes"]
        # frame parts
        parts = {
            "deck_fill": deck_part(theme, "deck_fill", geo),
            "deck_cap_left": deck_part(theme, "deck_cap_left", geo),
            "deck_cap_right": deck_part(theme, "deck_cap_right", geo),
            "deck_joint": joint_part(theme, geo),
            "rivet": rivet_part(theme),
            "band_fill": band_part(theme, "band_fill", geo),
            "band_cap_left": band_part(theme, "band_cap_left", geo),
            "band_cap_right": band_part(theme, "band_cap_right", geo),
        }
        for name in ("surround_corner_tl", "surround_corner_tr", "surround_corner_bl", "surround_corner_br",
                     "surround_edge_top", "surround_edge_bottom", "surround_edge_left", "surround_edge_right"):
            parts[name] = surround_part(theme, name)
        part_dir = os.path.join(out, "Parts", theme, PRESET)
        os.makedirs(part_dir, exist_ok=True)
        for name, art in parts.items():
            with open(os.path.join(part_dir, name + ".tga"), "wb") as fh:
                fh.write(hud_parts.tga_bytes(art))
        # ornaments
        end_fn, divider_fn = ORNAMENTS[theme]
        end_image, (ew, eh) = end_fn(geo)
        items = []
        orn_dir = os.path.join(out, "Ornaments", theme, PRESET)
        os.makedirs(orn_dir, exist_ok=True)
        box_left = geo["boxes"]["end_left"]
        box_right = geo["boxes"]["end_right"]
        right_image = end_image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        items.append({"anchor": "end_left", "image": end_image, "box": box_left, "point": (0, geo["split"])})
        items.append({"anchor": "end_right", "image": right_image, "box": box_right,
                      "point": (geo["width"], geo["split"])})
        for index, centre in enumerate(geo["joints"], 1):
            img, _ = divider_fn(geo, centre)
            items.append({"anchor": "divider%d_top" % index, "image": img, "box": geo["boxes"]["divider_top"](centre),
                          "point": (int(round(centre)), geo["split"])})
        entries, checks = [], []
        for item in items:
            # clip: the anti-aliased rim never reaches a rectangle the ornaments must not cover
            alpha = item["image"].getchannel("A")
            draw = ImageDraw.Draw(alpha)
            for rect in geo["forbidden"].values():
                draw.rectangle((rect[0] - item["box"][0], rect[1] - item["box"][1],
                                rect[2] - 1 - item["box"][0], rect[3] - 1 - item["box"][1]), fill=0)
            item["image"].putalpha(alpha)
            img = item["image"]
            w, h = img.size
            cw, ch = 1 << (w - 1).bit_length(), 1 << (h - 1).bit_length()
            canvas = Image.new("RGBA", (cw, ch))
            canvas.alpha_composite(img, (0, 0))
            path = os.path.join(orn_dir, item["anchor"] + ".tga")
            with open(path, "wb") as fh:
                fh.write(hud_parts.tga_bytes(canvas))
            x1, y1 = item["box"][0], item["box"][1]
            bbox = img.getchannel("A").getbbox()
            alpha = img.getchannel("A").load()
            overlap = {}
            for name, rect in geo["forbidden"].items():
                count = 0
                for y in range(max(rect[1], y1), min(rect[3], y1 + h)):
                    for x in range(max(rect[0], x1), min(rect[2], x1 + w)):
                        if alpha[x - x1, y - y1] > 0:
                            count += 1
                overlap[name] = count
            inside = bbox is None or (x1 + bbox[0] >= item["box"][0] and y1 + bbox[1] >= item["box"][1]
                                      and x1 + bbox[2] <= item["box"][2] and y1 + bbox[3] <= item["box"][3])
            entries.append({"anchor": item["anchor"], "file": "Themes/%s/Ornaments/%s/%s.tga" % (theme, PRESET, item["anchor"]),
                            "sample_file": sample_path(path),
                            "width": w, "height": h, "canvas": [cw, ch],
                            "offset": [x1 - item["point"][0], y1 - item["point"][1]]})
            checks.append({"anchor": item["anchor"], "box": list(item["box"]), "alpha_bbox_screen":
                           None if bbox is None else [x1 + bbox[0], y1 + bbox[1], x1 + bbox[2], y1 + bbox[3]],
                           "inside_box": inside, "forbidden_overlap": overlap})
        manifest["themes"][theme] = {PRESET: entries}
        # previews
        width = geo["width"]
        height = runtime.GEOMETRY[PRESET]["screen"][1]
        size = (width, height - geo["top"])
        for mode in ("light", "dark"):
            image = compose(runtime, theme, placed, geo, parts, items, background(size, mode))
            image.convert("RGB").save(os.path.join(out, "%s_%s_%s.png" % (theme, PRESET, mode)))
            if mode == "dark":
                crop = image.crop((0, 0, 240, size[1])).resize((960, size[1] * 4), Image.Resampling.NEAREST)
                crop.convert("RGB").save(os.path.join(out, "%s_%s_zoom4x_left_end.png" % (theme, PRESET)))
                c = int(round(geo["joints"][0]))
                crop = image.crop((c - 50, geo["split"] - geo["top"] - 30, c + 50, geo["split"] - geo["top"] + 40))
                crop.resize((400, 280), Image.Resampling.NEAREST).convert("RGB").save(
                    os.path.join(out, "%s_%s_zoom4x_divider1_top.png" % (theme, PRESET)))
        # measured checks
        clear = compose(runtime, theme, placed, geo, parts, items, Image.new("RGBA", size))
        frozen = {}
        for name in FROZEN:
            a, b = shipped(theme, name).getchannel("A").tobytes(), parts[name].getchannel("A").tobytes()
            frozen[name] = sum(1 for p, q in zip(a, b) if p != q)
        ref, new = shipped(theme, "band_fill"), parts["band_fill"]
        band_rows = [y for y in range(sizes["band"]) if ref.getpixel((0, y))[3] > 0]
        frozen["band_fill ribbon+rail rows"] = sum(1 for y in band_rows for x in range(256)
                                                   if ref.getpixel((x, y))[3] != new.getpixel((x, y))[3])
        body_rows = range(0, min(band_rows))
        body_zero = sum(1 for y in body_rows for x in range(256) if new.getpixel((x, y))[3] == 0) / (256 * len(body_rows))
        so = geo["surround_outer"]
        total = zero = 0
        ca = clear.load()
        for y in range(geo["top"], geo["split"] - (sizes["band"] - min(band_rows))):
            for x in range(width):
                if so[0] <= x < so[2] and so[1] <= y < so[3]:
                    continue
                total += 1
                zero += ca[x, y - geo["top"]][3] == 0
        status = {}
        for name in ("deck_fill", "deck_cap_left", "deck_cap_right"):
            art = parts[name]
            rows = range(sizes["deck"] - geo["status_rows"], sizes["deck"] - 1)
            lum = [luminance(art.getpixel((x, y))) for y in rows for x in range(art.width) if art.getpixel((x, y))[3] > 0]
            status[name] = round(max(lum) - min(lum), 2)
        cap = sizes["cap"]
        seams = [cap + 256 * k for k in range(0, (width - 2 * cap) // 256 + 1)] + [width - cap]
        rail_row = geo["split"] - geo["top"] + 2
        band_rail_row = geo["split"] - geo["top"] - 3
        corner = {}
        ring = parts
        for cname, ename, axis in (("surround_corner_tl", "surround_edge_top", "row"),
                                   ("surround_corner_tl", "surround_edge_left", "col")):
            b = sizes["border"]
            cimg, eimg = ring[cname], ring[ename]
            if axis == "row":
                cl = [cimg.getpixel((b - 1, y)) for y in range(b)]
                el = [eimg.getpixel((0, y)) for y in range(b)]
            else:
                cl = [cimg.getpixel((x, b - 1)) for x in range(b)]
                el = [eimg.getpixel((x, 0)) for x in range(b)]
            corner["%s vs %s" % (cname, ename)] = round(hud_parts.line_difference(cl, el), 2)
        report["themes"][theme] = {
            "alpha_changed_pixels_vs_shipped": frozen,
            "band_fill_body_alpha0_share": round(body_zero, 4),
            "upper_band_alpha0_share_after_ornaments": round(zero / total, 4),
            "status_zone_luminance_range": status,
            "seams_deck_top_rail": seam_check(clear, rail_row, seams),
            "seams_band_rail": seam_check(clear, band_rail_row, seams),
            "surround_corner_vs_edge_difference": corner,
            "ornaments": checks,
        }
        print("%s: frozen alpha diff %d, band body alpha0 %.3f, upper band alpha0 %.3f, status range %s, "
              "ornament forbidden overlap %d, inside boxes %s" % (
                  theme, sum(frozen.values()), body_zero, zero / total, status,
                  sum(sum(c["forbidden_overlap"].values()) for c in checks), all(c["inside_box"] for c in checks)))
    with open(os.path.join(out, "ornaments.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(manifest, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    with open(os.path.join(out, "report.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
