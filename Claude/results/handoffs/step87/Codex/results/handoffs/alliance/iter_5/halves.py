"""Fit the complementary upper and lower halves of a single sword over the preserved Alliance strips."""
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

        self.blade = None

    def coords(self, path):
        shape = curve(path)
        x, y = shape.T
        if self.blade == 'upper':
            x[:] = np.interp(x,[30,67,109,177,314,353],[39,79,111,176,276,316])
            y[:] = 116 - (46-y)*1.5
        if self.blade == 'lower':
            x[:] = np.interp(x,[30,77,108,361,416],[39,79,111,360,416])
            y[:] = 116 - (y-53)*1.435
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
    s.blade = 'upper'
    top = [(67,2),(78,10,92,14,111,15),(110,8),(125,21),
           (148,26),(144,18),(154,22),(158,19),(155,28),
           (177,30),(169,22),(314,30),(353,46)]
    jaw = [(109,46),(104,34,91,28,77,28),(50,28,46,45,45,54)]
    s.face(30,*top,*jaw,(30,50),(31,35),(56,25),(66,17))
    s.face(100,*top,(317,36),(188,35),(135,32),(78,16))
    s.face(147,(67,2),(78,10,92,14,111,15),(118,24),(83,15))
    s.face(86,(67,2),(69,19),(54,25),(67,30),(78,15))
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
    s.line(113,1,(67,3),(71,14),(55,26))
    s.ridge((68,3),(74,13),(87,14,121,28,151,30),(313,34),(330,40),
            (114,41),(104,29,92,24,77,24),(63,24,51,30,45,38),shade=161,width=.9)
    s.line(237,1,(314,31),(316,35),(349,45))
    s.line(103,1.6,(110,45),(102,31,93,28,78,28))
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

def lower(s):
    # The narrow steel around the circular cutout widens into a swept foot.
    s.blade = 'lower'
    rim = [(108,53),(373,53),(399,53,404,53,416,53)]
    belly = [(416,53),(394,74,381,84,363,87),(222,87,125,94,77,118)]
    arc = [(44,52),(45,91,101,89,111,60),(108,54)]
    s.face(32,(30,44),*arc,*rim[1:],*belly[1:],(61,105),(30,88))
    s.face(82,(30,79),(63,98),(77,101),(77,118),(54,101),(28,90))
    s.face(105,*belly,(77,100),(140,79,254,76,361,76),(383,74,397,60,416,53))
    s.face(136,(77,118),(77,100),(118,86),(112,95),(85,110))
    s.face(158,(361,76),(386,74,395,58,416,53),(394,74,381,84,363,87))
    s.face(113,*rim,(383,62),(119,64))
    s.face(175,(108,54),(178,54),(153,63),(119,64))
    s.face(87,(367,54),(400,53),(383,62),(362,63))
    s.face(46,(38,46),(33,94,100,102,119,63),(390,61),
           (382,72,376,77,361,77),(240,76,137,83,77,100),(45,87),(30,78))
    s.face(72,(40,48),(42,96,103,92,115,61),(108,54),(111,60),
           (100,88,46,90,43,52))
    s.line(216,1.3,*rim)
    s.line(210,1,(413,54),*belly[1:])
    s.line(144,1.2,(77,117),(62,105),(29,89))
    s.line(144,1.1,(77,116),(77,101),(62,94))
    s.line(225,1.15,(361,77),(363,86))
    s.ridge((38,46),(33,94,100,102,119,63),(388,61),(415,53),shade=173)
    s.ridge((31,78),(54,92),(71,99),(77,100),
            (137,83,240,76,361,77),(379,77,382,70,389,61),shade=186)
    s.line(188,1.15,(108,54),(119,63))
    s.line(162,.9,(44,52),(45,91,101,89,111,60))
    if s.small:
        s.line(202,2.5,*rim)
        s.line(161,1.9,*belly)
        s.scroll((128,80),(137,61,181,67,198,74),(224,84,252,65,237,65),weight=4)
        s.scroll((250,72),(289,58,339,85,353,64),weight=4)
    else:
        s.scroll((62,84),(72,87,63,97,76,95),(90,93,93,83,109,82),weight=2.4)
        s.scroll((131,76),(112,73,135,54,156,75),weight=2.7)
        s.scroll((143,65),(180,60,193,82,157,81),weight=3.2)
        s.scroll((221,78),(207,78,217,61,235,67),(256,80,268,71,260,63),weight=3.1)
        s.scroll((263,73),(290,82,302,62,280,63),weight=2.45)
        s.scroll((309,75),(323,59,345,80,352,70),(355,63,347,64,343,65),weight=2.5)
        s.scroll((349,63),(359,62,366,71,353,76),weight=2.6)
        s.scroll((357,63),(372,64,366,75,360,76),weight=2.2)



def mount(s,left):
    # The grip and pommel continue behind the pillar. Only a half guard and
    # the shoulder of the blade lie on the visible side of the grip axis.
    s.blade = None
    s.face(38,(-13,88),(17,86),(37,69),(52,85),(50,102),
           (45,107),(45,117),(-13,117))
    s.face(75,(16,88),(37,69),(36,84),(23,94))
    s.face(122,(37,69),(53,86),(43,88),(36,84))
    s.face(77,(43,88),(53,86),(46,115),(39,115))
    s.line(179,1.4,(14,90),(37,69),(53,86))
    s.line(233,1.2,(37,70),(36,83),(44,88))
    s.ridge((17,98),(36,83),(43,88),(38,115),shade=157,width=1.25)
    if not s.small:
        s.scroll((29,111),(23,87,44,93,33,101),weight=2.1)
    s.face((61,37,18),(-13,91),(5,89),(32,113),(30,117),(-13,117))
    s.face((158,103,49),(-11,91),(4,91),(30,115),(-11,115))
    s.face((93,58,25),(-11,96),(5,95),(22,115),(-11,115))
    s.face((199,149,74),(-11,98),(3,99),(20,115),(-11,115))
    s.face((44,27,19),(-11,104),(1,103),(14,115),(-11,115))
    s.line((255,220,152),1.2,(-10,92),(4,91),(29,114))
    s.line((255,208,124),1.1,(-10,99),(3,99),(20,115))
    if left:
        back = [(-10,78),(-1,55),(21,54),(19,68),(24,76),(31,77),
                (21,88),(9,73),(-1,72)]
        s.face(35,*back)
        s.face(92,(-10,78),(-1,55),(21,54),(11,63),(1,64))
        s.face(145,(21,54),(19,68),(11,63))
        s.face(79,(11,63),(30,80),(24,84),(9,70),(0,69))
        s.line(211,1.35,*back[:5])
        s.line(171,1,(-10,78),(1,64),(11,63),(21,54))
        s.line(182,1,(11,63),(25,78))
        # Join the short tooth to the socket without a floating metal island.
        s.face(41,(37,87),(57,78),(78,68),(80,87),(59,98),(45,111))
        s.face(84,(47,84),(63,75),(78,70),(76,78),(56,88))
        s.line(186,1.3,(47,84),(63,75),(78,70))
        s.ridge((36,84),(47,92),(60,83,68,82,78,82),shade=153)
    else:
        gold_hook(s)
    # Negative space follows the exposed portion of the round blade throat.
    if left:
        arch = [(46,116),(47,81,98,80,111,116)]
        lip = [(40,116),(40,73,102,72,117,116)]
    else:
        arch = [(46,116),(46,64,101,60,114,106),(111,116)]
        lip = [(40,116),(40,55,103,51,121,103),(111,116)]
    s.face(46,*lip,*curve(arch)[::-1])
    s.face((0,0,0,0),*arch,(111,121),(46,121))
    s.line(95,2.0,*arch)
    s.ridge(*lip,shade=167,width=1.2)


def gold_hook(s):
    # A recurved gold quillon turns toward the hidden grip. Three steel
    # teeth crown the outside while the inside curves back into the socket.
    for x,y,r in [(4,44,10),(22,40,15),(38,49,23)]:
        s.face(34,(x-r*.55,y+6),(x,y-r),(x+r*.41,y+5))
        s.face(109,(x-r*.55,y+6),(x,y-r),(x-.9,y+3))
        s.line(209,1.1,(x-r*.55,y+6),(x,y-r),(x+.5,y+3))
    edge = [(-13,53),(-2,39),(5,43),(10,37),(23,36),(28,41),(38,39),
            (44,48),(49,61),(55,67),(46,72),(27,80,25,94,15,96),
            (16,86,32,71,29,64),(18,55,6,52,-1,52),(-5,58)]
    s.face((48,29,15),*edge)
    s.face((148,92,33),*edge[:10],(31,64),(15,52),(3,47),(-1,44))
    s.face((227,176,82),(-12,53),(-2,39),(6,45),(0,48))
    s.face((99,57,22),(0,48),(8,43),(27,43),(43,53),(48,66),
           (38,55,21,49,0,48))
    s.face((201,138,51),(-12,53),(0,47),(26,48,38,53,48,66),
           (31,65,19,49,-1,52),(-5,57))
    s.face((110,66,20),(0,48),(27,50,40,58,48,66),(31,61),(13,52))
    s.face((180,119,42),(30,62),(53,67),(45,72),(25,83),(16,94),(26,75))
    s.face((238,186,92),(50,67),(54,68),(28,78,27,92,16,95),(29,75))
    s.line((255,222,140),1.25,*edge[:10])
    s.line((246,204,107),1.6,(-12,53),(0,47),(26,48,38,53,48,66),(53,67))
    s.line((255,231,150),1.3,(52,69),(28,79,27,92,16,95))
    s.line((128,76,21),1.25,(-2,40),(0,47),(-5,57))
    s.line((192,129,48),1.2,(10,41),(27,38,38,52,42,55))
    s.line((255,225,130),1.1,(26,47),(33,49),(37,53))


def soften(t):
    t = np.clip(t,0,1)
    return t*t*(3-2*t)


def glint(dx, scale):
    return np.exp(-.5*(dx/scale)**2)


def clipped(a):
    return np.clip(np.rint(a),0,255).astype(np.uint8)


def plate(left, small=False):
    s = Steel(small)
    if left:
        upper(s)
    else:
        lower(s)
    mount(s,left)
    # Light comes from upper left on both sides. Hold the recesses darker
    # than the burnished edges and let broad reflections cross the facets.
    size = ((WIDTH+LAP)*2,HEIGHT*2)
    tile = np.array(s.surface.resize(size,Image.Resampling.BOX))
    y,x = np.indices(tile.shape[:2],dtype=float)
    y = (y+.5)*.5
    x = (x+.5)*.5 - LAP
    side = -1 if left else 1
    rng = np.random.default_rng(281 if left else 911)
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
    cold += .23*glint(p-(325 if left else 180),10)
    cold += .38*glint(p-(209 if left else 359),2.4)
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


def apply_plate(view, tile, span, base, top, overlap):
    # Recast the former blade reflection above the rail. Protect the native
    # continuous highlight and all panel work beneath the attachment.
    stop = base+round((HEIGHT-115)*(base-top)/115)
    region = view[top:stop,-span-overlap:]
    y,x = np.indices(region.shape[:2])
    u = (x-overlap+.5)*WIDTH/span
    v = (y+.5)*115/(base-top)
    pigment = region[...,:3].astype(float)
    wall = (u < 0) & (v<115)
    weight = soften((v-20)/8)
    lut = np.interp(u,[-14,-11,-7,-5,-2,-.6],[51,50,56,80,39,31])
    lut -= 22*soften((v-95)/20)
    pigment[wall] += ((lut[...,None] - pigment)*weight[...,None])[wall]
    region[...,:3] = clipped(pigment)
    region[(u>=0) & (v<115)] = 0
    foot = (v>=115) & (u>=0)
    shadow = 31+6*glint(v-115,2)
    fade = soften((122-v)/3) * soften(u/8)
    pigment += ((shadow[...,None]-pigment)*fade[...,None])*.89
    region[foot,:3] = clipped(pigment[foot])
    scaled = tile.resize((region.shape[1],region.shape[0]),Image.Resampling.LANCZOS)
    scaled = scaled.copy()
    scaled.paste((0,0,0,0),(0,base-top,scaled.width,scaled.height))
    art = np.array(scaled)
    socket = (u<0) & (v>81)
    art[socket,3] = clipped(art[...,3]*soften((u+14)/6))[socket]
    painted = np.array(Image.alpha_composite(Image.fromarray(region),Image.fromarray(art)))
    # Retain only a soft reflection below each still-visible blade section.
    a = painted[base-top-2,:,3].astype(float)/255
    a = np.convolve(np.pad(a,(4,4),mode="edge"),np.ones(9)/9,mode="valid")
    edge = painted[base-top:,:,:3]
    amount = glint(np.arange(edge.shape[0]), max(1,edge.shape[0]*.46))
    edge[:] = clipped(edge+amount[:,None,None]*a[None,:,None]*11)
    painted[painted[...,3]<5] = 0
    region[:] = painted


def prior(name):
    with ZipFile(HERE/'before.zip') as z:
        return np.array(Image.open(BytesIO(z.read(SPEC[name]['return_file']))))


def compact(tile):
    # Give the throat enough width to register as a circle at native size.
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
    for left, view in [(True,out[:,::-1]),(False,out)]:
        if name == 'fhd':
            tile = compact(plate(left,small=True))
            region = view[top:base,-span:]
            region[:] = 0
            post = view[70:base,-span-overlap:-span,:3]
            y = np.arange(post.shape[0])
            blend = soften(y/8)*soften((len(y)-y)/6)
            post[:] = clipped(post+(np.array([82,54,36])[None,:,None]-post)*blend[:,None,None])
            apply_plate(view,tile,span,base,base-27,overlap)
            # Fade the old arch reflection into the new point of contact.
            under = view[base+1:base+4,-span:,:3]
            dx = np.arange(span)-11
            seat = np.array([35,34,30])[:,None] - 9*glint(dx,3.0)
            under[:] = clipped(under*.18 + seat[...,None]*.82)
        else:
            tile = plate(left)
            apply_plate(view,tile,span,base,top,overlap)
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
    bound = span+{'uhd':14,'qhd':8,'fhd':3}[name]
    beyond = base+{'uhd':7,'qhd':5,'fhd':4}[name]
    delta = np.any(old!=out,axis=2)
    lengths = []
    for left,side in [(True,out[:,::-1]),(False,out)]:
        piece = side[top:base,-span:,:].astype(int)
        solid = piece[...,3] > 127
        length = int(np.where(solid)[1].max()+1)
        lengths.append(length)
        # Check the straight blade beyond the intentional undercut tooth.
        section = solid[:,int(span*.43):length-1]
        assert np.all(section[-1])
        assert np.all(np.diff(section.astype(int),axis=0)>=0)
        assert np.all(solid.any(axis=0)[:length])
        gold = (piece[...,0]-piece[...,2]>55) & solid
        assert np.any(gold[:int((base-top)*.75)]) != left
    assert .69 < lengths[0]/lengths[1] < .81
    assert lengths[1] >= span*.96
    print(name,'upper/lower',lengths)
    print(name,'changed',delta.sum(),'opaque',ring.sum(),'openings',len(p['openings']))
    delta[top:beyond,:bound] = False
    delta[top:beyond,-bound:] = False
    assert not delta.any()


if __name__ == '__main__':
    for name in sys.argv[1:]:
        image = render(name)
        validate(name,image)
        target = ROOT/'alliance-output'/SPEC[name]['return_file']
        Image.fromarray(image).save(target)
        assert np.array_equal(np.asarray(Image.open(target)),image)
        print(target.name,target.stat().st_size)
