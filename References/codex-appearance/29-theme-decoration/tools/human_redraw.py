"""Pack the three independently painted limestone watchtower atlases."""
from native_paint import Atlas
from native_redraw import atlas_path, build_imagegen, pack_imagegen_preset


def pack_preset(theme, preset, chat):
    atlas = Atlas(atlas_path(theme, preset), preset)
    cloth = atlas.cells["status"]
    top, bottom = {"fhd": (23,108), "qhd": (26,125), "uhd": (31,120)}[preset]
    # The status bar uses the indigo cloth and its two gold hems inside the stone moulding.
    box = (0, top, cloth.width, bottom)
    atlas.cells["status"] = cloth.crop(box)
    atlas.record["operations"].append(dict(label="status", operation="cloth-and-gold-hems", source_box_in_cell=list(box)))
    return pack_imagegen_preset(theme, preset, chat, atlas=atlas)


if __name__ == "__main__":
    build_imagegen("human", "#101A2A", pack_preset=pack_preset)
