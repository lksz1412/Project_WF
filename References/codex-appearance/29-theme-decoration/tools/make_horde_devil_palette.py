"""Apply sampled Orgrimmar pigments without moving the approved Devil artwork."""
import io
import subprocess

import numpy as np
from PIL import Image

import devil_redraw as pack

WEIGHTS = np.array([.299, .587, .114])


def colour_sample(path, red, percentile):
    relative = path.relative_to(pack.ROOT).as_posix()
    data = subprocess.check_output(["git", "-C", str(pack.ROOT), "show", "d4bcae92:"+relative])
    pixels = np.array(Image.open(io.BytesIO(data)).convert("RGBA"))
    mask = pixels[:, :, 3] >= 250
    if red:
        mask &= (pixels[:, :, 0] > pixels[:, :, 1] * 1.5) & (pixels[:, :, 0] > 50)
    else:
        mask &= pixels[:, :, 0] < pixels[:, :, 1] * 1.5
        mask[12:292] = False
        mask[304:] = False
    positions = np.argwhere(mask)
    values = pixels[mask, :3].astype(float)
    luminance = values @ WEIGHTS
    chosen = int(np.argmin(abs(luminance - np.percentile(luminance, percentile))))
    y, x = map(int, positions[chosen])
    return dict(file=relative, revision="d4bcae92", x=x, y=y,
                rgb=pixels[y, x, :3].tolist(), sha256=pack.digest(data))


def smoothstep(low, high, values):
    t = np.clip((values-low)/(high-low), 0, 1)
    return t*t*(3-2*t)


def main():
    root = pack.ROOT
    reference = pack.REFERENCE
    appearance = pack.APPEARANCE
    output = reference / "artwork/faction-redraw/horde"
    metal_file = appearance / "Themes/orc/Parts/uhd/deck_fill.tga"
    red_file = appearance / "Themes/orc/Parts/uhd/deck_joint.tga"
    samples = [colour_sample(metal_file, False, q) for q in (10, 50, 95)]
    red_sample = colour_sample(red_file, True, 50)
    metal = np.array([s["rgb"] for s in samples], dtype=float)
    metal_y = metal @ WEIGHTS
    metal_chroma = metal-metal_y[:, None]
    red = np.array(red_sample["rgb"], dtype=float)
    red_y = float(red @ WEIGHTS)
    red_chroma = red-red_y
    records = []
    for preset in pack.PRESETS:
        source_path = reference / f"artwork/devil-redraw/{preset}-paint.png"
        approved = subprocess.check_output(["git", "-C", str(root), "show",
                                           "d4bcae92:"+source_path.relative_to(root).as_posix()])
        data = source_path.read_bytes()
        assert data == approved, "approved Devil source differs: " + preset
        source = Image.open(source_path).convert("RGBA")
        original = np.array(source)
        rgb = original[:, :, :3].astype(float)
        luminance = rgb @ WEIGHTS
        pigment = np.zeros(luminance.shape)
        for side, cell in (("left", (0, 0, 768, 515)), ("right", (768, 0, 1536, 515))):
            x1, y1, x2, y2 = pack.bbox(source, cell, 220)
            alpha = original[y1:y2, x1:x2, 3] >= 150
            top = np.argmax(alpha, axis=0)
            yy = np.arange(y2-y1)[:, None]
            depth = (yy-top[None, :])/np.maximum(1, (y2-y1-1)-top[None, :])
            xx = np.linspace(0, 1, x2-x1)
            inward = xx if side == "left" else 1-xx
            pigment[y1:y2, x1:x2] = smoothstep(.3, .8, inward)[None, :]*smoothstep(.2, .6, depth)
        # Recolour existing front faces; the bright bevels retain neutral metal pigment.
        x1, y1, x2, y2 = pack.bbox(source, (45, 535, 1000, 670))
        pigment[y1:y2, x1:x2] = .6
        x1, y1, x2, y2 = pack.bbox(source, (45, 690, 1000, 880))
        pigment[y1:y2, x1:x2] = 1
        x1, y1, x2, y2 = pack.bbox(source, (1030, 540, 1210, 970))
        inward = np.linspace(0, 1, x2-x1)
        pigment[y1:y2, x1:x2] = smoothstep(.2, .7, inward)[None, :]*.7
        pigment *= 1-smoothstep(70, 125, luminance)
        neutral = np.stack([np.interp(luminance, metal_y, metal_chroma[:, c]) for c in range(3)], axis=2)
        tint = neutral*(1-pigment[:, :, None])+red_chroma*pigment[:, :, None]
        tint += (rgb-luminance[:, :, None])*.15
        tint -= (tint @ WEIGHTS)[:, :, None]
        strength = np.ones(luminance.shape)
        for c in range(3):
            channel = tint[:, :, c]
            room = np.where(channel > 0, 255-luminance, luminance)
            strength = np.minimum(strength, room/np.maximum(abs(channel), 1e-9))
        coloured = np.clip(np.rint(luminance[:, :, None]+tint*strength[:, :, None]), 0, 255).astype("uint8")
        result = original.copy()
        visible = original[:, :, 3] > 0
        result[visible, :3] = coloured[visible]
        assert np.array_equal(result[:, :, 3], original[:, :, 3])
        target = output / f"{preset}-paint.png"
        Image.fromarray(result).save(target)
        delta = abs(result[:, :, :3] @ WEIGHTS-luminance)[visible]
        records.append(dict(preset=preset, source=source_path.relative_to(root).as_posix(),
                            source_sha256=pack.digest(data), output=target.relative_to(root).as_posix(),
                            output_sha256=pack.digest(target.read_bytes()), alpha_different_pixels=0,
                            max_luminance_error=float(delta.max()), mean_luminance_error=float(delta.mean()),
                            pixel_coordinates_unchanged=True))
        print(preset, records[-1]["output_sha256"], "alpha_diff=0", "luma_error", float(delta.max()))
    pack.save_json(reference/"faction-redraw/horde/palette-transfer.json",
                   dict(request="R45", approved_source_revision="d4bcae92", metal_samples=samples,
                        red_sample=red_sample, method="identity pixel mapping; preserve luminance, interpolate sampled chroma",
                        records=records, game_observed=False))


if __name__ == "__main__":
    main()
