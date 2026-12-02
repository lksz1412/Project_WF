"""Paint dark Horde forgings with three tooth points, crossed ties and a split pennon."""
import sys
import numpy as np

import native_redraw as native
from native_paint import bezier

THEME="horde"
CHAT="#1A0F0B"
RAIL=("#292421","#8A7F72","#625950","#332e29","#695746","#221c19")
STATUS=("#2A2522","metal")
STUD="#A07A3A"
DIVIDER_SPAN=6
COLOURS={"iron":("#2A2522","metal"),"wear":("#8A7F72","metal"),"plate":("#514b46","metal"),
         "leather":("#6E2A1C","leather"),"cord":("#9b5438","leather"),
         "cloth":("#8E1F17","cloth"),"brass":(STUD,"metal")}


def corner(p):
    knee,shoulder,tips={"fhd":(.34,.67,(.34,.57,.79)),
                        "qhd":(.48,.79,(.48,.67,.84)),
                        "uhd":(.53,.81,(.55,.70,.84))}[p.preset]
    top=bezier((-.04,.99),(-.01,.87),(.025,.84),(.09,.845))
    top+=bezier(top[-1],(knee,.839),(shoulder,.69),(.963,.105))
    top+=[(.99,.07),(1.04,.07)]
    p.face(top+[(1.04,1.04),(-.04,1.04)],"iron",4)
    edge=lambda u: float(np.interp(u,*zip(*top)))
    for i,u in enumerate(tips):
        y=edge(u)
        span=min(.075,(.09*p.h)/p.w)
        rise=(.12,.17,.19)[i]
        tooth=[(u-span,y+.027),(u+span*.14,y-rise),(u+span*1.35,y-.04),(u+span*1.66,y+.04)]
        p.face(tooth,"wear",1.6)
        p.face([tooth[1],tooth[2],tooth[3],(u+.24*span,y)],"plate",.7)
    panel=top+[(1.025,.47),(.79,.76),(.49,.89),(.16,.93),(-.01,.947)]
    p.face(panel,"plate",3.5)
    p.stroke(top,"wear",2.5,1)
    lower=bezier((-.01,.98),(.25,.98),(.68,.95),(.78,.81))
    lower+=bezier(lower[-1],(.86,.74),(.94,.56),(1.04,.55))
    p.face(lower+[(1.05,1.08),(-.01,1.08)],"leather",2)
    seam=bezier((.23,.97),(.57,.97),(.91,.84),(1.02,.48))
    p.face(seam+[(1.02,.62),(.83,.91),(.61,.975),(.25,1.0)],"iron",2)
    p.stroke(seam,"wear",1.3)
    # The lacing crosses the broad socket; its two straps have different tension.
    for a,b in (((.77,edge(.77)+.045),(.965,.92)),((.97,edge(.97)+.10),(.79,.905))):
        points=bezier(a,((a[0]+b[0])*.5,a[1]+.08),((a[0]+b[0])*.5,b[1]-.13),b)
        p.stroke(points,"#241813",max(3,p.h*.092),1.2)
        p.stroke(points,"leather",max(2,p.h*.069),2)
        p.stroke([(x-.003,y-.006) for x,y in points],"cord",1.3)
        p.bolt(a[0],a[1],max(1.3,p.h*.027),"brass")
    p.face([(-.012,.929),(.067,.877),(.179,.908),(.203,.947),(.148,.934),
            (.167,.978),(.101,.951),(.025,1.014),(-.012,1.014)],"cloth",1)
    p.face([(-.018,1.01),(.006,.923),(.035,.875),(.089,.874),(.070,.923),(.025,.955),(.018,1.01)],"plate",2)
    for u in (.34,.63):
        p.bolt(u,(edge(u)+.94)/2,min(.041*p.h,.034*p.w),"brass")


def post(p):
    p.rect(-.1,-.1,1.1,1.1,"iron",3)
    p.face([(.07,-.04),(.79,-.04),(.9,.22),(.69,.53),(.88,.91),(.75,1.03),(.08,1.03)],"plate",3)
    p.stroke([(.10,0),(.10,1)],"wear",1.5)
    rise={"fhd":.044,"qhd":.054,"uhd":.064}[p.preset]
    for j,centre in enumerate((.30,.69)):
        delta=rise if j==0 else -rise
        points=[(-.08,centre-delta), (1.08,centre+delta), (1.08,centre+delta+.078),(-.08,centre-delta+.078)]
        p.face(points,"leather",3)
        p.stroke(points[:2],"cord",2)
        p.bolt(.75,centre+.043+delta*.48,max(1.2,p.w*.10),"brass")


def trim(p,loc):
    if loc=="top":
        for shift in (0,.45):
            p.face([(.12+shift,.50),(.20+shift,.025),(.33+shift,.47),(.38+shift,.57)],"wear",2)
        p.face([(.07,.44),(.91,.44),(.84,.64),(.65,.66),(.62,.99),(.39,.99),(.34,.66),(.13,.64)],"plate",2)
        p.bolt(.50,.52,max(1.25,p.h*.13),"brass")
    else:
        p.face([(.38,.04),(.62,.04),(.65,.61),(.91,.75),(.96,.96),(.04,.96),(.09,.75),(.35,.61)],"plate",2.1)
        p.stroke([(.10,.78),(.35,.73),(.65,.73),(.90,.78)],"wear",1.6)


def status_detail(rgb,x,y,h,preset):
    rgb[h-5]=[85,43,30]+2*np.sin(x[h-5,:,None]*np.pi/16)
    rgb[-2]=[31,27,24]
    rgb[-1]=[104,94,82]+3*np.sin(x[-1,:,None]*np.pi/16)


if __name__=="__main__":
    native.build(sys.modules[__name__])
