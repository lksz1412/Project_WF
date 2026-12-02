"""Native-resolution brushwork for cut metal, masonry, wood and inlay.

Coordinates on a fitting run from the screen edge to its socket. Only coverage
masks are supersampled. Colour, texture, wear and lighting are painted anew
on the physical pixel grid of each side of each preset.
"""
import math
import zlib

import numpy as np
from PIL import Image, ImageColor, ImageDraw, ImageFilter


def seed_for(*parts):
    return zlib.crc32("/".join(map(str, parts)).encode("utf-8"))


def bezier(start, control1, control2, end, count=28):
    points = []
    for t in np.linspace(0, 1, count):
        s = 1 - t
        points.append(tuple(s**3*a + 3*s*s*t*b + 3*s*t*t*c + t**3*d
                            for a, b, c, d in zip(start, control1, control2, end)))
    return points


def oval(cx, cy, rx, ry, sides=40, angle=0):
    return [(cx + rx * math.cos(t + angle), cy + ry * math.sin(t + angle))
            for t in np.linspace(0, math.tau, sides, endpoint=False)]


class Painting:
    """A local physical-pixel canvas with a directional, textured relief brush."""

    def __init__(self, width, height, preset, seed, colours, *, right=False):
        self.w, self.h, self.preset = width, height, preset
        self.right = right
        self.colours = colours
        self.rng = np.random.default_rng(seed)
        self.image = Image.new("RGBA", (width, height))
        self.y, self.x = np.mgrid[:height, :width].astype(float)
        self.grit = self.rng.normal(0, 1, (height, width))
        self.phase = self.rng.uniform(0, math.tau, 6)
        self.cloud = self.clouds(2.1) * .58 + self.clouds(6.8) * .42
        self.scale = {"fhd": .62, "qhd": .84, "uhd": 1.0}[preset]
        self.swatches = {}

    def clouds(self, radius):
        raw = self.rng.normal(128, 34, (self.h, self.w)).clip(0, 255).astype("uint8")
        blur = np.asarray(Image.fromarray(raw).filter(ImageFilter.GaussianBlur(radius)), dtype=float)
        return (blur - blur.mean()) / max(1., blur.std())

    def point(self, p):
        u, v = p
        return (1 - u if self.right else u) * self.w, v * self.h

    def material(self, colour):
        if colour in self.swatches:
            return self.swatches[colour]
        value, kind = self.colours.get(colour, (colour, "enamel"))
        base = np.array(ImageColor.getrgb(value), dtype=float)
        x, y, ph = self.x, self.y, self.phase
        w = self.cloud
        if kind == "metal":
            facet = np.sin(.081*x + .143*y + ph[0] + .28*w)
            scuff = np.maximum(0, np.cos(.36*y-.12*x+ph[1]+.5*w) - .89) * 49
            light = 5.5*w + 2.5*self.grit + 5*facet + scuff
        elif kind == "stone":
            vein = np.maximum(0, np.cos(.07*x+.14*y+ph[2]+w*.9)-.94)
            light = 6.4*w + 4.9*self.grit - 70*vein + 2*np.sin(x*.066+y*.11)
        elif kind == "wood":
            grain = .48*y + 1.4*np.sin(.037*x + ph[0]) + .59*w
            light = 8*w + 3*self.grit + 5*np.sin(grain) - 9*np.maximum(0,np.cos(grain*1.8)-.4)
        elif kind == "leather":
            light = 6*w + 3.8*self.grit + 2.6*np.sin(x*.92 + y*.58 + w)
        elif kind in ("cloth", "rope"):
            light = 4*w + 2*self.grit + 3*np.cos((x+y*.7)*2.5) + 2*np.cos((x*.6-y)*2)
        elif kind in ("leaf", "bone"):
            light = 4*w + 1.5*self.grit + 4*np.sin(.14*y+.035*x+ph[1])
        else:
            light = 3*w + 1.7*self.grit
        paint = base + light[..., None]*[1.02, .94, .86]
        self.swatches[colour] = paint
        return paint

    def mark(self, points, colour, width=None, bevel=1.6, relief=1.0):
        if len(points) < (3 if width is None else 2):
            return
        aa = 3
        mask = Image.new("L", (self.w*aa, self.h*aa))
        pen = ImageDraw.Draw(mask)
        coords = [(round(x*aa),round(y*aa)) for x,y in map(self.point, points)]
        if width is None:
            pen.polygon(coords, fill=255)
        else:
            pen.line(coords, fill=255, width=max(1,round(width*aa)), joint="curve")
        mask = mask.resize((self.w,self.h),Image.Resampling.BOX)
        if mask.getbbox() is None:
            return
        shade = self.material(colour)
        if bevel:
            # Surface normals from two inset shoulders create a narrow lip and
            # a wider bevel, including where a curved facet meets another face.
            accum = np.zeros((self.h,self.w))
            for radius, gain in ((max(.55,bevel*.34),44),(max(.85,bevel*.94),71)):
                field = np.asarray(mask.filter(ImageFilter.GaussianBlur(radius)),dtype=float)/255
                pad = np.pad(field,1,mode="edge")
                nx = pad[1:-1,2:] - pad[1:-1,:-2]
                ny = pad[2:,1:-1] - pad[:-2,1:-1]
                accum += (nx*.43 + ny*.96)*radius*gain
            shade = shade + (accum*relief)[...,None]*[1.03,.99,.92]
        plate = Image.fromarray(np.uint8(np.clip(shade, 0, 255))).convert("RGBA")
        plate.putalpha(mask)
        self.image.alpha_composite(plate)

    def face(self, points, colour, bevel=2.5, relief=1):
        self.mark(points,colour,bevel=bevel*self.scale,relief=relief)

    def stroke(self, points, colour, width=1.5, bevel=0):
        self.mark(points,colour,width=max(.65,width*self.scale),bevel=bevel*self.scale)

    def rect(self, x1,y1,x2,y2, colour, bevel=1.5):
        self.face([(x1,y1),(x2,y1),(x2,y2),(x1,y2)],colour,bevel)

    def bolt(self, u, v, radius, colour, sides=40, slotted=False):
        # radius is physical pixels on this fitting, preserving a round head.
        rx, ry = radius/self.w, radius/self.h
        self.face(oval(u,v,rx,ry,sides,math.pi/8),"#292421",1)
        self.face(oval(u,v,rx*.79,ry*.79,sides,math.pi/8),colour,max(1,radius*.75),1.3)
        if radius>=2.5:
            self.stroke([(u-rx*.36,v-ry*.42),(u-rx*.04,v-ry*.6)],"#cbba91",1)
        if slotted:
            self.stroke([(u-rx*.48,v+ry*.26),(u+rx*.44,v-ry*.24)],"#302e2a",max(1,radius*.27))

    def curve(self, p0,p1,p2,p3,colour,width=1.5,bevel=0):
        self.stroke(bezier(p0,p1,p2,p3),colour,width,bevel)

    def leaf(self, base, tip, bulge, colour, vein):
        bx,by=base
        tx,ty=tip
        mx,my=(bx+tx)*.5,(by+ty)*.5
        dx,dy=bulge
        top=bezier(base,(mx+dx,my+dy),(tx+dx*.64,ty+dy*.64),tip)
        back=bezier(tip,(mx-dx,my-dy),(bx-dx*.45,by-dy*.45),base)
        self.face(top+back,colour,2)
        self.curve(base,(mx+dx*.18,my+dy*.18),(tx+dx*.1,ty+dy*.1),tip,vein,1)
