"""Pack the independently painted dwarf ornaments at their native resolutions."""
import numpy as np
from PIL import Image
from native_paint import Atlas, solid_box
from native_redraw import atlas_path, build_imagegen, pack_imagegen_preset


class DwarfAtlas(Atlas):
    def upright(self, width, height):
        post = self.cells["post"]
        box = solid_box(post)
        face = post.crop(box).convert("RGB")
        bands = {"fhd": [(17,36),(92,117),(257,280)],
                 "qhd": [(60,83),(171,195),(289,313)],
                 "uhd": [(51,73),(151,173),(253,275)]}[self.preset]
        stone = [(bands[0][1]+4, bands[1][0]-4),
                 (bands[1][1]+4, bands[2][0]-4),
                 (bands[2][1]+4, round(face.height*.86))]
        shaft = Image.new("RGB", (width,height))
        cursor = 0
        for i,(lo,hi) in enumerate(bands):
            thick = max(1,round((hi-lo)*width/face.width))
            start = round(height*(.2+.3*i))-thick//2
            src = stone[max(0,i-1)]
            rock = face.crop((0,src[0],face.width,src[1]))
            shaft.paste(rock.resize((width,start-cursor),Image.Resampling.LANCZOS),(0,cursor))
            strap = face.crop((0,lo,face.width,hi))
            shaft.paste(strap.resize((width,thick),Image.Resampling.LANCZOS),(0,start))
            cursor = start+thick
        rock = face.crop((0,stone[-1][0],face.width,stone[-1][1]))
        shaft.paste(rock.resize((width,height-cursor),Image.Resampling.LANCZOS),(0,cursor))
        self.record["operations"].append(dict(label="upright",operation="three-bronze-straps-and-granite",
                                             face_box=list(box),strap_rows=bands,stone_rows=stone))
        return np.asarray(shaft)

    def rivet(self, side):
        # A flush granite plug keeps the fixed rivet silhouette seated at the foot.
        stone = self.cells["status"]
        x,y = stone.width//2,stone.height//2
        box = (x-side, y-side, x+side, y+side)
        self.record["operations"].append(dict(label="rivet",operation="flush-granite-plug",source_cell="status",source_box=list(box)))
        return np.asarray(stone.crop(box).convert("RGB").resize((side,side),Image.Resampling.LANCZOS))


def pack_preset(theme, preset, chat):
    path = atlas_path(theme, preset)
    clamps = path.with_name(f"round3-{preset}-clamps.png") if preset in ("fhd","qhd") else None
    return pack_imagegen_preset(theme, preset, chat, atlas=DwarfAtlas(path, preset), shoulder_source=clamps)


if __name__ == "__main__":
    build_imagegen("dwarf", "#14110F", pack_preset=pack_preset)
