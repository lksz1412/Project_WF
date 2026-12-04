"""Fit the existing Devil painting to fixed HUD openings for art approval only."""
import hashlib
import io
import json
from pathlib import Path
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
GEOMETRY = json.loads((HERE.parent / "geometry.json").read_text())["presets"]
RESAMPLE = Image.Resampling.LANCZOS
PANELS = {
    "chat1": (0, 337, 546, 686),
    "chat2": (538, 337, 1092, 686),
    "action": (1081, 337, 1480, 686),
    "minimap": (1469, 337, 1653, 686),
    "chat3": (1639, 337, 2172, 686),
}


def original(theme):
    name = f"References/codex-appearance/22/racial-masters/{theme}-whole.png"
    data = subprocess.check_output(["git", "-C", str(ROOT), "show", "477eb062:" + name])
    assert (ROOT / name).read_bytes() == data
    return Image.open(io.BytesIO(data)).convert("RGBA"), hashlib.sha256(data).hexdigest()


def remove_pet(image):
    result = image.copy()
    region = (370, 0, 856, 230)
    replacement = image.crop((1450, 0, 1936, 230))
    yy, xx = np.mgrid[:230,:486]
    weight = np.minimum(np.clip(xx/20,0,1),np.clip((485-xx)/26,0,1))
    weight *= np.clip((229-yy)/52,0,1)
    mask = Image.fromarray(np.uint8(np.rint(255*weight)))
    result.paste(replacement, (370,0), mask)
    difference = np.any(np.asarray(image) != np.asarray(result), axis=2)
    outside = difference.copy()
    outside[0:230, 370:856] = False
    assert not outside.any()
    assert result.size == image.size == (2172, 724)
    remnant = np.asarray(result.getchannel("A"))[:90, 390:830]
    assert not np.count_nonzero(remnant >= 32)
    return result, dict(edit_rectangle=region, changed_pixels=int(difference.sum()), outside_edit_RGBA_diff=0,
                        restored_sky_alpha_max=int(remnant.max()))


def patch(image, box, size):
    piece = image.crop(box)
    alpha = np.asarray(piece.getchannel("A")).copy()
    alpha[alpha < 8] = 0
    piece.putalpha(Image.fromarray(alpha))
    return piece.resize(tuple(map(int, size)), RESAMPLE)


def frame(image, box, size, border, cut=24):
    source = image.crop(box)
    w, h = map(int, size)
    sw, sh = source.size
    canvas = Image.new("RGBA", (w, h))
    sx = (0, cut, sw-cut, sw)
    sy = (0, cut, sh-cut, sh)
    dx = (0, border, w-border, w)
    dy = (0, border, h-border, h)
    for row in range(3):
        for col in range(3):
            if row == col == 1:
                continue
            piece = patch(source, (sx[col], sy[row], sx[col+1], sy[row+1]),
                          (dx[col+1]-dx[col], dy[row+1]-dy[row]))
            canvas.alpha_composite(piece, (dx[col], dy[row]))
    return canvas


def place(canvas, piece, x, y, top):
    canvas.alpha_composite(piece, (int(x), int(y)-top))


def upper_shell(source, v):
    width = v["screen"][0]
    b, top = v["border"], v["surface_bounds"]["top"]
    split = v["surface_bounds"]["split"]
    ox, oy, ox2, oy2 = map(int,v["desired_surround_outer"])
    size = (width,v["screen"][1]-top)
    result = Image.new("RGBA",size)
    curves = Image.new("RGBA",size)
    rails = Image.new("RGBA",size)
    scale = (split+b-oy)/240
    piece_width = round(260*scale)
    upper_source = source.copy()
    ImageDraw.Draw(upper_source).rounded_rectangle((177,126,1995,244),radius=14,fill=(0,0,0,0))
    for x0,sx0 in ((0,0),(width-piece_width,1912)):
        corner = patch(upper_source,(sx0,100,sx0+260,340),(piece_width,split+b-oy))
        place(curves,corner,x0,oy,top)
    start,end = piece_width,width-piece_width
    place(rails,patch(upper_source,(260,100,1912,126),(end-start,b)),start,oy,top)
    gap = max(0,ox-piece_width)
    if gap:
        straight = source.resize((end-start,96),RESAMPLE,box=(260,244,1912,340))
        middle = straight.crop((gap,0,straight.width-gap,straight.height))
        rim = middle.crop((0,0,middle.width,18)).resize((ox2-ox,b),RESAMPLE)
        face = middle.crop((0,18,middle.width,96)).resize((ox2-ox,split+b-oy2),RESAMPLE)
    else:
        rim = patch(source,(260,244,1912,262),(ox2-ox,b))
        face = patch(source,(260,262,1912,340),(ox2-ox,split+b-oy2))
    place(rails,rim,ox,oy2-b,top)
    place(rails,face,ox,oy2,top)
    for left,x0 in ((True,piece_width),(False,ox2)):
        for x in range(gap):
            t = (x+.5)/gap
            if not left:
                t = 1-t
            rim_y = round((oy+144*scale)*(1-t)+(oy2-b)*t)
            face_y = round((oy+162*scale)*(1-t)+oy2*t)
            for sy1,sy2,y1,y2 in ((244,262,rim_y,face_y),(262,340,face_y,split+b)):
                u = x if left else straight.width-gap+x
                piece = straight.crop((u,sy1-244,u+1,sy2-244)).resize((1,y2-y1),RESAMPLE)
                place(rails,piece,x0+x,y1,top)
    result.alpha_composite(curves)
    result.alpha_composite(rails)
    ix1,iy1,ix2,iy2 = v["upper"]
    for layer in (result,curves,rails):
        layer.paste((0,0,0,0),(ix1,iy1-top,ix2,iy2-top))
    bridge = result.copy()
    bridge.paste((0,0,0,0),(0,0,width,oy2-top))
    bridge.paste((0,0,0,0),(0,0,ox,bridge.height))
    bridge.paste((0,0,0,0),(ox2,0,width,bridge.height))
    return result,curves,bridge,dict(original_shoulder_scale=scale,shoulder_native=[piece_width,split+b-oy],
        shoulder_position=[0,oy,width-piece_width,oy],outer_silver_face_height=round(78*scale),
        source_corner_boxes=[[0,100,260,340],[1912,100,2172,340]],straight_rail_start_end=[start,end],
        outer_curve_screen_edges=[0,width],no_vertical_ornament_at_Dominos=True,
        separate_rail_alpha_pixels=int(np.count_nonzero(np.asarray(rails.getchannel("A")))),
        straight_connector_ranges=[[piece_width,ox],[ox2,width-piece_width]] if gap else [],
        straight_source_x=[260,1912],straight_source_is_continuous=bool(gap),
        aspect_ratio_error=abs(piece_width/(split+b-oy)-260/240))


def render(source, preset):
    v = GEOMETRY[preset]
    width, height = v["screen"]
    b = v["border"]
    top, split = v["surface_bounds"]["top"], v["surface_bounds"]["split"]
    ox, oy, ox2, oy2 = map(int, v["desired_surround_outer"])
    shell = Image.new("RGBA", (width, height-top))
    interiors = Image.new("RGBA", shell.size)
    fill = Image.new("RGBA", (1, 1), (28, 29, 30, 92))
    for name, panel in v["panels"].items():
        x1, y1, x2, y2 = panel["outer"]
        place(shell, frame(source, PANELS[name], (x2-x1, y2-y1), b), x1, y1, top)
        ix1, iy1, ix2, iy2 = panel["inner"]
        place(interiors, fill.resize((ix2-ix1, iy2-iy1)), ix1, iy1, top)
    for centre, sx in zip(v["joints"], (544, 1088, 1475, 1646)):
        post = patch(source, (sx-10, 337, sx+10, 686), (2*b+2, v["status"][1]-split))
        place(shell, post, centre-b-1, split, top)
    status = v["status"]
    place(shell, patch(source, (0, 686, 2172, 724), (width, status[3]-status[1])), 0, status[1], top)
    for centre, sx in zip(v["joints"], (544, 1088, 1475, 1646)):
        foot = patch(source, (sx-14, 660, sx+14, 724), (2*b+2, status[3]-status[1]+b))
        place(shell, foot, centre-b-1, status[1]-b, top)
    upper,shoulders,bridge_layer,upper_data = upper_shell(source,v)
    place(shell,upper,0,top,top)

    protected = [v["upper"], v["aux"]] + [p["inner"] for p in v["panels"].values()]
    for box in protected:
        x1, y1, x2, y2 = map(int, box)
        assert not shoulders.getchannel("A").crop((x1, y1-top, x2, y2-top)).getbbox(), (preset, box)
        assert not bridge_layer.getchannel("A").crop((x1, y1-top, x2, y2-top)).getbbox(), (preset, box,"bridge")
    for panel in v["panels"].values():
        x1, y1, x2, y2 = panel["inner"]
        assert not shell.getchannel("A").crop((x1, y1-top, x2, y2-top)).getbbox()
        assert interiors.getchannel("A").crop((x1, y1-top, x2, y2-top)).getextrema() == (92, 92)
    ax1, ay1, ax2, ay2 = v["aux"]
    aux = np.asarray(shell.crop((ax1, ay1-top, ax2, ay2-top))).copy()
    aux_overlap = max(0, ay2-oy)
    assert aux_overlap <= 4
    if aux_overlap:
        aux[-aux_overlap:] = 0
    assert not aux.any(), (preset, "aux has no art or hidden RGB")
    ux1, uy1, ux2, uy2 = v["upper"]
    assert not np.asarray(shell.crop((ux1,uy1-top,ux2,uy2-top))).any(), (preset,"buttons")
    for x in (ox,ox2-1):
        assert shell.getpixel((x,oy2-b//2-top))[3]>=150,(preset,"straight rail contact")
    if upper_data["shoulder_native"][0]<ox:
        for x in (ox,ox2-b):
            assert not np.asarray(upper.crop((x,oy+b-top,x+b,oy2-b-top))).any(),(preset,"no intermediate column")
    alpha = np.asarray(shoulders.getchannel("A"))
    legal = np.zeros(alpha.shape, bool)
    ew = {"fhd":160,"qhd":214,"uhd":320}[preset]
    end = split+3*b-top
    legal[:end,:ew] = True
    legal[:end,width-ew:] = True
    excess = int(np.count_nonzero((alpha>0) & ~legal))
    assert excess==0,(preset,"screen-edge curves must fit existing end boxes")
    final = interiors.copy()
    final.alpha_composite(shell)
    final.save(HERE / f"{preset}-art-overlay.png")
    for mode, background in (("neutral", (126,128,130)), ("dark", (49,52,55))):
        preview = Image.new("RGBA", final.size, background+(255,))
        preview.alpha_composite(final)
        preview.convert("RGB").save(HERE / f"{preset}-{mode}.png")
    return dict(preset=preset,screen=[width,height],crop_top=top,overlay_size=list(final.size),
                windows=5,added_pet_windows=0,window_alpha=92,window_art_overlap=0,
                aux_art_RGBA_pixels=0,aux_existing_Dominos_top_rim_overlap_rows=aux_overlap,
                curve_functional_inner_aux_overlap=0,straight_rail_contact_alpha_min=150,
                **upper_data,
                central_silver_face_height=split+b-oy2,official_end_box_excess_pixels=excess,
                bridge_alpha_pixels=int(np.count_nonzero(np.asarray(bridge_layer.getchannel("A")))),
                bridge_bounds=[ox,oy2,ox2,split+b],end_decoration_mask="uniform original corner at actual screen edge only; connecting rails excluded")


def comparison(source, records):
    uhd = next(r for r in records if r["preset"] == "uhd")
    preview = Image.open(HERE / "uhd-dark.png").convert("RGB")
    font = ImageFont.truetype("C:/Windows/Fonts/malgun.ttf",20)
    mobile = Image.new("RGB",(640,730),(49,52,55))
    draw = ImageDraw.Draw(mobile)
    draw.text((12,8),"원화 왼쪽 끝 x=0 · 윗림 y=100 · 원배율",font=font,fill="white")
    original_crop = source.crop((0,84,620,384))
    mobile.paste(original_crop,(10,44),original_crop.getchannel("A"))
    draw.text((12,366),"UHD 왼쪽 끝 x=0 · 윗림 y=1712 · 원배율",font=font,fill="white")
    mobile.paste(preview.crop((0,80,620,380)),(10,402))
    mobile.save(HERE/"mobile-original-vs-fit.png")
    mobile.save(HERE/"shoulder-comparison-1x.png")
    preview.crop((3220,80,3840,380)).save(HERE/"right-corner-1x.png")


def main():
    source, digest = original("devil")
    clean, pet = remove_pet(source)
    assert Image.open(HERE/"devil-pet-removed.png").convert("RGBA").tobytes()==clean.tobytes()
    alliance, alliance_digest = original("alliance")
    alliance_clean, alliance_pet = remove_pet(alliance)
    assert Image.open(HERE/"alliance-pet-removed.png").convert("RGBA").tobytes()==alliance_clean.tobytes()
    records = []
    for preset in ("uhd","fhd","qhd"):
        records.append(render(clean,preset))
        print("PASS",preset,"windows=5 alpha=92 protected=0 contacts=opaque",flush=True)
    comparison(clean,records)
    (HERE/"checks.json").write_text(json.dumps(dict(source_sha256=digest,pet_removal=pet,
        alliance_source_sha256=alliance_digest,alliance_pet_removal=alliance_pet,runs=records),indent=2)+"\n")
    print("PASS original-fit presets=3 source-only outside-edit RGBA diff=0 product_written=False",flush=True)


if __name__ == "__main__":
    main()
