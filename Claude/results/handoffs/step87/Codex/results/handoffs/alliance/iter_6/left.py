"""Draw a free upper blade heel and separate left guard on the archived Alliance frame."""
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
SPEC = json.loads((ROOT / 'alliance-input/spec.json').read_text(encoding='utf-8'))['presets']
S = 6
LAP = 14
WIDTH = 417
HEIGHT = 122


def curve(path):
    points = []
    for node in path:
        if len(node) == 2:
            points.append(node)
        else:
            a, b, c = np.reshape(node, (3, 2))
            origin = np.array(points[-1])
            for t in np.linspace(0, 1, 45)[1:]:
                v = 1-t
                points.append(tuple(v**3*origin + 3*v*v*t*a + 3*v*t*t*b + t**3*c))
    return np.array(points, dtype=float)


class Steel:
    def __init__(self, small=False):
        self.small = small
        self.surface = Image.new('RGBA', ((WIDTH+LAP)*S, HEIGHT*S))
        self.draw = ImageDraw.Draw(self.surface)

        self.blade = False

    def coords(self, path):
        shape = curve(path)
        x, y = shape.T
        if self.blade:
            x[:] = np.interp(x,[30,67,109,177,314,353],[39,79,111,176,276,316])
            y[:] = 116 - (46-y)*1.5
        return [tuple(p) for p in np.rint((shape+(LAP, 0))*S).astype(int)]

    def face(self, col, *path):
        self.draw.polygon(self.coords(path), fill=rgb(col))

    def line(self, col, size, *path):
        self.draw.line(self.coords(path), fill=rgb(col), width=round(S*size), joint='curve')

    def ridge(self, *path, shade=175, width=1.15):
        self.line(22, width+1.9, *path)
        self.line(78, width+1.1, *path)
        self.line(shade, width, *path)

    def scroll(self, *path, weight=3):
        pts = curve(path)
        tangent = np.gradient(pts, axis=0)
        tangent /= np.linalg.norm(tangent,axis=1,keepdims=True)
        normal = tangent[:,::-1] * [-1,1]
        t = np.linspace(0,1,len(pts))
        half = weight*(np.sin(np.pi*t)**.56) * (.65+.32*np.cos(2*np.pi*t-.9))
        half *= 1+.45*np.abs(tangent[:,1])
        def stroke(color, a, b, offset):
            near = pts + (a*half)[:,None]*normal + offset
            far = pts + (b*half)[:,None]*normal + offset
            self.face(color,*near,*far[::-1])
        stroke(12, -1.5, 1.5, (.5,1.1))
        stroke(72, -1, 1, (0,0))
        stroke(125, -.92, .34, (0,0))
        stroke(209, -.99, -.60, (0,0))


def rgb(col):
    if isinstance(col, int):
        return (col, col, min(255, col+int(min(col, 50)*.09)))
    return col


def upper(s):
    # A hooked, stepped back and a single straight cutting edge.
    s.blade = True
    top = [(67,2),(78,10,92,14,111,15),(110,8),(125,21),
           (148,26),(144,18),(154,22),(158,19),(155,28),
           (177,30),(169,22),(314,30),(353,46)]
    jaw = [(109,46),(104,35,89,28,63,31)]
    s.face(30,*top,*jaw,(65,14))
    s.face(100,*top,(317,36),(188,35),(135,32),(78,16))
    s.face(147,(67,2),(78,10,92,14,111,15),(118,24),(83,15))
    s.face(40,(67,2),(65,14),(63,31),(73,24),(74,13))
    s.face(74,(67,2),(65,14),(63,31),(66,30),(70,13))
    s.face(101,(63,31),(75,23),(89,23,108,33,115,40),(109,46),
           (101,35,89,28,63,31))
    s.face(64,(63,31),(75,25),(90,26,104,34,109,46),(99,35,90,29,63,31))
    s.face(59,(110,8),(117,24),(125,21))
    s.face(157,(110,8),(114,23),(118,24))
    s.face(169,(144,18),(154,22),(155,28))
    s.face(68,(169,22),(186,31),(177,30))
    s.face(169,(314,30),(353,46),(317,39))
    s.face(106,(109,46),(115,40),(317,38),(353,46))
    s.face(149,(109,46),(115,40),(149,40),(129,46))
    s.face(46,(69,18),(72,13),(126,28),(181,31),(314,34),(330,40),
           (117,42),(108,30,95,24,77,24))
    s.line(215,1.1,*top)
    s.line(181,.95,(110,45.5),(352,45.5))
    s.line(146,1.15,(67,3),(65,14),(63,31))
    s.line(203,1.1,(64,30),(73,24),(73,13),(67,3))
    s.ridge((68,3),(74,13),(87,14,121,28,151,30),(313,34),(330,40),
            (114,41),(104,29,92,23,74,24),(73,13),shade=161,width=.9)
    s.line(237,1,(314,31),(316,35),(349,45))
    s.line(103,1.6,(110,45),(102,34,91,28,63,31))
    if s.small:
        s.line(196,2,(112,45),(347,45))
        s.line(157,1.8,(184,28),(314,32))
        s.scroll((116,38),(125,23,157,46,180,34),(196,27,211,32,220,39),weight=3.4)
    else:
        s.scroll((77,24),(71,13,90,14,99,25),(111,37,121,23,102,23),weight=1.6)
        s.scroll((104,29),(118,42,139,25,150,38),(155,42,161,35,154,33),weight=1.8)
        s.scroll((162,32),(172,33,179,40,183,36),(185,34,182,32,179,32),weight=1.7)
        s.scroll((216,39),(220,32,237,30,239,39),weight=1.9)
        s.scroll((235,33),(244,33,247,36,248,40),weight=1.55)
        s.scroll((258,38),(263,30,298,43,305,36),weight=1.8)

def guard(s):
    s.blade = False
    # The guard point rises from the back of the gold half socket. Its
    # outward face stops at the grip axis, clear of the short blade.
    back = [(-10,78),(-1,55),(21,54),(17,66),(23,79),(18,86),
        (21,88),(9,73),(-1,72)]
    s.face(35,*back)
    s.face(92,(-10,78),(-1,55),(21,54),(11,63),(1,64))
    s.face(145,(21,54),(17,66),(11,63))
    s.face(79,(11,63),(23,80),(19,84),(9,70),(0,69))
    s.line(211,1.35,*back[:5])
    s.line(171,1,(-10,78),(1,64),(11,63),(21,54))
    s.line(182,1,(11,63),(20,77))
    s.face(35,(-13,88),(11,85),(21,72),(36,100),(34,117),(-13,117))
    s.face(67,(13,85),(21,72),(21,89),(15,96))
    s.face(144,(21,72),(36,100),(30,100),(22,90))
    s.face(94,(30,100),(36,100),(34,117),(29,117))
    s.face(48,(13,98),(21,89),(30,100),(29,117))
    s.line(178,1.25,(13,85),(21,72),(36,100),(34,117))
    s.line(232,1.15,(21,73),(22,89),(30,100),(36,100))
    s.ridge((13,97),(21,89),(29,100),(28,116),shade=160)
    if not s.small:
        s.scroll((24,110),(16,96,30,98,26,104),weight=1.7)
    s.face((61,37,18),(-13,91),(5,89),(32,113),(30,117),(-13,117))
    s.face((158,103,49),(-11,91),(4,91),(30,115),(-11,115))
    s.face((93,58,25),(-11,96),(5,95),(22,115),(-11,115))
    s.face((199,149,74),(-11,98),(3,99),(20,115),(-11,115))
    s.face((44,27,19),(-11,104),(1,103),(14,115),(-11,115))
    s.line((255,220,152),1.2,(-10,92),(4,91),(29,114))
    s.line((255,208,124),1.1,(-10,99),(3,99),(20,115))


def glint(dx, scale):
    return np.exp(-.5*(dx/scale)**2)


def clipped(a):
    return np.clip(np.rint(a),0,255).astype(np.uint8)


def plate(small=False):
    s = Steel(small)
    upper(s)
    guard(s)
    # Keep the upper-left light of the original drawing. Hold the recesses darker
    # than the burnished edges and let broad reflections cross the facets.
    size = ((WIDTH+LAP)*2,HEIGHT*2)
    tile = np.array(s.surface.resize(size,Image.Resampling.BOX))
    y,x = np.indices(tile.shape[:2],dtype=float)
    y = (y+.5)*.5
    x = (x+.5)*.5 - LAP
    side = -1
    rng = np.random.default_rng(281)
    brush = rng.normal(size=tile.shape[:2])
    for length, amount in [(12,1.0),(50,.7),(140,.5)]:
        field = rng.normal(size=(size[1]//(length//3),size[0]//length))
        brush += np.asarray(Image.fromarray(field.astype('f')).resize(size))*amount
    # Thin diagonal polishing marks over larger streaks of reflected light.
    p = x + side*.73*y
    flecks = np.interp(p,np.arange(-150,560),rng.normal(size=710))
    broad = np.interp(p,np.arange(-150,560,10),rng.normal(size=71))
    cold = np.interp(x,[-14,13,32,65,85,124,182,250,310,362,417],
                         [.7,1.09,.86,1.13,.93,1.17,.85,1,.86,1,1.08])
    cold += (.13*broad + .052*flecks + .04*brush)
    cold += .37*glint(x-77,4)*glint(y-47,17)
    cold += .32*glint(x-45,2.6)*glint(y-88,16)
    cold += .23*glint(p-325,10)
    cold += .38*glint(p-209,2.4)
    cold += .28*glint(x-360,2.3)
    cold += .21*glint(x-315,1.25)
    cold -= .3*glint(y-116,5)
    face = tile[...,:3].astype(float)
    metal = face[...,0] == face[...,1]
    cold = np.where(metal,cold,.94+.02*brush+.09*broad)
    face = face*cold[...,None] + (brush*1.7)[...,None]
    face[metal] *= [.992,1,1.015]
    tile[...,:3] = clipped(face)
    tile[tile[...,3]==0] = 0
    return Image.fromarray(tile)


def prior(name):
    with ZipFile(HERE/'before.zip') as z:
        return np.array(Image.open(BytesIO(z.read(SPEC[name]['return_file']))))


def compact(tile):
    # Reserve several clear columns for the air between guard and blade.
    y,x = np.indices((29*10,50*10),dtype=float)
    u = np.interp((x+.5)/10,[0,3,8,19,25,42,50],
                  [-14,0,38,112,174,353,417])
    v = np.interp((y+.5)/10,[0,8,16,27,29],[0,45,77,115,122])
    src = np.asarray(tile)[(2*v).astype(int),(2*(u+LAP)).astype(int)]
    patch = Image.fromarray(src).resize((50,29),Image.Resampling.LANCZOS)
    a = np.array(patch)
    a[...,:3] = clipped((a[...,:3].astype(float)-64)*1.24+68)
    return Image.fromarray(a)


def render(name):
    out = prior(name)
    p = SPEC[name]
    span = p['ring']['outer'][0]
    base = p['ring']['inner'][3] - p['canvas']['origin_on_screen'][1]
    top = p['ornaments'][0]['y'] - p['canvas']['origin_on_screen'][1]
    overlap = {'uhd':14,'qhd':8,'fhd':3}[name]
    if name == 'fhd':
        top = base-27
        tile = compact(plate(small=True))
    else:
        tile = plate()
    h = base-top
    scaled = tile.resize((span+overlap,h+round((HEIGHT-115)*h/115)),Image.Resampling.LANCZOS)
    # Keep all four channels of the archived pillar, rail and right side.
    left = np.array(scaled)[:h,overlap:][:,::-1]
    left[left[...,3]<5] = 0
    # Do not propagate subpixel filter changes beyond the blade heel.
    start = int(np.ceil(.60*span))
    out[top:base,start:span] = left[:,start:]
    return out

def validate(name,out):
    p = SPEC[name]
    old = prior(name)
    source = np.array(Image.open(ROOT/'alliance-input'/p['return_file']))
    assert old.shape == out.shape == source.shape and out.dtype == np.uint8
    y0 = p['canvas']['origin_on_screen'][1]

    def zone(box):
        l,t,r,b = box
        return np.s_[t-y0:b-y0,l:r]

    for box in [p['ring']['inner'],*p['openings'].values()]:
        assert np.array_equal(source[zone(box)],out[zone(box)])
    ring = np.zeros(source.shape[:2],dtype=bool)
    ring[zone(p['ring']['outer'])] = True
    ring[zone(p['ring']['inner'])] = False
    assert np.all(out[ring,3]==255)
    span = p['ring']['outer'][0]
    base = p['ring']['inner'][3]-y0
    top = p['ornaments'][0]['y']-y0
    change = np.any(old!=out,axis=2)
    y,x = np.where(change)
    assert y.max() < base and y.min()>=top and x.max() < span
    assert x.min() >= span*.60
    assert np.array_equal(out[ring],old[ring])
    assert np.array_equal(out[base:],old[base:])
    assert np.array_equal(out[:,span:],old[:,span:])
    # Count complete transparent columns between the two contours. Thin
    # antialiased boundary pixels count as ink, even where alpha equals 1.
    center = {'uhd':365,'qhd':190,'fhd':39}[name]
    def clear_run(a):
        occupied = np.flatnonzero(a[:base,:span,3].any(axis=0))
        if center in occupied:
            return (center,center)
        return (int(occupied[occupied<center][-1])+1,int(occupied[occupied>center][0]))
    previous = clear_run(old)
    gap = clear_run(out)
    assert gap[1]-gap[0] >= {'uhd':28,'qhd':12,'fhd':2}[name]
    print(name,'changed',len(y),'bounds',(int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)),
          'opaque ring',int(ring.sum()),'openings',len(p['openings']))
    print('full-height transparent columns',previous,'to',gap)
    if name=='uhd':
        proof = np.s_[157:167,364:381,3]
        assert np.all(old[proof]==255) and np.all(out[proof]==0)
        print('proof area',out[proof].size,'pixels, alpha 255 to 0')


if __name__ == '__main__':
    for name in sys.argv[1:]:
        image = render(name)
        validate(name,image)
        target = ROOT/'alliance-output'/SPEC[name]['return_file']
        Image.fromarray(image).save(target)
        assert np.array_equal(np.asarray(Image.open(target)),image)
        print(target.name,target.stat().st_size)
