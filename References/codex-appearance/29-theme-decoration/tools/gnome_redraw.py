"""Machine an open gear train and a painted conduit into a riveted purple-steel housing."""
import math
import sys
import numpy as np

import native_redraw as native
from native_paint import bezier

THEME="gnome"
CHAT="#15111C"
STUD="#AD8B53"
STATUS=("#373940","metal")
RAIL=("#22242b","#b08a3e","#77767b","#44414d","#715681","#302633")
DIVIDER_SPAN=6.8
COLOURS={"brass":("#B08A3E","metal"),"steel":("#3A3D44","metal"),"purple":("#4B2F63","metal"),
         "pipe":("#2E8C8A","enamel"),"rim":("#d0ad63","metal"),"deep":("#28232c","metal")}


def gear(p,cx,cy,r,n,phase=0,colour="brass"):
    # Teeth and the open window are a single annular sector, with no filled hub.
    def polar(angle,length):
        return (cx+math.cos(angle)*length/p.w,cy+math.sin(angle)*length/p.h)
    delta=math.pi*2/n
    outer=[]
    for i in range(n//2+3):
        centre=math.pi-delta+phase+i*delta
        for f,k in ((-.50,.80),(-.31,.80),(-.21,1),(.17,1),(.30,.80)):
            outer.append(polar(centre+f*delta,r*k))
    begin=math.pi-delta+phase-.5*delta
    end=math.pi-delta+phase+(n//2+2+.30)*delta
    inner=[polar(t,.59*r) for t in np.linspace(end,begin,60)]
    p.face(outer+inner,colour,max(1.3,r*.058),1.15)
    p.stroke([polar(t,.65*r) for t in np.linspace(begin,end,60)],"rim",1.3)
    for t in np.linspace(math.pi*1.12,math.pi*1.91,4)+phase:
        p.stroke([polar(t,.15*r),polar(t,.63*r)],colour,max(1.3,r*.088),2)


def corner(p):
    radius=min({"fhd":.81,"qhd":.76,"uhd":.83}[p.preset]*p.h,.60*p.w)
    large=1-.18*radius/p.w
    small_r=radius*{"fhd":.39,"qhd":.43,"uhd":.46}[p.preset]
    small=large-(radius+small_r)*.82/p.w
    shoulder=max(.14,small-.85*small_r/p.w)
    line=bezier((-.025,.981),(.01,.86),(.03,.80),(.09,.81))
    line+=bezier(line[-1],(shoulder*.55,.82),(shoulder,.78),(small,.65))
    line+=bezier(line[-1],(large-.6*radius/p.w,.54),(large-.4*radius/p.w,.29),(1.03,.21))
    p.face(line+[(1.03,1.09),(-.02,1.09)],"steel",3.2)
    inset=bezier((.04,.93),(.19,.91),(small*.74,.88),(small,.76))
    inset+=bezier(inset[-1],(large-.77*radius/p.w,.68),(large-.48*radius/p.w,.42),(1.045,.33))
    p.face(inset+[(1.045,.98),(.035,.98)],"purple",2.8)
    for x in np.linspace(.10,max(.12,shoulder-.04),{"fhd":2,"qhd":3,"uhd":5}[p.preset]):
        p.bolt(x,.934,min(.024*p.h,.025*p.w),"brass",8,True)
    gear(p,small,.975,small_r,12,math.pi/12,"brass")
    gear(p,large,.965,radius,{"fhd":14,"qhd":18,"uhd":22}[p.preset],-.045,"brass")
    pipe=bezier((-.03,.995),(.03,.92),(.05,.88),(.14,.88))
    pipe+=bezier(pipe[-1],(shoulder*.7,.865),(max(.14,small-.9*small_r/p.w),.85),(small-.83*small_r/p.w,.70))
    p.stroke(pipe,"deep",max(3,p.h*.062),1)
    p.stroke(pipe,"pipe",max(2.2,p.h*.043),1.4)
    for u in (.27,.69):
        a=pipe[int(u*(len(pipe)-1))]
        p.stroke([(a[0],a[1]-.035),(a[0]+.002,a[1]+.035)],"brass",max(2,p.h*.043),1.6)
    gear(p,.014,.997,min(.12*p.h,.10*p.w),10,0,"brass")


def post(p):
    p.rect(-.1,-.1,1.1,1.1,"steel",3)
    p.rect(.13,-.05,.66,1.05,"purple",2.5)
    for y in (.14,.48,.82):
        p.rect(.02,y,.99,y+.048,"brass",2)
    p.stroke([(.59,0),(.59,.23),(.72,.26),(.72,.65),(.56,.69),(.56,1)],"deep",max(3,p.w*.27),1.3)
    p.stroke([(.59,0),(.59,.23),(.72,.26),(.72,.65),(.56,.69),(.56,1)],"pipe",max(2,p.w*.17),1.2)
    for y,u in ((.18,.59),(.55,.72),(.87,.56)):
        p.rect(u-.16,y,u+.16,y+.025,"brass",1.4)
    for y in (.32,.74):
        p.bolt(.28,y,max(1,p.w*.09),"brass",8,True)


def trim(p,loc):
    if loc=="top":
        p.face([(.13,.5),(.85,.48),(.91,.62),(.62,.73),(.60,.98),(.40,.98),(.37,.74),(.10,.64)],"purple",2)
        gear(p,.5,.69,p.h*.58,14,.07)
    else:
        p.rect(.40,.08,.60,.73,"steel",1.5)
        p.face([(.38,.48),(.64,.48),(.71,.66),(.88,.7),(.88,.96),(.12,.96),(.12,.70),(.30,.66)],"brass",2)
        p.stroke([(.24,.80),(.74,.80)],"steel",1.5)


def status_detail(rgb,x,y,h,preset):
    for pos in (28,104,180,235):
        dy=y-h*.53
        dx=x-pos
        mask=dx*dx+dy*dy<3
        rgb[mask]=[65,64,67]
    rgb[-2]=[115,90,48]+2*np.sin(x[-2,:,None]*np.pi/16)
    rgb[-1]=[53,45,35]


if __name__=="__main__":
    native.build(sys.modules[__name__])
