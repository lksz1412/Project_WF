"""Measure each delivered ornament page against the actual protected rectangles."""
import numpy as np
from PIL import Image

from native_redraw_verify import ornament_position, proposal_records


def flat_blocks(rgba, visible):
    """Count every sliding 10 by 5 window with one visible RGB colour."""
    h,w=visible.shape
    if h<5 or w<10:
        return 0
    colours=rgba[:,:,:3].astype(np.int32)
    code=(colours[:,:,0]<<16)|(colours[:,:,1]<<8)|colours[:,:,2]
    rows=visible[:,:w-9].copy()
    for offset in range(1,10):
        rows &= visible[:,offset:offset+w-9] & (code[:,offset:offset+w-9]==code[:,:w-9])
    windows=rows[:h-4].copy()
    for offset in range(1,5):
        windows &= rows[offset:offset+h-4] & (code[offset:offset+h-4,:w-9]==code[:h-4,:w-9])
    return int(windows.sum())



def runtime_entries(appearance, theme):
    """Read the generated addon table with the same Lua version as the layout tests."""
    from lupa import lua51

    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute((appearance/"OrnamentsData.lua").read_text(encoding="utf8"))
    registered = lua.globals().DevilForever_OrnamentsData["themes"][theme]
    result = {}
    for preset in ("fhd","qhd","uhd"):
        rows = registered[preset] if registered is not None else None
        entries = []
        for i in range(1,len(rows)+1 if rows is not None else 1):
            row = rows[i]
            entry = {key:row[key] for key in ("anchor","width","height")}
            entry["file"] = row["file"].replace(chr(92),"/")
            for key in ("offset","canvas"):
                entry[key] = [row[key][1],row[key][2]]
            for key in ("sublevel","layer"):
                if row[key] is not None:
                    entry[key] = row[key]
            entries.append(entry)
        result[preset] = entries
    return result


def check_runtime_joins(theme, appearance, geometry, manifest, folder, fingerprints):
    from native_redraw_verify import ROOT, digest, runtime

    path = appearance/"OrnamentsData.lua"
    fingerprints[path.relative_to(ROOT).as_posix()] = digest(path.read_bytes())
    registered = runtime_entries(appearance,theme)
    passed = True
    rows = {}
    for preset,g in geometry.items():
        expected = [dict(e) for e in manifest[preset]]
        for proposal in proposal_records(theme,preset,g,folder):
            side = proposal["side"]
            rel = f"Themes/{theme}/Ornaments/{preset}/join_{side}.tga"
            w,h = proposal["width"],proposal["height"]
            canvas = [1<<(w-1).bit_length(),1<<(h-1).bit_length()]
            anchor_x = 0 if side=="left" else g["screen"][0]
            offset = [proposal["x"]-anchor_x,proposal["y"]-g["surface_bounds"]["split"]]
            placement = dict(file=rel,anchor="end_"+side,width=w,height=h,canvas=canvas,offset=offset)
            source_file = folder/proposal["file"]
            with Image.open(source_file) as im:
                source = im.convert("RGBA")
            page = Image.new("RGBA",canvas)
            page.paste(source,(0,0))
            product = appearance/rel
            data = product.read_bytes() if product.is_file() else b""
            exact = source.size==(w,h) and data==runtime.hud_parts.tga_bytes(page)
            rows[rel] = dict(exact_native_tga_and_padding=exact,source=proposal["file"],xy=[proposal["x"],proposal["y"]])
            x,y=proposal["x"],proposal["y"]
            x0,y0,x1,y1=g["desired_surround_outer"]
            overlap=(max(0,x0-x),max(0,y0-y),min(w,x1-x),min(h,y1-y))
            intersects=overlap[0]<overlap[2] and overlap[1]<overlap[3]
            covered_pixels=0 if not intersects else int(np.count_nonzero(np.asarray(source.crop(overlap))[:,:,3]))
            placement["layer"]="above_surround" if covered_pixels else "join"
            rows[rel].update(expected_layer=placement["layer"],surround_overlap_pixels=covered_pixels)
            expected.append(placement)
            fingerprints[product.relative_to(ROOT).as_posix()] = digest(data)
            passed &= exact
        # Production may automatically promote an end page that touches the surround.
        for spec, live in zip(expected, registered[preset]):
            if "layer" not in spec and live.get("layer") == "above_surround":
                x,y = ornament_position(spec,g)
                l,t,r,b = map(int,g["desired_surround_outer"])
                with Image.open(appearance/spec["file"]) as image:
                    alpha = image.convert("RGBA").getchannel("A").crop((0,0,spec["width"],spec["height"]))
                    if alpha.crop((l-x,t-y,r-x,b-y)).getbbox():
                        spec["layer"] = "above_surround"
        match = registered[preset]==expected
        rows[preset+"-registry-matches-all-placements"] = match
        passed &= match
    files = [e["file"] for entries in registered.values() for e in entries]
    return files,passed,rows


def audit(checks,theme,preset,g,appearance,folder,entries):
    zones=dict(surround=g["desired_surround_outer"],aux=g["aux"],status=g["status"])
    zones.update({n:p["inner"] for n,p in g["panels"].items()})
    zones.update({f"bar{bar['id']}-button{i+1}":b["full_button"] for bar in g["bars"] for i,b in enumerate(bar["buttons"])})
    registered = runtime_entries(appearance,theme)[preset]
    sources = [(e["file"],appearance/e["file"],*ornament_position(e,g),e["width"],e["height"]) for e in registered]
    pages={}
    blocks={}
    for name,path,x,y,w,h in sources:
        with Image.open(path) as source:
            rgba=np.array(source.convert("RGBA"))[:h,:w]
        a=rgba[:,:,3]
        hits={}
        for label,box in zones.items():
            x0,y0=np.floor(box[:2]).astype(int)
            x1,y1=np.ceil(box[2:]).astype(int)
            sl=(slice(max(0,y0-y),max(0,min(h,y1-y))),slice(max(0,x0-x),max(0,min(w,x1-x))))
            hits[label]=int(np.count_nonzero(a[sl]))
        pages[name]=hits
        blocks[name]=flat_blocks(rgba,a>0)
    checks.add(f"{preset}-all-pages-protected",len(pages)==len(sources) and not any(any(h.values()) for h in pages.values()),
               dict(pages=pages,manifest_pages=len(entries),
                    runtime_join_pages=len(sources)-len(entries)),
               "every shipped ornament and generated join; alpha-positive overlap per protected box and every full button rectangle")
    for p in sorted((appearance/f"Themes/{theme}/Parts/{preset}").glob("*.tga")):
        with Image.open(p) as source:
            rgba=np.array(source.convert("RGBA"))
        a=rgba[:,:,3]
        active=a>0
        # Section 4-4 prescribes a uniform glass backing in these three pieces.
        # The surrounding painted rails, opaque strip and every ornament are inspected in full.
        if theme not in ("alliance","undead","dwarf") and p.stem in ("deck_fill","deck_cap_left","deck_cap_right"):
            active &= a!=92
        blocks[p.stem]=flat_blocks(rgba,active)
    checks.add(f"{preset}-painted-flat-blocks",not any(blocks.values()),blocks,
               "zero visible constant-colour 10 by 5 windows in painted Parts, every ornament and every join")
