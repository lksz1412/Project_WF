import ast
import copy
import runpy
from pathlib import Path
repo=Path(__file__).resolve().parents[5]
path=repo/"Collection/tests/layoutv2/run.py"
body=[n for n in ast.parse(path.read_text(encoding="utf-8-sig")).body if isinstance(n,(ast.Import,ast.ImportFrom,ast.FunctionDef,ast.Assign))]
scope={"__file__":str(path),"__name__":"remaining_harness"}
exec(compile(ast.Module(body=body,type_ignores=[]),str(path),"exec"),scope)
scope["ADDON_VERSIONS"]["Grid2"]="4.1.13"
def init(s):
 s.lua.execute('TEST_selfFill.Grid2={sv="Grid2DB",values={profileKeys={["Hero - Realm"]="Hero - Realm"}}}')
fresh=scope["session"]("uhd",2160,3840,ui=.64,after=("Grid2",),before_boot=init)
saved=scope["carry"](fresh)
saved["DevilForever_CoreDB"]["preset"].pop("grid2Alignment",None)
p=saved["Grid2DB"]["namespaces"]["Grid2Layout"]["profiles"]["Hero - Realm"]
p["PosX"],p["PosY"]=-412*(768/2160),-1265*(768/2160)
before=(p["PosX"],p["PosY"])
combat=scope["session"]("uhd",2160,3840,saved,ui=.64,after=("Grid2",),before_boot=lambda s:s.lua.execute("TEST_combat=true"))
got=combat.sv("Grid2DB")["namespaces"]["Grid2Layout"]["profiles"]["Hero - Realm"]
assert (got["PosX"],got["PosY"])==before
combat.combat(False)
got=combat.sv("Grid2DB")["namespaces"]["Grid2Layout"]["profiles"]["Hero - Realm"]
assert abs(got["PosX"]+411*(768/2160))<1e-7 and abs(got["PosY"]+1266*(768/2160))<1e-7
foreign=copy.deepcopy(saved)
for marks in foreign["DevilForever_CoreDB"]["preset"]["fragments"].values():marks.pop("Grid2DB/Grid2Layout@profile:Hero - Realm",None)
foreign_session=scope["session"]("uhd",2160,3840,foreign,ui=.64,after=("Grid2",))
p=foreign_session.sv("Grid2DB")["namespaces"]["Grid2Layout"]["profiles"]["Hero - Realm"]
assert (p["PosX"],p["PosY"])==before
native=(repo/"Collection/AddOns/Grid2/GridLayout.lua").read_text(encoding="utf-8-sig")
fresh.lua.execute("""
 Grid2Layout={db={profile=Grid2DB.namespaces.Grid2Layout.profiles['Hero - Realm']},Debug=function() end}
 Grid2Layout.frame={frameBack={ClearAllPoints=function() end,SetPoint=function() end},
 SetScale=function(self,s) self.scale=s end,GetEffectiveScale=function(self) return self.scale*.64 end,
 ClearAllPoints=function() end,SetPoint=function(self,...) self.point={...} end}
""")
for start,end in [("function Grid2Layout:RestorePosition()","function Grid2Layout:ResetPosition()"),("function Grid2Layout:GetFramePosition(f)","function Grid2Layout:SnapHeaderToPoint")]:
 fresh.lua.execute(native[native.index(start):native.index(end,native.index(start))])
fresh.lua.execute("""
 Grid2Layout:RestorePosition()
 local f=Grid2Layout.frame;local scale=f:GetEffectiveScale()/(768/2160)
 assert(f.point[1]=='TOPRIGHT' and math.abs(3840+f.point[2]*scale-3429)<.001 and math.abs(-f.point[3]*scale-1266)<.001)
""")
assert not combat.errors()+foreign_session.errors()+fresh.errors()
print("PASS Grid2 combat defer, foreign receipt protection, actual native RestorePosition/GetFramePosition .64")
first=runpy.run_path(str(repo/"Collection/tests/firststart/run.py"),run_name="selected_firststart")
names={"party_command_moves_grid2_only_from_the_earlier_default_spot","grid2_spot_follows_the_layout_request","grid2_cells_follow_the_layout"}
for fn in first["CASES"]:
 if fn.__name__ in names:
  fn();print("PASS",fn.__name__)
print("PASS firststart selected=3")
