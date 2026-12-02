"""Carve a stair of granite ashlar with two forged bronze dogs and octagonal bolts."""
import math
import sys
import numpy as np

import native_redraw as native

THEME="dwarf"
CHAT="#14110F"
STUD="#9C6B32"
STATUS=("#302e2d","stone")
RAIL=("#2b2827","#9e8c75","#716961","#484440","#8c653b","#32261f")
DIVIDER_SPAN=6.5
COLOURS={"granite":("#4A4644","stone"),"facet":("#7C7670","stone"),"bed":("#353231","stone"),
         "bronze":("#9C6B32","metal"),"copper":("#6A3E22","metal"),"lip":("#bd9257","metal")}


def corner(p):
    ledges={"fhd":[(.04,.83),(.35,.65),(.60,.42),(.78,.22)],
            "qhd":[(.02,.855),(.27,.72),(.49,.535),(.66,.35),(.84,.18)],
            "uhd":[(.015,.87),(.22,.75),(.40,.59),(.57,.45),(.71,.29),(.86,.135)]}[p.preset]
    for i,(u,y) in enumerate(ledges):
        end=1.025
        nose=min(.055,max(.015,5/p.w))
        outline=[(u-.02,1.03),(u-.02,y+.10),(u+nose,y),(end,y),(end,1.04)]
        p.face(outline,"bed",4)
        p.face([(u+nose,y+.06),(end,y+.06),(end,.985),(u+nose,.985),(u,y+.91*(1-y))],"granite",3.5)
        p.face([(u-.02,y+.1),(u+nose,y),(end,y),(end,y+.058),(u+nose*1.5,y+.065),(u+.006,y+.13)],"facet",1.5)
        if i:
            p.stroke([(u+nose,.96),(u+nose+.018,.87),(u+nose-.004,.78)],"#292726",1.5)
    # A pair of cranked dogs spans separate stone courses.
    for j,(u,y) in enumerate(((.43,.64),(.78,.34))):
        dx=min(.16,.42*p.h/p.w)
        points=[(u-dx*.10,y+.08),(u+dx*.27,y-.055),(u+dx*.94,y-.055),(u+dx*1.10,y+.02),
                (u+dx*1.06,y+.33),(u+dx*.75,y+.43),(u+dx*.54,y+.37),(u+dx*.70,y+.27),
                (u+dx*.70,y+.075),(u+dx*.37,y+.075),(u+dx*.13,y+.19)]
        p.face(points,"copper",3)
        p.face([(x,y2-.026) for x,y2 in points],"bronze",2.5)
        p.stroke(points[1:3],"lip",1.7)
        p.bolt(u+.82*dx,y+.057,min(p.h*.072,p.w*.058),"bronze",sides=8,slotted=True)
    p.face([(-.01,1.01),(-.01,.955),(.025,.86),(.081,.86),(.103,.902),(.065,.918),(.046,.984)],"facet",1.5)
    p.stroke([(.045,.98),(.092,.941),(.13,.941)],"copper",2)


def post(p):
    p.rect(-.02,-.02,1.02,1.02,"bed",2)
    p.face([(.10,0),(.78,-.02),(.91,.10),(.84,.87),(.73,1.02),(.14,1.02)],"granite",2.6)
    p.face([(.07,.04),(.24,0),(.31,.11),(.21,.40),(.19,.82),(.09,.94)],"facet",1.6)
    for i,y in enumerate((.19,.49,.79)):
        d=(.028,-.022,.028)[i]
        p.face([(-.05,y),(.76,y-d),(1.05,y-d+.025),(1.05,y+.063),(.72,y+.068-d),(-.05,y+.08)],"bronze",2.2)
        p.stroke([(0,y+.012),(.72,y+.013-d)],"lip",1.2)
        p.bolt(.68,y+.04-d,max(1,p.w*.085),"copper",8)
    p.stroke([(.29,.34),(.54,.38),(.48,.43),(.65,.45)],"bed",1.4)


def trim(p,loc):
    if loc=="top":
        p.face([(.07,.43),(.19,.17),(.81,.17),(.93,.43),(.83,.62),(.61,.64),(.59,.97),
                (.40,.97),(.37,.64),(.18,.62)],"copper",1.7)
        p.bolt(.5,.40,max(1.5,p.h*.30),"bronze",8,True)
    else:
        p.face([(.5,.02),(.71,.61),(.94,.89),(.89,.96),(.09,.96),(.06,.90),(.29,.62)],"bronze",2.5)
        p.face([(.50,.32),(.65,.82),(.32,.82)],"copper",1.5)


def status_detail(rgb,x,y,h,preset):
    rgb[-2]=[105,74,44]+2*np.cos(x[-2,:,None]*math.pi/16)
    rgb[-1]=[40,36,32]


if __name__=="__main__":
    native.build(sys.modules[__name__])
