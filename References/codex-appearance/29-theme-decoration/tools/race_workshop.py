"""Register per-resolution painted shoulders, posts and material swatches in the native HUD."""
import hashlib
import json
import numpy as np
from PIL import Image, ImageFilter

import native_redraw as native
from chat_top_rail import horizontal_corners
from native_paint import Atlas, runs, solid_box


class WorkshopAtlas(Atlas):
    def __init__(self, path, preset):
        self.path, self.preset = path,preset
        with Image.open(path) as source:
            source = source.convert("RGBA")
        self.record = dict(preset=preset,source=path.relative_to(native.ROOT).as_posix(),
            source_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),raw_source_size=list(source.size),
            method="native ImageGen sketch-to-render, registered from this resolution's original",cells={},operations=[])
        layout = json.loads(path.with_suffix(".cells.json").read_bytes())
        self.cells = {}
        for name,rect in layout.items():
            cell = source.crop(rect)
            a = np.array(cell.getchannel("A"))
            # Keep partially transparent paint near the object, including smoke
            # and feather tips, without the generator's distant matte residue.
            near = np.asarray(Image.fromarray((a>=36).astype("uint8")*255).filter(ImageFilter.MaxFilter(9)))>0
            a[(a<8)|~near]=0
            cell.putalpha(Image.fromarray(a))
            bounds=cell.getbbox()
            if not bounds:
                raise ValueError(f"{path} has an empty {name} window")
            self.cells[name]=cell.crop(bounds)
            box=[rect[0]+bounds[0],rect[1]+bounds[1],rect[0]+bounds[2],rect[1]+bounds[3]]
            self.record["cells"][name]=dict(source_box=box,guide_window=rect)
        post=self.cells["post"]
        self.post_box=solid_box(post,210)
        self.post=post.crop(self.post_box).convert("RGB")

    def strip(self,name,height,period,*,join_status=False):
        result=super().strip(name,height,period,join_status=join_status)
        if name=="rail":
            # Low-frequency scratches on a 64-texel loop become conspicuous
            # at screen width. Retain the painted cross section and fine tooth.
            rgb=result.astype(float)
            mean=rgb.mean(axis=1,keepdims=True)
            result=np.rint(mean+(rgb-mean)*.23).astype("uint8")
            self.record["operations"].append(dict(label=name,operation="reduce longitudinal grain contrast on fixed rail tile",retained_contrast=.23))
        if name=="status":
            geometry=native.GEOM[self.preset]
            cap,w=geometry["part_sizes"]["cap"],geometry["screen"][0]
            columns=(np.arange(cap),np.arange(w-cap,w)%period,np.arange(period))
            for gain in (1.,.95,.90,.85,.80,.75,.70):
                candidate=np.rint(result*gain).astype("uint8")
                c=candidate.astype(float)/255
                linear=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
                luminance=linear@[.2126,.7152,.0722]
                if all(1.05/(np.percentile(luminance[:,cols],95)+.05)>=4.55 for cols in columns):
                    result=candidate
                    break
            self.record["operations"].append(dict(label=name,operation="set painted material exposure for white status text",rgb_gain=gain))
        return result

    def upright(self,width,height):
        self.record["operations"].append(dict(label="upright",source_box_in_cell=list(self.post_box),
            operation="fit full painted pillar once from crown to foot",output_size=[width,height]))
        return np.asarray(self.post.resize((width,height),Image.Resampling.LANCZOS))

    def rivet(self,side):
        # The fixed round stud takes its material from the native pillar painting.
        swatch=self.post.crop((self.post.width//4,self.post.height//8,3*self.post.width//4,
                               self.post.height//8+self.post.width//2))
        return np.asarray(swatch.resize((side,side),Image.Resampling.LANCZOS))

    def mount(self,side,width,height,clearance,border):
        image=self.cells[side]
        if side=="right":
            image=image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        ox,oy,ex,ey=image.getchannel("A").point(lambda a:255 if a>=32 else 0).getbbox()
        image=image.crop((ox,oy,ex,ey))
        # Find a clean vertical cut through the back of the mounting foot.
        # The outer handle and the top silhouette remain complete.
        best=None
        for cut in range(image.width,max(1,int(.68*image.width)),-max(1,image.width//250)):
            h=max(1,round(width*image.height/cut))
            art=image.crop((0,0,cut,image.height)).resize((width,h),Image.Resampling.LANCZOS)
            ink=np.asarray(art)[:,-1,3]
            spans=runs(ink>=230)
            if len(spans)!=1 or len(spans[0])<1:
                continue
            end=int(spans[0][-1])+1
            loss=h-end
            if end>clearance or loss>max(3,round(.16*h)):
                continue
            score=abs(end-height)*.45 + loss*1.2 + (image.width-cut)*width/image.width
            if best is None or score<best[0]:
                best=(score,art.crop((0,0,width,end)),cut,loss)
        if best is None:
            raise ValueError(f"{self.path}/{side}: no fitting mounting foot")
        _,art,cut,loss=best
        if side=="right":
            art=art.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        self.record["operations"].append(dict(label="shoulder-"+side,operation="native isotropic fit and cut at mounting surface",
            source_cell=side,source_width=image.width,cut_at_oriented_x=cut,output_size=list(art.size),
            lower_contact_trim=loss,intended_height=height))
        return art


def jambs(parts,atlas,g):
    b,period=g["border"],g["part_sizes"]["edge"]
    front=atlas.post
    for side in ("left","right"):
        # An entire carving, including a band or knot, fits on the vertical tile.
        y0=round(front.height*(.05 if side=="left" else .48))
        y1=min(front.height,y0+round(front.height*.51))
        panel=front.crop((0,y0,front.width,y1)).resize((b,period),Image.Resampling.LANCZOS)
        face=np.array(panel)
        name="surround_edge_"+side
        corner="surround_corner_t"+side[0]
        joint=np.asarray(parts[corner])[b-1,:b,:3]
        for k in range(3):
            blend=(k/3)**1.5
            for y in (k,period-1-k):
                face[y]=np.rint(joint*(1-blend)+face[y]*blend)
        # The bottom-most jamb pixel turns into the horizontal Dominos rail.
        length=g["desired_surround_inner"][3]-g["desired_surround_inner"][1]
        end=(int(length)-1)%period
        if 0<end<period-1:
            face[end]=np.rint((face[end-1].astype(float)+face[end+1])/2)
        raw=np.array(parts[name])
        raw[:period,:b,:3]=face
        parts[name]=Image.fromarray(raw)
        atlas.record["operations"].append(dict(label=name,source_cell="post",source_rows=[y0,y1],
                                               displayed_tile_size=[b,period],native_shaft_height=int(length)))
    horizontal_corners(parts,g)


def pack(theme,preset,chat,width,height):
    g=native.GEOM[preset]
    path=native.atlas_path(theme,preset).with_name(f"r322-{preset}-paint.png")
    atlas=WorkshopAtlas(path,preset)
    x1,y1,x2,y2=map(int,g["desired_surround_outer"])
    top,split=g["surface_bounds"]["top"],g["surface_bounds"]["split"]
    rail=g["ribbon"][1]
    corners={}
    for side in ("left","right"):
        art=atlas.mount(side,width,height,rail-y1+g["border"],g["border"])
        canvas=Image.new("RGBA",(x1,split-y1))
        x=x1-art.width if side=="left" else 0
        canvas.alpha_composite(art,(x,rail-y1-art.height))
        corners[side]=canvas
    result=native.pack_imagegen_preset(theme,preset,chat,atlas=atlas,corners=corners)
    jambs(result["parts"],atlas,g)
    return result
