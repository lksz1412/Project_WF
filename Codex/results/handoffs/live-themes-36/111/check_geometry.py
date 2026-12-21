"""Evaluate the changed layout flow and exact conditional overlaps using the existing harness."""
import ast
import copy
import json
from pathlib import Path
repo=Path(__file__).resolve().parents[5]
path=repo/"Collection/tests/layoutv2/run.py"
tree=ast.parse(path.read_text(encoding="utf-8-sig"))
keep=[n for n in tree.body if isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.Assign))]
space={"__file__":str(path),"__name__":"geometry_harness"}
exec(compile(ast.Module(body=keep,type_ignores=[]),str(path),"exec"),space)
space["ADDON_VERSIONS"]["Grid2"]="4.1.13"
reports={}
for mode,w,h in [("fhd",1920,1080),("qhd",2560,1440),("uhd",3840,2160)]:
 rects,raid,party=space["default_screen_map"](mode,w,h)
 damage,threat=rects["details 1"],rects["details 2"]
 assert abs(raid[0]+raid[2]+8-damage[0])<1e-6
 assert raid[0]+raid[2]==party[0]+party[2] and raid[1]==party[1]
 assert abs(raid[1]-(threat[1]-17))<1e-6
 assert abs(raid[1]+raid[3]-(damage[1]+damage[3]))<1
 assert damage[1]-(threat[1]+threat[3])==20
 hits={}
 for kind,box in [("raid",raid),("party",party)]:
  names=sorted(k for k,r in rects.items() if space["overlaps"](box,r))
  assert names==space["KNOWN_OVERLAP"][f"{mode} {w} {kind}"]
  assert not any(k in names for k in ["unit 플레이어","unit 대상","edit appearance.upper","dominos totem","dominos pet"])
  hits[kind]={name:rects[name] for name in names}
 reports[mode]={"raid":raid,"party":party,"details_damage":damage,"details_threat":threat,"conditional_hits":hits}
 print("PASS geometry",mode,"raid",raid,"party",party,"conditional_hits",{k:len(v) for k,v in hits.items()})
 factor=768/h
 def native_grid_init(s):
  s.lua.execute('Grid2Layout={RestorePosition=function() error("called before native initialization") end}; TEST_selfFill.Grid2={sv="Grid2DB",values={profileKeys={["Hero - Realm"]="Hero - Realm"}}}')
 fresh=space["session"](mode,h,w,ui=.64,after=("Grid2",),before_boot=native_grid_init)
 sv=space["carry"](fresh)
 profile=sv["Grid2DB"]["profileKeys"]["Hero - Realm"]
 layout=sv["Grid2DB"]["namespaces"]["Grid2Layout"]["profiles"][profile]
 assert abs(layout["ScaleSize"]-factor)<1e-8
 want=(layout["PosX"],layout["PosY"])
 old={"fhd":(-247,-259),"qhd":(-330,-346),"uhd":(-495,-518)}[mode]
 for position,manual in [(old,False),((old[0]+30,old[1]+30),True)]+([((-412,-1265),False)] if mode=="uhd" else []):
  saved=copy.deepcopy(sv)
  saved["DevilForever_CoreDB"]["preset"].pop("grid2Alignment",None)
  p=saved["Grid2DB"]["namespaces"]["Grid2Layout"]["profiles"][profile]
  p["PosX"],p["PosY"]=position[0]*factor,position[1]*factor
  p["FrameDisplay"]="Raid";p["layouts"]={"party":"By Group","raid":"By Group"}
  before=copy.deepcopy(p)
  changed=space["session"](mode,h,w,saved,ui=.64,after=("Grid2",))
  got=changed.sv("Grid2DB")["namespaces"]["Grid2Layout"]["profiles"][profile]
  expected=(before["PosX"],before["PosY"]) if manual else want
  assert abs(got["PosX"]-expected[0])<1e-7 and abs(got["PosY"]-expected[1])<1e-7
  assert got["FrameDisplay"]=="Raid" and got["layouts"]==before["layouts"]
  later=space["carry"](changed)
  later["Grid2DB"]["namespaces"]["Grid2Layout"]["profiles"][profile]["PosX"]=999
  again=space["session"](mode,h,w,later,ui=.64,after=("Grid2",))
  assert again.sv("Grid2DB")["namespaces"]["Grid2Layout"]["profiles"][profile]["PosX"]==999
  assert not fresh.errors()+changed.errors()+again.errors()
 print("PASS lifecycle",mode,"fresh .64, earlier/current alignment, second load/manual protection, Raid/ByGroup retained, early native frame safe")
Path(__file__).with_name("geometry.json").write_text(json.dumps(reports,ensure_ascii=False,indent=2),encoding="utf-8")
print("PASS 111 geometry and Grid2 lifecycle")
