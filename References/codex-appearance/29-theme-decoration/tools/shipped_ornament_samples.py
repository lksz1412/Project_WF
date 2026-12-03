"""Composite the current Lua placements from shipped textures over the registered gameplay capture."""
import json
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageOps

import native_redraw as art
from native_redraw_verify import digest, ordered


def manifest(theme, preset):
    return json.loads((art.HERE / "ornaments.json").read_bytes())["themes"][theme][preset]


def load_rgba(path):
    with Image.open(path) as im:
        return im.convert("RGBA")


def extension(theme):
    path = art.output_for(theme) / "theme-extensions.json"
    return json.loads(path.read_bytes()) if path.is_file() else {}


def native_layout(theme, preset, appearance=None):
    """Measure the game's Apply result with the declared textures and handoff constants."""
    runtime = art.runtime
    app = runtime.APPEARANCE if appearance is None else Path(appearance)
    lua = runtime.parts.onyx_session(preset)
    state = lua.globals()
    comp = state.DevilForever_Composition
    registry = app / "OrnamentsData.lua"
    if not registry.is_file():
        registry = Path(runtime.parts.FOLDER) / "OrnamentsData.lua"
    lua.execute(registry.read_text(encoding="utf8"))
    state.TEST_theme = theme
    prefix = runtime.PREFIX.replace("/", chr(92))
    parts = comp.parts
    ext = extension(theme)
    binding = "shipped Lua declaration"
    if ext:
        existing = parts.extensions[theme]
        if existing is None:
            binding = "art handoff applied in memory before Composition:Apply"
            parts.extensions[theme] = lua.table_from(ext, recursive=True)
            names = parts.shipped[theme][preset]
            for name in ext.get("parts", []):
                if name not in runtime.plain(names):
                    names[len(names)+1] = name
        elif runtime.plain(existing) != ext:
            raise ValueError(f"{theme}: shipped Lua declaration differs from the art handoff")
    for kind in ("Parts", "Ornaments"):
        directory = app / "Themes" / theme / kind / preset
        for path in directory.glob("*.tga"):
            state.TEST_known[prefix + str(path.relative_to(app)).replace("/", chr(92))] = True
    lua.execute("DevilForever_Composition:Apply(TEST_root, TEST_frames)")
    if not comp.partsShown:
        raise ValueError(f"{theme}/{preset}: Apply did not show parts")
    plan = runtime.plain(comp.partsPlan)
    placements = runtime.parts.visible_parts(lua)
    plan["ornaments"] = list(plan["ornaments"])
    # Match texture instances, including a single file used on several anchors.
    visible = []
    for number in range(1, len(state.TEST_objects)+1):
        tex = state.TEST_objects[number]
        if (tex.kind == "texture" and tex.path and chr(92)+"Ornaments"+chr(92) in tex.path
                and tex.shown and tex.parent.shown):
            visible.append(tex)
    for row in plan["ornaments"]:
        rect = [row[k] for k in ("x","y","width","height")]
        matches = [tex for tex in visible if tex.path == row["path"] and
                   [tex.x,-tex.y,tex.width,tex.height] == rect and tex.sublevel == row["sublevel"]]
        if not matches:
            raise ValueError(f"{theme}/{preset}: registered texture missing at {rect}: {row['path']}")
        texture = matches[0]
        visible.remove(texture)
        row["below"] = texture.parent.name != "DevilForever_CompositionOrnaments"
        row["file"] = row["path"][len(prefix):].replace(chr(92), "/")
        row["draw_order"] = texture.id
    if visible:
        raise ValueError(f"{theme}/{preset}: unexpected visible ornament textures")
    table = state.DevilForever_OrnamentsData.themes[theme]
    expected = len(table[preset]) if table is not None and table[preset] is not None else 0
    if len(plan["ornaments"]) != expected:
        raise ValueError(f"{theme}/{preset}: {len(plan['ornaments'])} visible of {expected} registered")
    names = runtime.plain(parts.shipped[theme][preset])
    plan["part_sizes"] = {name:runtime.plain(parts.Size(preset,name,theme)) for name in names}
    plan["textInset"] = parts.TextInset(theme,preset)
    plan["extension_binding"] = binding
    surround=runtime.plain(comp.surroundPlan)
    plan["surround_outer"]=[int(surround["groups"][0]["outer"][k]) for k in ("x1","y1","x2","y2")]
    return placements, surround, plan


def registered_layers(theme, preset, appearance=None):
    placements, surround, plan = native_layout(theme, preset, appearance)
    app = art.runtime.APPEARANCE if appearance is None else Path(appearance)
    top = plan["bounds"]["top"]
    size = plan["bounds"]["width"], art.GEOM[preset]["screen"][1] - top
    base, ring, lower, upper = [Image.new("RGBA", size) for _ in range(4)]
    textures = {}
    def place(target, path, row):
        if path not in textures:
            errors, im = art.runtime.hud_parts.read_tga(app / path)
            if errors:
                raise ValueError(f"{path}: {errors}")
            textures[path] = im
        im = textures[path]
        u0,u1,v0,v1 = row["coords"]
        box = tuple(round(v) for v in (u0*im.width,v0*im.height,u1*im.width,v1*im.height))
        if (box[2]-box[0],box[3]-box[1]) != (row["width"],row["height"]):
            raise ValueError(f"{theme}/{preset}: texture would be scaled: {path}, {box}")
        target.alpha_composite(im.crop(box), (int(row["x"]), int(row["y"])-top))
    for part in ordered(placements):
        target = ring if part["frame"] == "DevilForever_CompositionSurround" else base
        place(target, f"Themes/{theme}/Parts/{preset}/{part['part']}.tga", part)
    for row in sorted(plan["ornaments"], key=lambda p: (p["sublevel"], p["draw_order"])):
        place(lower if row["below"] else upper, row["file"], row)
    return base, ring, lower, upper, plan, surround


@lru_cache(maxsize=1)
def captured_game():
    return art.capture(art.CAPTURE)


def gameplay_underlay(g, size, capture=None):
    # These are crops of the specified in-game capture. The UI art is composited separately.
    capture = captured_game() if capture is None else capture
    background = ImageOps.fit(capture.crop(art.gameplay.WALL), size, Image.Resampling.LANCZOS).convert("RGBA")
    top = g["surface_bounds"]["top"]
    for bar in g["bars"]:
        for index, button in enumerate(bar["buttons"]):
            n = (int(bar["id"])-1)*12+index
            sx = 234 + round(n*42.54)
            cut = capture.crop((sx, 898, sx+39, 937))
            x0, y0, x1, y1 = map(int, button["onyx_alpha"])
            patch = cut.resize((x1-x0, y1-y0), Image.Resampling.LANCZOS)
            background.paste(patch, (x0, y0-top))
    for key, box in (("action", (1013, 952, 1346, 1101)), ("minimap", art.gameplay.MINIMAP_CONTENT)):
        x0,y0,x1,y1 = map(int, g["panels"][key]["inner"])
        patch = ImageOps.fit(capture.crop(box), (x1-x0,y1-y0), Image.Resampling.LANCZOS)
        background.paste(patch, (x0,y0-top))
    return background


def crop_boxes(g, ornament):
    top, split = (g["surface_bounds"][key] for key in ("top", "split"))
    left, y1, right, _ = map(int, g["desired_surround_outer"])
    width, height = g["screen"]
    b = g["border"]
    boxes = {}
    for side, x0, x1 in (("left", 0, left), ("right", right, width)):
        occupied = ornament.crop((x0, 0, x1, g["ribbon"][1]-top)).getchannel("A").getbbox()
        y = min(y1-2*b-top, occupied[1]-b) if occupied else y1-2*b-top
        boxes["corner-"+side+"-1x"] = (0 if side=="left" else right-12*b, max(0,y),
                                       left+12*b if side=="left" else width, split-top+6*b)
    for i, x in enumerate(g["joints"], 1):
        boxes[f"divider{i}-1x"] = (x-7*b, g["ribbon"][1]-top, x+7*b, g["status"][3]-top)
    boxes["divider-1x"] = boxes["divider1-1x"]
    return boxes


def alliance_corners(sample,g):
    top,b=g["surface_bounds"]["top"],g["border"]
    panes={n:q["inner"] for n,q in g["panels"].items()}
    panes["surround"]=g["desired_surround_inner"]
    side=5*b
    sheet=Image.new("RGB",(64+4*(side+5),len(panes)*(side+5)),(30,32,34))
    pen=ImageDraw.Draw(sheet)
    for i,(name,rect) in enumerate(panes.items()):
        x,y,r,d=map(int,rect)
        pen.text((2,i*(side+5)+side//2-5),name,fill="white")
        for j,(cx,cy) in enumerate(((x,y),(r,y),(x,d),(r,d))):
            box=(cx-side//2,cy-top-side//2,cx-side//2+side,cy-top-side//2+side)
            sheet.paste(sample.crop(box),(64+j*(side+5),i*(side+5)))
    return sheet


def scene(theme, preset, source=None, appearance=None):
    base, ring, lower, upper, plan, surround = registered_layers(theme, preset, appearance)
    g = art.GEOM[preset]
    source = captured_game() if source is None else source
    if theme in ("dwarf", "undead"):
        value = gameplay_underlay(g, base.size, source)
        for layer in (base, lower, ring, upper):
            value.alpha_composite(layer)
        frame = value.convert("RGB")
    else:
        # Preserve the registered sample backdrop, button skin and demonstration content.
        value = ImageOps.fit(source.crop(art.gameplay.WALL), base.size, Image.Resampling.LANCZOS).convert("RGBA")
        flat = base.copy()
        flat.alpha_composite(lower)
        with Image.open(art.runtime.ONYX) as normal:
            pixels = art.runtime.parts.GEOMETRY[preset]["pixels"]
            button = normal.convert("RGBA").crop((8,8,120,120)).resize((pixels,pixels), Image.Resampling.BILINEAR)
        top = plan["bounds"]["top"]
        pen = ImageDraw.Draw(flat)
        for bar in art.runtime.parts.GEOMETRY[preset]["visible"]:
            for i in range(12):
                x,y = int(bar["x1"]+i*(pixels+2)), int(bar["y1"])-top
                pen.rectangle((x,y,x+pixels-1,y+pixels-1), fill="#2b3035")
                flat.alpha_composite(button,(x,y))
        flat.alpha_composite(ring)
        ground = value.copy()
        ground.alpha_composite(flat)
        frame = ground.convert("RGB")
        panes = dict(g["panels"])
        if plan["textInset"] is not None:
            for key in art.gameplay.CHAT_SAMPLES:
                x,y,r,d = panes[key]["outer"]
                n = plan["textInset"]
                panes[key] = dict(panes[key], inner=[x+n,y+n,r-n,d-n])
        art.gameplay.add_demo_content(frame,source,dict(g,panels=panes),preset,Path("C:/Windows/Fonts/malgun.ttf"))
        # Flatten untouched HUD pixels once. Render addon contents below the actual above-surround pool.
        changed = np.any(np.asarray(frame) != np.asarray(ground)[:,:,:3], axis=2)
        flat.alpha_composite(upper)
        value.alpha_composite(flat)
        foreground = frame.convert("RGBA")
        foreground.alpha_composite(upper)
        frame = Image.composite(foreground, value, Image.fromarray(changed)).convert("RGB")
    return frame, base, ring, lower, upper, plan


def render(theme, presets=None, folder=None, source=None, appearance=None):
    folder = art.output_for(theme) if folder is None else Path(folder)
    report = {}
    for preset in presets or art.GEOM:
        g = art.GEOM[preset]
        sample, base, ring, lower, upper, plan = scene(theme, preset, source, appearance)
        g=dict(g,desired_surround_outer=plan["surround_outer"])
        art.save_image(folder / f"{preset}-gameplay-sample.png", sample)
        decoration = Image.alpha_composite(lower, upper)
        boxes = crop_boxes(g, decoration)
        if theme == "alliance":
            b,top=g["border"],plan["bounds"]["top"]
            left,roof,_,_=plan["surround_outer"]
            split=plan["bounds"]["split"]
            t=plan["part_sizes"]["surround_corner_tl"]["width"]
            step=next((p for p in plan["ornaments"] if p["file"].endswith("/raised_step.tga")),None)
            boxes["under-sword-1x"]=(0,roof-top,left+4*b,split-top+b)
            if step is not None:
                boxes["raised-step-1x"]=(max(0,step["x"]-b),0,step["x"]+step["width"]+b,roof-top+t)
            joint=g["joints"][0]
            boxes["chat-detail-1x"]=(joint-10*b,split-top-b,joint+10*b,g["status"][1]-top+2*b)
            art.save_image(folder/f"{preset}-chat-frame-corners-1x.png",alliance_corners(sample,g))
        if theme == "dwarf":
            y = g["ribbon"][1]-plan["bounds"]["top"]
            boxes["band-1x"] = (0, y-2*g["border"], sample.width, y+3*g["border"])
        if theme in ("devil2","horde"):
            wall, roof, right, _ = map(int,g["desired_surround_outer"])
            b,top = g["border"],plan["bounds"]["top"]
            ends = [p["y"] for p in plan["ornaments"] if Path(p["file"]).stem in ("end_left","end_right")]
            y = max(0,min(roof-2*b,min(ends)-b)-top)
            for side,x,r in (("left",0,wall+12*b),("right",right-12*b,sample.width)):
                boxes[f"corner-{side}-1x"]=(x,y,r,plan["bounds"]["split"]-top+6*b)
        if theme != "undead":
            boxes = {name: box for name, box in boxes.items()
                     if not name.startswith(("divider1", "divider2", "divider3", "divider4"))}
        for name, box in boxes.items():
            art.save_image(folder / f"{preset}-{name}.png", sample.crop(box))
        product = base.copy()
        for layer in (lower, ring, upper):
            product.alpha_composite(layer)
        art.save_image(folder / f"{preset}-native-paint.png", product)
        if theme == "alliance":
            art.save_image(folder/f"{preset}-chat-frame-master.png",product.crop(
                (0,g["ribbon"][1]-top,sample.width,g["status"][1]-top)))
        if preset == "uhd":
            dark = Image.new("RGBA", base.size, "#33373a")
            dark.alpha_composite(base)
            dark.alpha_composite(ring)
            art.save_image(folder / "uhd-parts-dark.png", dark.convert("RGB"))
        report[preset] = dict(screen=g["screen"], crop_top=plan["bounds"]["top"],
                              actual_lua_pages=[{k:p[k] for k in ("file","x","y","width","height","sublevel","below")}
                                                for p in plan["ornaments"]],
                              crops={k:list(v) for k,v in boxes.items()},
                              native_sample_rgb_sha256=digest(sample.tobytes()))
        if theme=="alliance":
            report[preset].update(surround_outer=plan["surround_outer"],
                textInset=plan["textInset"],extension_file="theme-extensions.json",
                extension_binding=plan["extension_binding"])
    path = folder / "sample-sources.json"
    if presets is not None and path.is_file():
        report = {**json.loads(path.read_bytes())["presets"], **report}
    art.write_json(path,dict(
        layout="Current Composition:Apply and shipped OrnamentsData table; visible textures cropped at native UV",
        gameplay_capture_sha256=art.gameplay.CAPTURE_HASH, presets=report))
