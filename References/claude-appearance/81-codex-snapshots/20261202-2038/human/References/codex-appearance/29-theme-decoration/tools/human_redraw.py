"""Paint a limestone watchtower, stepped curtain wall and gold-bound blue cloth."""
import sys
import numpy as np

import native_redraw as native
from native_paint import bezier

THEME="human"
CHAT="#101A2A"
STUD="#BDA767"
STATUS=("#22406E","cloth")
RAIL=("#5a5754","#c9c3b4","#a5a093","#807b70","#b39b57","#353b48")
DIVIDER_SPAN=6.4
COLOURS={"stone":("#C9C3B4","stone"),"shade":("#7D786E","stone"),"light":("#ded7c4","stone"),
         "mortar":("#625e56","stone"),"navy":("#22406E","cloth"),"gold":("#C8A24A","metal")}


def corner(p):
    wall,steps={"fhd":(.42,2),"qhd":(.67,3),"uhd":(.76,4)}[p.preset]
    length=wall/steps
    # Each course is set separately. The outermost block returns down to the rail.
    for i in range(steps):
        x1=i*length
        x2=(i+1)*length+.014
        level=.86-.42*(i/(steps-1))
        p.rect(x1,level,x2,1.01,"shade",3)
        p.rect(x1+.008,level+.05,x2-.006,1.01,"stone",2.5)
        p.rect(x1-.002,level,x2,level+.048,"light",1.5)
        for j in range(1,4):
            y=.99-j*.113
            if y<level+.06:
                continue
            p.stroke([(x1,y),(x2,y)],"mortar",1.6)
            u=x1+length*(.32 if j%2 else .66)
            p.stroke([(u,y),(u,min(1,y+.112))],"shade",1.3)
        if i==0:
            p.face([(-.01,.94),(.02,.875),(.046,.85),(.07,.86),(.052,.91),(.023,.95),(.02,1.04),(-.01,1.04)],"shade")
    tw=1-wall
    p.face([(wall,.28),(wall+.14*tw,.18),(1.025,.16),(1.025,1.04),(wall,.99)],"shade",4)
    p.face([(wall+.07*tw,.26),(wall+.22*tw,.20),(wall+.92*tw,.21),(1.02,.25),
            (1.02,1.02),(wall+.14*tw,1.02),(wall+.07*tw,.94)],"stone",4)
    for i in range(4):
        y=.34+i*.157
        arc=bezier((wall+.05*tw,y),(wall+.34*tw,y+.052),(wall+.82*tw,y+.061),(1.035,y+.006))
        p.stroke(arc,"shade",2.6)
        p.stroke([(x,v+.016) for x,v in arc],"light",1)
        for offset in ((.22,.68) if i%2 else (.48,.90)):
            u=wall+tw*offset
            p.stroke([(u,y+.04),(u,y+.168)],"shade",1.5)
    p.face([(wall-.025,.21),(wall+.06*tw,.166),(1.03,.132),(1.03,.252),
            (wall+.52*tw,.29),(wall+.06*tw,.26),(wall-.025,.24)],"light",2.3)
    for i in range(3):
        u=wall+tw*(.01+i*.345)
        p.face([(u,.19),(u,.049-i*.003),(u+.19*tw,.035-i*.002),
                (u+.23*tw,.055),(u+.23*tw,.19)],"stone",2)
    cx=wall+.585*tw
    rx=tw*.143
    def arch(r,top,bottom):
        shape=[(cx-r,bottom),(cx-r,top+.10)]
        shape+=bezier(shape[-1],(cx-r,top-.025),(cx+r,top-.025),(cx+r,top+.10))
        return shape+[(cx+r,bottom)]
    p.face(arch(rx*1.3,.325,.70),"light",2)
    p.face(arch(rx,.365,.675),"mortar",1.5)
    p.face(arch(rx*.82,.392,.654),"#263242",1)
    p.stroke([(cx,.396),(cx,.65)],"#5c5d5c",1.4)
    u=wall+.16*tw
    pennon=[(u,.40),(u+.18*tw,.42),(u+.18*tw,.70),(u+.09*tw,.81),(u,.72)]
    p.face(pennon,"gold",1)
    p.face([(u+.025*tw,.435),(u+.151*tw,.45),(u+.15*tw,.68),(u+.09*tw,.75),(u+.03*tw,.692)],"navy",1)
    p.face([(wall-.02,.92),(wall+.18*tw,.89),(1.025,.895),(1.025,1.04),(wall-.028,1.04)],"shade",2.6)
    p.stroke([(wall-.02,.924),(wall+.18*tw,.898),(1.02,.902)],"stone",2)


def post(p):
    p.rect(-.1,-.05,1.1,1.05,"shade",2.5)
    rows={"fhd":6,"qhd":7,"uhd":8}[p.preset]
    for i in range(rows):
        y=i/rows
        seam=.38 if i%2 else .72
        for left,right in ((.12,seam-.015),(seam+.014,.89)):
            p.rect(left,y+.004,right,y+1/rows-.003,"stone",2.1)
    p.stroke([(.11,0),(.11,1)],"light",1.25)


def trim(p,loc):
    if loc=="top":
        p.rect(.12,.29,.88,.60,"shade",1.4)
        for x in (.15,.43,.71):
            p.rect(x,.055,x+.14,.42,"stone",1)
        p.face([(.09,.45),(.91,.45),(.84,.66),(.65,.66),(.60,.94),(.40,.94),(.35,.66),(.15,.66)],"stone",2)
    else:
        p.rect(.38,.06,.62,.78,"shade",1.5)
        p.face([(.39,.4),(.62,.4),(.69,.64),(.88,.64),(.94,.96),(.06,.96),(.12,.64),(.32,.64)],"stone",2)
        p.stroke([(.13,.71),(.87,.71)],"light",1.2)


def status_detail(rgb,x,y,h,preset):
    rgb[0]=[83,80,74]
    rgb[1]=[125,102,51]+2*np.sin(x[1,:,None]*np.pi/16)
    rgb[-2]=[118,96,47]+2*np.sin(x[-2,:,None]*np.pi/16)
    rgb[-1]=[71,69,64]


if __name__=="__main__":
    native.build(sys.modules[__name__])
