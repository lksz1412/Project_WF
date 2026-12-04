"""Extract and register original same-preset ImageGen atlas pixels; never paint decoration."""
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

CELL_NAMES = ("left", "right", "rail", "status", "post", "rivet")


def runs(mask):
    values = np.flatnonzero(mask)
    return np.split(values, np.flatnonzero(np.diff(values) != 1)+1) if len(values) else []


def foreground_components(image):
    mask = np.asarray(image)[:, :, 3] >= 200
    parents, spans, previous = [], [], []
    def root(index):
        while parents[index] != index:
            parents[index] = parents[parents[index]]
            index = parents[index]
        return index
    for y, row in enumerate(mask):
        current = []
        for run in runs(row):
            left, right = int(run[0]), int(run[-1])+1
            index = len(parents)
            parents.append(index)
            spans.append((left, y, right, y+1))
            for old in previous:
                a, _, b, _ = spans[old]
                if a <= right and b >= left:
                    parents[root(index)] = root(old)
            current.append(index)
        previous = current
    groups = {}
    for index, box in enumerate(spans):
        group = groups.setdefault(root(index), dict(box=list(box), pixels=0, spans=[]))
        old = group["box"]
        group["box"] = [min(old[0],box[0]), min(old[1],box[1]), max(old[2],box[2]), max(old[3],box[3])]
        group["pixels"] += box[2]-box[0]
        group["spans"].append(box)
    result = []
    width,height = image.size
    for group in groups.values():
        x1,y1,x2,y2=group["box"]
        touches = sum((x1==0,y1==0,x2==width,y2==height))
        fill=group["pixels"]/((x2-x1)*(y2-y1))
        border = touches>=3 or ((x2-x1>=width*.98 or y2-y1>=height*.98) and fill<.10)
        if group["pixels"]>=100 and min(x2-x1,y2-y1)>=4 and not border:
            group["id"]=len(result)
            result.append(group)
    if not result:
        raise ValueError("no isolated foreground components in generated atlas")
    return result


def component_overlap(component, box):
    x1,y1,x2,y2=box
    return sum(max(0,min(right,x2)-max(left,x1)) for left,y,right,_ in component["spans"] if y1<=y<y2)


def mapped_component(components, region):
    found=max(components,key=lambda comp:component_overlap(comp,region))
    if not component_overlap(found,region):
        raise ValueError("cell mapping contains no foreground component: "+str(region))
    box=found["box"]
    if not (region[0]<=box[0] and region[1]<=box[1] and box[2]<=region[2] and box[3]<=region[3]):
        raise ValueError(f"cell mapping clips a foreground component: region={region}, component={box}")
    return found


def automatic_cells(components, size):
    width,height=size
    bars=[comp for comp in components if comp["box"][2]-comp["box"][0]>width*.5 and
          (comp["box"][2]-comp["box"][0])/(comp["box"][3]-comp["box"][1])>=3 and comp["box"][0]<width*.2]
    if len(bars)<2:
        raise ValueError("cannot identify two horizontal material strips; supply .cells.json")
    rail,status=sorted(bars,key=lambda comp:comp["box"][1])[-2:]
    bars=[rail,status]
    remaining=[comp for comp in components if comp not in bars]
    posts=[comp for comp in remaining if (comp["box"][3]-comp["box"][1])/(comp["box"][2]-comp["box"][0])>1.4 and
           (comp["box"][0]+comp["box"][2])/2>width*.6]
    if len(posts)!=1:
        raise ValueError("cannot uniquely identify generated upright; supply .cells.json")
    post=posts[0]
    studs=[comp for comp in remaining if comp is not post and (comp["box"][0]+comp["box"][2])/2>width*.75 and
           comp["box"][1]>rail["box"][1] and .5<(comp["box"][2]-comp["box"][0])/(comp["box"][3]-comp["box"][1])<2]
    if len(studs)!=1:
        raise ValueError("cannot uniquely identify generated rivet; supply .cells.json")
    upper=[comp for comp in remaining if comp is not post and comp is not studs[0] and comp["box"][1]<rail["box"][1]]
    wide=sorted((comp for comp in upper if comp["box"][2]-comp["box"][0]>width*.65),key=lambda comp:comp["box"][1])
    if len(wide)==2:
        left,right=[wide[0]],[wide[1]]
    else:
        left=[comp for comp in upper if (comp["box"][0]+comp["box"][2])/2<width/2]
        right=[comp for comp in upper if (comp["box"][0]+comp["box"][2])/2>=width/2]
    if not left or not right:
        raise ValueError("missing separate original shoulder islands; supply .cells.json")
    return dict(left=max(left,key=lambda comp:comp["pixels"]),right=max(right,key=lambda comp:comp["pixels"]),
                rail=rail,status=status,post=post,rivet=studs[0])


def isolated_component(image, component):
    x1,y1,x2,y2=component["box"]
    x1,y1,x2,y2=max(0,x1-2),max(0,y1-2),min(image.width,x2+2),min(image.height,y2+2)
    core=np.zeros((y2-y1,x2-x1),dtype="uint8")
    for left,y,right,_ in component["spans"]:
        core[y-y1,left-x1:right-x1]=255
    allowance=np.asarray(Image.fromarray(core).filter(ImageFilter.MaxFilter(5)))>0
    pixels=np.array(image.crop((x1,y1,x2,y2)))
    other_core=(pixels[:,:,3]>=200)&(core==0)
    pixels[(pixels[:,:,3]<8)|~allowance|other_core]=0
    return Image.fromarray(pixels),(x1,y1,x2,y2)


def solid_box(image, threshold=230):
    """Largest all-opaque source rectangle, using a histogram scan of every row."""
    mask = np.asarray(image)[:, :, 3] >= threshold
    heights = np.zeros(mask.shape[1], dtype=int)
    best, area = None, 0
    for y, row in enumerate(mask):
        heights = np.where(row, heights+1, 0)
        stack = []
        for x, value in enumerate(np.append(heights, 0)):
            start = x
            while stack and stack[-1][1] > value:
                left, height = stack.pop()
                if height*(x-left) > area:
                    area = height*(x-left)
                    best = (left, y-height+1, x, y+1)
                start = left
            if not stack or stack[-1][1] < value:
                stack.append((start, int(value)))
    if best is None:
        raise ValueError("atlas cell has no solid source face")
    return tuple(map(int, best))


def uniform(image, scale, records, label):
    size = tuple(max(1, round(value*scale)) for value in image.size)
    records.append(dict(label=label, source_size=list(image.size), uniform_scale=scale,
                        output_size=list(size), rounding_error=[size[i]-image.size[i]*scale for i in (0, 1)]))
    return image.resize(size, Image.Resampling.LANCZOS)


def periodic(image, period, records, label):
    pixels = np.asarray(image.convert("RGB"))
    repeated = max(1, (period+pixels.shape[1]-1)//pixels.shape[1])
    pixels = np.tile(pixels, (1, repeated, 1))
    candidates = []
    for x in range(pixels.shape[1]-period+1):
        window = pixels[:, x:x+period].astype(float)
        quarters = [float((q @ [.299, .587, .114]).mean()) for q in np.array_split(window, 4, axis=1)]
        candidates.append((max(quarters)-min(quarters), x))
    span, start = min(candidates)
    result = pixels[:, start:start+period].astype(float).copy()
    reach = min(8, period//4)
    edge = (result[:, 0]+result[:, -1])/2
    for x in range(reach):
        weight = (1-(x+.5)/reach)**2
        result[:, x] = result[:, x]*(1-weight)+edge*weight
        result[:, -1-x] = result[:, -1-x]*(1-weight)+edge*weight
    result = np.uint8(np.clip(np.rint(result), 0, 255))
    quarters = [float((q @ [.299, .587, .114]).mean()) for q in np.array_split(result.astype(float), 4, axis=1)]
    span = max(quarters)-min(quarters)
    if span > 24:
        raise ValueError(f"{label}: generated strip has no acceptable four-quarter lighting ({span:.2f})")
    records.append(dict(label=label, operation="native-window-and-wrap-seam-blend", native_window_x=start,
                        native_period=period, source_copies=repeated, seam_blend_columns=reach, quarter_brightness=quarters))
    return result


def join_status_material(tile, source_width, start, records):
    """Remove the painted end faces where a straight swatch wraps inside the tile."""
    width = tile.shape[1]
    phase = (np.arange(width) + start) % source_width
    margin = min(12, max(5, round(source_width * .04)))
    end_face = np.minimum(phase, source_width-1-phase) < margin
    # The original tile-edge blend also samples its first and last columns.
    if end_face[0] or end_face[-1]:
        end_face[:8] = end_face[-8:] = True
    light = tile @ [.2126, .7152, .0722]
    near = np.median([np.roll(light, dx, axis=1) for dx in (-4,-3,-2,2,3,4)], axis=0)
    strength = np.abs(np.median(light-near, axis=0))
    result = tile.copy()
    intervals = []
    for first in np.flatnonzero(end_face & ~np.roll(end_face, 1)):
        length = int(np.flatnonzero(~np.roll(end_face, -first))[0])
        columns = (first+np.arange(length)) % width
        if strength[columns].max() < 3:
            continue
        # Continue the same painted rows from both sides, including their hems.
        # The cosine blend has zero slope where it rejoins the unmodified grain.
        distance = np.arange(1, length+1)
        mix = ((1-np.cos(np.pi*distance/(length+1)))/2)[None,:,None]
        left = tile[:, (first-distance) % width]
        right = tile[:, (first+2*length-distance) % width]
        result[:, columns] = np.rint(left*(1-mix)+right*mix).astype(np.uint8)
        intervals.append(dict(first=int(first), count=length))
    records.append(dict(label="status", operation="remove-painted-swatch-ends",
                        fitted_source_width=source_width, native_window_x=start,
                        source_margin=margin, repaired_world_phases=intervals))
    return result


class Atlas:
    def __init__(self, path, preset, cells=None):
        self.path, self.preset = Path(path), preset
        with Image.open(self.path) as source:
            self.image = source.convert("RGBA")
        self.record = dict(preset=preset, source=str(self.path), source_sha256=hashlib.sha256(self.path.read_bytes()).hexdigest(),
                           raw_source_size=list(self.image.size), method="original-ImageGen-atlas-extraction", cells={}, operations=[])
        components=foreground_components(self.image)
        required=tuple(CELL_NAMES if cells is None else cells)
        sidecar=self.path.with_suffix(".cells.json")
        regions={}
        if sidecar.is_file():
            regions=json.loads(sidecar.read_text(encoding="utf-8-sig"))
            if not isinstance(regions,dict) or any(name not in regions for name in required):
                raise ValueError("cell mapping must define all requested islands: "+str(sidecar))
            chosen={}
            for name in required:
                region=regions[name]
                if not (isinstance(region,list) and len(region)==4 and all(isinstance(value,int) for value in region) and
                        0<=region[0]<region[2]<=self.image.width and 0<=region[1]<region[3]<=self.image.height):
                    raise ValueError("invalid source cell rectangle: "+name)
                chosen[name]=mapped_component(components,region)
            self.record["cell_mapping"]=dict(file=str(sidecar),sha256=hashlib.sha256(sidecar.read_bytes()).hexdigest())
        elif required==("left","right") and (len(components)==2 or self.path.stem.endswith("-shoulders") or
             sum(comp["box"][2]-comp["box"][0]>self.image.width*.65 for comp in components)==2):
            candidates=components if len(components)==2 else [comp for comp in components if comp["box"][2]-comp["box"][0]>self.image.width*.65]
            wide=sorted(candidates,key=lambda comp:comp["box"][1])
            if len(wide)!=2 or wide[0]["box"][3]>wide[1]["box"][1]:
                raise ValueError("cannot identify two separate full-width shoulder rows; supply .cells.json")
            split=(wide[0]["box"][3]+wide[1]["box"][1])//2
            regions=dict(left=[0,0,self.image.width,split],right=[0,split,self.image.width,self.image.height])
            chosen={name:mapped_component(components,regions[name]) for name in required}
            self.record["layout"]="two-shoulders-stacked-full-width-rows"
            self.record["row_separator_y"]=split
        else:
            detected=automatic_cells(components,self.image.size)
            chosen={name:detected[name] for name in required}
            self.record["layout"]="six-global-foreground-components"
        if len({comp["id"] for comp in chosen.values()})!=len(chosen):
            raise ValueError("different cell names selected the same foreground component")
        self.cells={}
        for name,component in chosen.items():
            art,box=isolated_component(self.image,component)
            self.cells[name]=art
            self.record["cells"][name]=dict(source_box=list(box),component_box=component["box"],component_id=component["id"],
                                             component_pixels=component["pixels"],size=list(art.size),mapping_region=regions.get(name),
                                             core_alpha_threshold=200,antialias_margin=2,isolated_component=True)

    def strip(self, name, height, period, *, join_status=False):
        art = self.cells[name]
        box = solid_box(art)
        face = art.crop(box)
        self.record["operations"].append(dict(label=name, operation="opaque-source-face-crop", source_box_in_cell=list(box)))
        fitted = uniform(face, height/face.height, self.record["operations"], name)
        operations = self.record["operations"]
        result = periodic(fitted, period, operations, name)
        if join_status:
            return join_status_material(result, fitted.width, operations[-1]["native_window_x"], operations)
        return result

    def shoulder(self, side, width, height, border, solid_socket=False, seat_socket=False, keep_inner_detail=False):
        art = self.cells[side]
        alpha = np.asarray(art)[:, :, 3]
        candidates = range(round(art.width*.60), art.width) if side == "left" else range(0, round(art.width*.40))
        faces = []
        for x in candidates:
            face=alpha[:,x]
            if solid_socket:
                cut_width=x+1 if side=="left" else art.width-x
                reach=max(1,int(np.ceil(3*cut_width/width)))
                neighborhood=alpha[:,max(0,x-reach+1):x+1] if side=="left" else alpha[:,x:min(art.width,x+reach)]
                face=neighborhood.min(axis=1)
            spans = runs(face >= 230)
            if len(spans) == 1:
                faces.append((len(spans[0]), x))
        if not faces:
            raise ValueError(f"{self.path}: {side} shoulder has no uninterrupted solid socket column")
        if keep_inner_detail:
            minimum = max(border*art.width/width, .55*max(length for length, _ in faces))
            sound = sorted((x for length, x in faces if length >= minimum), reverse=side=="left")
            for column in sound:
                lo, hi = (0,column+1) if side=="left" else (column, art.width)
                native_height = max(1,round(art.height*width/(hi-lo)))
                if native_height > height+4:
                    continue
                test = art.crop((lo,0,hi,art.height)).resize((width,native_height),Image.Resampling.LANCZOS)
                edge = np.asarray(test)[max(0,native_height-height):, -1 if side=="left" else 0, 3]
                contact = runs(edge>=230)
                if len(contact)==1 and len(contact[0])>=border:
                    break
            else:
                raise ValueError(f"{self.path}: no broad attachment face at native scale")
        else:
            _, column = max(faces, key=lambda item: (item[0], item[1] if side == "left" else -item[1]))
        box = (0, 0, column+1, art.height) if side == "left" else (column, 0, art.width, art.height)
        cut = art.crop(box)
        scale = width/cut.width
        scaled_height = max(1, round(cut.height*scale))
        trim = max(0, scaled_height-height)
        if trim > 4:
            raise ValueError(f"{self.path}: {self.preset} {side} shoulder needs refit: width-uniform {width}x{scaled_height} exceeds {width}x{height} by {trim} rows; supply a properly proportioned original same-preset shoulder sheet")
        fitted = uniform(cut, scale, self.record["operations"], "shoulder-"+side)
        if trim:
            fitted = fitted.crop((0, trim, width, scaled_height))
        if seat_socket:
            contact = np.flatnonzero(np.asarray(fitted)[:, -1 if side=="left" else 0, 3] >= 230)
            if not contact.size:
                raise ValueError(f"{self.path}: empty inner attachment after native sizing")
            fitted = fitted.crop((0,0,width,int(contact[-1])+1))
        canvas = Image.new("RGBA", (width, height))
        canvas.alpha_composite(fitted, (0, height-fitted.height))
        contact = runs(np.asarray(canvas)[:, -1 if side == "left" else 0, 3] >= 230)
        if len(contact) != 1 or len(contact[0]) < border:
            raise ValueError(f"{self.path}: fitted {side} socket is not one solid native contact face")
        self.record["operations"].append(dict(label="shoulder-"+side, operation="uniform-fit-and-square-inner-cut", source_box_in_cell=list(box),
                                              native_size=[width, height], top_edge_trim=trim, transparent_top_margin=height-fitted.height,
                                              focal_source_copies=1, contact_rows=[int(contact[0][0]), int(contact[0][-1])+1]))
        return canvas

    def upright(self, width, height):
        art = self.cells["post"]
        middle = art.crop((0, art.height//3, art.width, 2*art.height//3))
        box = solid_box(middle)
        shaft = middle.crop(box)
        fitted = uniform(shaft, width/shaft.width, self.record["operations"], "upright-shaft")
        source = np.asarray(fitted.convert("RGB"))
        pixels = np.tile(source, ((height+len(source)-1)//len(source), 1, 1))[:height]
        self.record["operations"].append(dict(label="upright-shaft", operation="native-shaft-row-repeat", source_box_in_middle=list(box),
                                              native_size=[width, height], source_rows=len(source)))
        return pixels

    def finial(self, location, width, height):
        art = self.cells["post"]
        box = (0, 0, art.width, round(art.height*.25)) if location == "top" else (0, round(art.height*.78), art.width, art.height)
        cut = art.crop(box)
        found = cut.getchannel("A").getbbox()
        if found is None:
            raise ValueError("missing generated upright " + location)
        cut = cut.crop(found)
        fitted = uniform(cut, min(width/cut.width, height/cut.height), self.record["operations"], "upright-"+location)
        canvas = Image.new("RGBA", (width, height))
        canvas.alpha_composite(fitted, ((width-fitted.width)//2, height-fitted.height if location == "foot" else 0))
        self.record["operations"].append(dict(label="upright-"+location, operation="generated-upright-end-crop", source_box_in_cell=list(box), trim_box=list(found)))
        return canvas

    def rivet(self, side):
        art = self.cells["rivet"]
        length = min(art.size)
        x, y = (art.width-length)//2, (art.height-length)//2
        cut = art.crop((x, y, x+length, y+length))
        return np.asarray(uniform(cut, side/length, self.record["operations"], "rivet").convert("RGB"))
