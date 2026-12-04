"""Render one registered Alliance native painting in an isolated scratch directory."""
import argparse
from pathlib import Path
import tempfile

from PIL import Image, ImageOps

import devil_redraw as pack
import alliance_native_pack as native
import preview_devil_gameplay as gameplay


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--preset", choices=pack.PRESETS, default="uhd")
    parser.add_argument("--capture", type=Path, required=True)
    args = parser.parse_args()
    pack.configure("alliance")
    stages = pack.HERE/"stages"
    stages.mkdir(parents=True, exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="native-"+args.preset+"-", dir=stages))
    appearance = output/"appearance"
    entries, record = pack.produce(args.preset, appearance, output)
    proof = native.verify_record(record, pack)
    assert proof["passed"], proof
    pack.save_json(output/"sources.json", [record])
    pack.save_json(output/"ornaments.json", dict(schema="devil-forever-ornaments/1", themes={"alliance": {args.preset: entries}}))
    pack.save_json(output/"native-proof.json", proof)
    layer, placed, surround, plan = pack.actual_layer(args.preset, appearance)
    layer.save(output/(args.preset+"-actual-parts-rgba.png"))
    for mode in ("parts", "official", "complete"):
        for label, colour in (("dark", "#33373a"), ("light", "#a2a4a6")):
            pack.render_scene(args.preset, mode, Image.new("RGBA", layer.size, colour), appearance, output).convert("RGB").save(output/f"{args.preset}-{mode}-{label}.png")
    assert pack.digest(args.capture.read_bytes()) == gameplay.CAPTURE_HASH
    with Image.open(args.capture) as source:
        background = ImageOps.fit(source.crop(gameplay.WALL).convert("RGBA"), layer.size, Image.Resampling.LANCZOS)
        frame = pack.render_scene(args.preset, "complete", background, appearance, output).convert("RGB")
        gameplay.add_demo_content(frame, source, pack.GEOMETRY[args.preset], args.preset, Path("C:/Windows/Fonts/malgun.ttf"))
    frame.save(output/(args.preset+"-gameplay-sample.png"))
    v = pack.GEOMETRY[args.preset]
    top, split = v["surface_bounds"]["top"], v["surface_bounds"]["split"]
    b = v["border"]
    left, y, right, _ = map(int, v["desired_surround_outer"])
    for side, x1, x2 in (("left", 0, left+12*b), ("right", right-12*b, v["screen"][0])):
        frame.crop((x1, y-top-2*b, x2, split-top+6*b)).save(output/f"{args.preset}-gameplay-{side}-1x.png")
    print("NATIVE_PREVIEW", output, "material_crops", proof["native_materials"], "resampling_attempts", proof["resampling_attempts"], flush=True)


if __name__ == "__main__":
    main()
