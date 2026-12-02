"""Finish the existing 2ed5e5f5 Alliance presentation with native inspection crops."""
import hashlib
import subprocess

from PIL import Image

import native_redraw as native


def main():
    theme="alliance"
    out=native.output_for(theme)
    for preset in ("fhd","qhd","uhd"):
        sample=out/f"{preset}-gameplay-sample.png"
        original=subprocess.check_output(["git","-C",str(native.ROOT),"show",
                                          "2ed5e5f5:"+sample.relative_to(native.ROOT).as_posix()])
        if hashlib.sha256(sample.read_bytes()).digest()!=hashlib.sha256(original).digest():
            raise ValueError(f"{sample} differs from the specified Alliance sample")
    g=native.GEOM["uhd"]
    top,split=g["surface_bounds"]["top"],g["surface_bounds"]["split"]
    b=g["border"]
    x1,y1,x2,_=g["desired_surround_outer"]
    with Image.open(out/"uhd-gameplay-sample.png") as frame:
        for side,left,right in (("left",0,x1+12*b),("right",x2-12*b,g["screen"][0])):
            native.save_image(out/f"uhd-corner-{side}-1x.png",frame.crop((left,y1-top-2*b,right,split-top+6*b)))
        x=g["joints"][0]
        native.save_image(out/"uhd-divider-1x.png",frame.crop((x-7*b,g["ribbon"][1]-top,x+7*b,g["status"][3]-top)))
    base=native.actual_parts(theme,"uhd")
    bg=Image.new("RGBA",base.size,"#33373a")
    bg.alpha_composite(base)
    native.save_image(out/"uhd-parts-dark.png",bg.convert("RGB"))
    print("Alliance: three archived gameplay samples verified, three native crops, one Lua-only base preview")


if __name__=="__main__":
    main()
