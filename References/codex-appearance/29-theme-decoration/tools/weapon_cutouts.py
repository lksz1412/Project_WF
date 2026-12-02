"""Matte the two supplied screen captures without altering decoded foreground RGB."""
import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

# These paths trace the silhouette on a two-times view of the original capture.
# Their transform only locates the matte in the original 800x600 pixel grid.
HAMMER = [
    (65,264),(72,245),(87,226),(106,211),(125,198),(140,187),(151,187),(164,207),
    (166,218),(183,222),(203,225),(213,209),(224,199),(258,199),(281,225),
    (286,238),(312,240),(347,241),(386,242),(437,244),(490,244),(540,245),
    (554,246),(554,229),(549,211),(538,191),(554,199),(546,186),(564,201),
    (559,184),(573,196),(570,178),(581,194),(587,213),(590,239),
    (597,225),(602,221),(616,225),(623,235),(640,236),(679,234),
    (691,220),(694,208),(729,207),(747,225),(754,235),(777,232),
    (783,230),(787,211),(805,207),(809,201),(810,185),(804,180),(802,158),
    (803,142),(813,130),(836,118),(767,118),(791,91),(815,67),(845,39),
    (855,37),(857,28),(1057,28),(1060,38),(1076,39),(1131,74),(1073,109),
    (1060,114),(1077,116),(1082,120),(1082,176),(1073,181),(1063,183),
    (1063,213),(1073,226),(1081,232),(1075,234),(1087,251),(1093,267),
    (1089,283),(1076,293),(1080,314),(1067,322),(1064,338),(1064,361),
    (1080,369),(1083,376),(1083,429),(1076,434),(1062,435),(1071,443),
    (1136,474),(1081,507),(1065,508),(1063,518),(860,518),(857,508),
    (843,507),(811,476),(783,451),(781,442),(811,432),(809,426),(800,418),
    (796,403),(795,386),(800,375),(805,370),(813,363),(813,342),
    (800,336),(787,332),(782,323),(781,316),(754,315),(745,325),(731,335),
    (705,334),(692,330),(682,318),(677,312),(624,310),(621,320),
    (613,325),(599,325),(596,316),(590,309),(582,328),(568,344),
    (550,356),(556,340),(548,346),(555,331),(544,336),(556,315),
    (557,305),(548,303),(479,301),(430,300),(379,301),(340,304),
    (302,312),(283,315),(269,330),(260,339),(225,340),(213,331),
    (202,312),(200,298),(164,325),(160,343),(149,364),(140,365),
    (124,357),(106,340),(85,327),(74,311),(67,292)]
SWORD = [
    (64,180),(74,159),(90,132),(96,118),(112,116),(142,122),(174,133),
    (202,147),(223,153),(404,153),(419,143),(438,137),(452,135),(465,142),
    (482,133),(467,113),(450,100),(411,99),(370,106),(385,83),(403,52),
    (490,47),(490,82),(499,105),(532,121),(547,116),(563,103),(570,91),
    (572,71),(583,80),(609,115),(624,137),(619,155),(618,181),(622,207),
    (633,229),(649,242),(670,248),(694,250),(715,246),(731,235),
    (743,219),(752,199),(755,181),(749,161),(1362,160),(1423,157),
    (1399,187),(1370,224),(1346,245),(1320,255),(1205,257),(1078,263),
    (957,271),(859,286),(780,302),(735,326),(690,355),(681,358),(650,343),
    (647,314),(629,298),(603,283),(582,279),(557,284),(544,297),
    (539,329),(530,378),(514,340),(506,322),(498,317),(491,327),
    (465,334),(453,332),(438,373),(433,384),(425,342),(420,323),
    (405,339),(375,338),(364,327),(352,342),(339,364),(337,326),
    (321,324),(302,316),(284,313),(259,318),(221,324),(244,302),(263,285),
    (279,258),(286,255),(308,270),(342,278),(381,282),(417,283),(447,280),
    (465,271),(474,258),(479,245),(472,225),(453,212),(440,214),(424,211),
    (409,205),(223,206),(193,223),(155,238),(114,244),(100,238),(84,217)]
UPPER_BLADE = [
    (682,18),(702,30),(724,39),(749,48),(771,53),(776,45),(794,65),
    (811,78),(837,88),(846,82),(859,86),(866,78),(872,79),(868,96),
    (886,99),(903,99),(899,85),(1119,100),(1127,102),(1161,120),
    (1207,148),(743,151),(741,139),(733,124),(717,114),(697,108),
    (676,109),(679,86),(684,58),(685,41)]
CAPTURES = {
    "doomhammer": dict(file="doomhammer-legion-artifact.jpg", origin=(125,128), contours=[HAMMER],
                       grip=(238,402,264), head=(490,142,675,388)),
    "shalamayne": dict(file="shalamayne-bfa-model.jpg", origin=(47,182), contours=[SWORD,UPPER_BLADE],
                       grip=(138,241,271), head=(220,190,741,375)),
}


def checksum(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def make_mask(rgb, record):
    prior = np.zeros(rgb.shape[:2], dtype=np.uint8)
    for outline in record["contours"]:
        coords = (np.array(outline, dtype=float)-[38,0])/2 + record["origin"]
        cv2.fillPoly(prior,[np.rint(coords*16).astype("int32")],255,shift=4)
    hard=cv2.erode(prior,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    outer=cv2.dilate(prior,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
    tri=np.full(prior.shape,cv2.GC_BGD,np.uint8)
    tri[outer>0]=cv2.GC_PR_BGD
    tri[prior>0]=cv2.GC_PR_FGD
    tri[hard>0]=cv2.GC_FGD
    cv2.setRNGSeed(7)
    cv2.grabCut(np.ascontiguousarray(rgb[:,:,::-1]),tri,None,np.zeros((1,65),float),np.zeros((1,65),float),5,cv2.GC_INIT_WITH_MASK)
    mask=np.uint8((tri==cv2.GC_FGD)|(tri==cv2.GC_PR_FGD))*255
    if record["file"].startswith("shalamayne"):
        # Open air between the upper blade's flat underside and the main blade.
        cv2.fillPoly(mask,[np.array([(399,258),(630,257),(635,257),(635,260),(400,262)],np.int32)],0)
    else:
        # Very dark edge pixels on this wedge merge with the patterned viewer ground.
        upper_wedge=[(490,184),(507,166),(526,149),(533,148),(535,142),(540,142),
                     (540,185),(531,187),(517,187),(511,190),(503,188),(495,186),(490,186)]
        cv2.fillPoly(mask,[np.array(upper_wedge,np.int32)],255)
        # Trace the low-contrast hair tips at native scale without changing their brown RGB.
        fur_outline=[(372,223),(378,225),(386,229),(381,224),(389,228),(393,235),
                     (392,224),(391,218),(396,223),(398,227),(400,234),(401,247),
                     (401,284),(398,293),(396,298),(396,292),(393,297),(389,299),
                     (387,302),(390,295),(380,304),(382,298),(388,289),(379,295),
                     (383,288),(386,282),(374,280),(374,251),(383,250),(381,243),(380,236)]
        mask[214:249,372:401]=0
        mask[281:309,374:401]=0
        cv2.fillPoly(mask,[np.array(fur_outline,np.int32)],255)
    alpha=cv2.GaussianBlur(mask,(3,3),.48)
    alpha[alpha<8]=0
    return alpha


def sword_halves(whole):
    """Level the grip-to-tip line so the point belongs to both lengthwise cuts."""
    alpha = np.asarray(whole)[:, :, 3]
    hilt = np.flatnonzero(alpha[:, 0])
    tip = np.flatnonzero(alpha[:, -1])
    angle = float(np.degrees(np.arctan2(tip.mean()-hilt.mean(), whole.width-1)))
    level = whole.rotate(angle, Image.Resampling.BICUBIC, expand=True)
    a = np.asarray(level)[:, :, 3]
    x0, _, x1, _ = level.getchannel("A").getbbox()
    end_rows = np.flatnonzero((a[:, x0] > 0) & (a[:, x1-1] > 0))
    if len(end_rows) < 2:
        raise ValueError("Sword point and pommel must span both sides of the handle cut")
    cut = int(end_rows[len(end_rows)//2])
    upper = level.crop((0, 0, level.width, cut))
    lower = level.crop((0, cut, level.width, level.height))
    return level, upper, lower, angle, cut


def register_r301(folder, original):
    level, upper, lower, angle, cut = sword_halves(original)
    files = {}
    for key, image in (("whole", level), ("upper", upper), ("lower", lower)):
        path = folder/f"shalamayne-r301-{key}.png"
        image.save(path, format="PNG")
        files[key] = dict(file=path.name, sha256=checksum(path), size=list(image.size))
    return dict(source="shalamayne-whole.png", source_sha256=checksum(folder/"shalamayne-whole.png"),
                level_angle_degrees=angle, sampling="bicubic, expand", cut_y=cut,
                split_axis="longitudinal", used_by="alliance", cutouts=files)


def run(source, result, split):
    result.mkdir(parents=True,exist_ok=True)
    records={}
    for name,info in CAPTURES.items():
        raw=source/info["file"]
        rgb=np.array(Image.open(raw).convert("RGB"))
        alpha=make_mask(rgb,info)
        rgba=np.dstack((rgb,alpha))
        rgba[alpha==0]=0
        full=Image.fromarray(rgba)
        crop=full.getchannel("A").getbbox()
        whole=full.crop(crop)
        x0,y0,x1,y1=crop
        g0,g1,cy=info["grip"]
        cutx=(g0+g1)//2-x0
        cuty=cy-y0
        transverse={"grip_end":(0,0,cutx,whole.height),"head_end":(cutx,0,whole.width,whole.height)}
        longitudinal={"upper":(0,0,whole.width,cuty),"lower":(0,cuty,whole.width,whole.height)}
        boxes={**transverse,**longitudinal}
        images={"whole":whole,**{key:whole.crop(box) for key,box in boxes.items()}}
        for pair in (transverse,longitudinal):
            rebuilt=Image.new("RGBA",whole.size)
            for key,box in pair.items():
                rebuilt.paste(images[key],box[:2])
            assert rebuilt.tobytes()==whole.tobytes()
        fg=np.asarray(whole)[:,:,3]>0
        assert np.array_equal(np.asarray(whole)[:,:,:3][fg],rgb[y0:y1,x0:x1][fg])
        props={}
        for key,image in images.items():
            dest=result/(name+"-"+key.replace("_","-")+".png")
            image.save(dest,optimize=True)
            props[key]=dest.name
        head=info["head"]
        props.update(source="References/claude-appearance/81-weapon-refs/browser/"+raw.name, source_sha256=checksum(raw),
                     crop_rect=list(crop), source_grip_cut_x=(g0+g1)//2, cut_x=cutx,
                     source_grip_center_y=cy,cut_y=cuty,split_axis=split, source_usable_grip_endpoints=[g0,g1],
                     grip_centerline=[[g0-x0,cy-y0],[g1-x0,cy-y0]],
                     head_bounds=[max(head[0]-x0,0),max(head[1]-y0,0),min(head[2]-x0,whole.width),min(head[3]-y0,whole.height)],
                     foreground_source_rgb_mismatches=0, rejoined_rgba_mismatches=0,edge_softening_sigma_px=.48,
                     sha256={k:checksum(result/props[k]) for k in images},source_boxes=boxes)
        if name == "shalamayne":
            props["r301"] = register_r301(result, whole)
        records[name]=props
    (result/"registration.json").write_text(json.dumps({"weapons":records},indent=2)+"\n",encoding="utf8")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("source",type=Path)
    p.add_argument("result",type=Path)
    p.add_argument("--split",choices=("transverse","longitudinal"),default="transverse")
    args=p.parse_args()
    run(args.source,args.result,args.split)
