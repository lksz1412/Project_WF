"""Register a shortened straight run of each Alliance HUD at its native pixel size for painting."""
import json
from pathlib import Path

from PIL import Image, ImageDraw


ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "artwork/faction-redraw/alliance"
CANVAS = (1536, 1024)
MATTE, PEWTER, APRON = "#505459", "#77746d", "#323237"
GOLD, NAVY = "#a38a59", "#111c2a"


def layout(preset):
    first, last, split = 48, 1488, 480
    screen_width = preset["screen"][0]
    outer = preset["desired_surround_outer"]
    shift = split - preset["surface_bounds"]["split"]
    b = preset["border"]
    x1, y1 = first + round(outer[0]), round(outer[1]) + shift
    x2, y2 = last - round(screen_width - outer[2]), round(outer[3]) + shift
    joints = [first + round(x * (last - first) / screen_width) for x in preset["joints"]]
    status = [first, preset["status"][1] + shift, last, preset["status"][3] + shift]
    return dict(origin_x=first, end_x=last, split=split, outer=[x1, y1, x2, y2],
                inner=[x1+b, y1+b, x2-b, y2-b], joints=joints, status=status,
                bottom=status[3], border=b, left_box=[first, y1, x1, split],
                right_box=[x2, y1, last, split], rail_x=640, post_x=joints[0])


def curve(start, control_a, control_b, end):
    points = []
    for step in range(21):
        t = step / 20
        u = 1 - t
        points.append(tuple(round(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*d)
                            for a, b, c, d in zip(start, control_a, control_b, end)))
    return points


def left_shoulder(g):
    # The bend is dimensioned by the local bar height. Longer screens gain a straight run.
    left, top, wall, split = g["left_box"]
    b = g["border"]
    span, height = wall-left, split-top
    radius = min(round(.75*height), round(.58*span))
    ledge = split - 2*b - 4
    heel = wall - min(radius*2, span-2)
    nose = min(1.5*b, (heel-left)*.36)
    edge = curve((left, split-b), (left+nose*.18, ledge+2),
                 (left+nose*.65, ledge), (left+nose, ledge))
    edge += curve(edge[-1], (left+nose+2, ledge), (heel-2, ledge), (heel, ledge))
    elbow = (wall-radius*.31, top+height*.32)
    edge += curve(edge[-1], (heel+radius*.78, ledge), (elbow[0]-radius*.12, elbow[1]+radius*.81), elbow)
    edge += curve(elbow, (wall-radius*.27, top+height*.06), (wall-radius*.13, top), (wall, top))
    return edge


def render(g):
    image = Image.new("RGB", CANVAS, MATTE)
    pen = ImageDraw.Draw(image)
    left, right, split, b = g["origin_x"], g["end_x"], g["split"], g["border"]
    top, foot = g["outer"][1], g["bottom"]
    profile = left_shoulder(g)
    reflect = lambda pt: (left + right - 1 - pt[0], pt[1])
    outline = profile + [reflect(pt) for pt in reversed(profile)] + [(right-1, foot-1), (left, foot-1)]
    pen.polygon(outline, fill=PEWTER)
    pen.line(profile + [reflect(pt) for pt in reversed(profile)], fill="#99968f", width=1)

    # One dark front and one lip below it span the window and both end castings together.
    pen.rectangle((left, split+1, right-1, split+b-1), fill=APRON)
    pen.line((left, split, right-1, split), fill="#a09c94", width=1)
    status_top = g["status"][1]
    pen.rectangle((left, status_top, right-1, foot-1), fill="#242730")
    pen.line((left, foot-2, right-1, foot-2), fill="#686763", width=1)

    x1,y1,x2,y2 = g["outer"]
    ix,iy,ex,ey = g["inner"]
    inner_bead = max(1, round(b*.17))
    pen.rounded_rectangle((ix-inner_bead,iy-inner_bead,ex+inner_bead-1,ey+inner_bead-1),
                          radius=max(2,b-1), fill=GOLD)
    pen.rounded_rectangle((ix,iy,ex-1,ey-1), radius=max(1,b-2), fill=NAVY)
    bounds = [left]+g["joints"]+[right]
    for i, (a, z) in enumerate(zip(bounds, bounds[1:])):
        a += b if i == 0 else b+1
        z -= b if i == len(bounds)-2 else b+1
        inner = (a, split+b, z-1, status_top-b-1)
        pen.rounded_rectangle((a-inner_bead,split+b-inner_bead,z+inner_bead-1,status_top-b+inner_bead-1),
                              radius=max(2, b//2), fill=GOLD)
        pen.rounded_rectangle(inner, radius=max(1, b//3), fill=NAVY)
    # Paired recessed channels keep a narrow metal web at each lower division.
    for centre in g["joints"]:
        pen.rectangle((centre-b+2,split+b+1,centre+b-2,status_top-b-2), fill=APRON)
        pen.line((centre,split+b+1,centre,status_top-b-2), fill="#5c5b56", width=max(1,b//4))

    # Leaf size is local to the return, including on the long 4K end.
    end_width = x1-left
    height = split-top
    length = min(round(height*.84), round(end_width*.60))
    root_x = x1 - min(round(.40*height), round(.20*end_width))
    root_y = split - max(2, b//3)
    for k, (dx, dy) in enumerate(((1,.20), (.96,.15), (.82,.10))):
        tip = (root_x-round(length*dx), root_y-round(height*dy))
        root = (root_x-round(k*length*.09), root_y)
        stroke = curve(tip, (tip[0]+length*.4,tip[1]), (root[0]-length*.21,root_y), root)
        for side in (stroke, [reflect(pt) for pt in stroke]):
            pen.line(side, fill="#b2aaa0", width=max(1, b//5))
    return image


def main():
    presets = json.loads((ROOT/"geometry.json").read_text(encoding="utf-8"))["presets"]
    guides = {key: layout(value) for key, value in presets.items()}
    for key, item in guides.items():
        render(item).save(ART / f"{key}-native-layout.png")
    (ART/"native-layout.json").write_text(
        json.dumps(dict(canvas=CANVAS, presets=guides), indent=2)+"\n", encoding="utf-8")


if __name__ == "__main__":
    main()
