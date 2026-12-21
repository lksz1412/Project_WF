"""Run the real PowerBar -> BarModules -> public/native control chain with client stubs."""
from pathlib import Path
import argparse
import subprocess
import runpy
from lupa import lua51

ROOT = Path(__file__).resolve().parents[5]
SOURCE = ROOT / "Collection/AddOns/PitBull4"
STUBS = r"""
local function noop() end
function object()
  local o = {width=200,height=20,alpha=1,rgb={1,1,1},shown=true}
  function o:SetWidth(v) self.width=v end
  function o:SetHeight(v) self.height=v end
  function o:GetWidth() return self.width end
  function o:GetHeight() return self.height end
  function o:SetAlpha(a) self.alpha=a end
  function o:GetAlpha() return self.alpha end
  function o:SetVertexColor(...) self.rgb={...} end
  function o:GetVertexColor() return unpack(self.rgb) end
  function o:SetTexture(v) self.texture=v;self.atlas=nil end
  function o:GetTexture() return self.texture end
  function o:SetAtlas(v) self.atlas=v end
  function o:GetAtlas() return self.atlas end
  function o:Show() self.shown=true end
  function o:Hide() self.shown=false end
  function o:SetScript(k,v) self[k]=v end
  function o:Delete() self.shown=false end
  function o:SetValue(v) self.native_value=v end
  function o:GetValue() return self.native_value end
  function o:SetStatusBarColor(...) self.native_color={...} end
  function o:GetStatusBarColor() return unpack(self.native_color) end
  for _,k in ipairs({'SetPoint','ClearAllPoints','SetAllPoints','SetTexCoord','EnableMouse',
    'SetMinMaxValues','SetStatusBarTexture','SetReverseFill','SetOrientation'}) do o[k]=noop end
  return o
end
function CreateFrame() return object() end
function LibStub() end
function wipe(t) for k in pairs(t) do t[k]=nil end end
CONFIG=false; HAS_UNIT=true; TOKEN='MANA'; POWER_TYPE=0; CURRENT=60; MAXIMUM=100
SECRET={}; OPAQUE={}
function accessible(v) return v~=OPAQUE end
DB={alpha=.8,background_alpha=.7,show_in_forms=true,hide_if_full=false}
FRAME={unit='player',best_unit='player',layout_db={}}
PitBull4={L=setmetatable({}, {__index=function(_,k) return k end}),
 Compat={IsValueAccessible=accessible},Utils={FrameHasUnit=function() return HAS_UNIT end,
 SafeBoolean=function(v) return not not v end}, Controls={},
 PowerColors={MANA={0,0,1},RAGE={1,0,0},ENERGY={1,1,0}}}
function PitBull4:IsInConfigMode() return CONFIG end
function PitBull4:HasRestrictedUnitData() return false end
function PitBull4:NewModuleType(name,defaults) local t={}; self[name]=t;return t end
function PitBull4:NewModule(name)
 local m={id=name};setmetatable(m,{__index=self.bar});MOD=m
 function m:SetModuleType() end
 function m:SetName() end
 function m:SetDescription() end
 function m:SetDefaults() end
 function m:SetLayoutOptionsFunction() end
 function m:GetLayoutDB() return DB end
 return m
end
function PitBull4.Controls.MakeNewControlType(name,kind,create,retrieve,delete)
 PitBull4.Controls['Make'..name]=function(parent)
   local o=object();o.kind=name;create(o);retrieve(o);return o
 end
end
PitBull4.Controls.MakeTexture=function() return object() end
PowerBarColor={MANA={}}
function UnitPowerType() return POWER_TYPE,TOKEN end
function UnitPower() return CURRENT end
function UnitPowerMax() return MAXIMUM end
function UnitIsUnit(a,b) return a==b end
function UnitClass() return 'Mage','MAGE' end
function UnitIsPlayer() return false end
function UnitIsFriend() return true end
function UnitPowerPercent() return CURRENT end
function update() MOD:UpdateFrame(FRAME); return FRAME.PowerBar end
"""


def runtime(source):
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute(STUBS)
    for path in ("Controls/BetterStatusBar.lua", "ModuleHandling/BarModules.lua"):
        lua.execute((SOURCE / path).read_text(encoding="utf-8"))
    lua.execute(source)
    return lua


def check(source, before=False):
    lua = runtime(source)
    expected = .7 if before else 0
    count = 0
    for raw in (True, False):
        lua.execute("MOD.GetRawValue = " + ("nil" if not raw else "MOD.GetRawValue"))
        for unit in ("player", "target"):
            lua.globals().FRAME.unit = unit
            lua.globals().FRAME.best_unit = unit
            for value in (0, 60, 100):
                lua.globals().CURRENT = value
                lua.execute("CONFIG=false;HAS_UNIT=true;FRAME.force_show=false;TOKEN='MANA';POWER_TYPE=0;update()")
                assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == expected
                assert lua.eval("FRAME.PowerBar:GetNormalAlpha()") == .8
                assert tuple(lua.eval("{FRAME.PowerBar:GetColor()}").values()) == (0, 0, 1)
                assert lua.eval("FRAME.PowerBar:GetValue()") == value / 100
                count += 1
            lua.execute("TOKEN='RAGE';POWER_TYPE=1;update()")
            assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == .7
            lua.execute("TOKEN='MANA';POWER_TYPE=0;update()")
            assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == expected
            for exists in (True, False):
                lua.globals().HAS_UNIT = exists
                lua.execute("CONFIG=true;FRAME.force_show=true;update()")
                assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == expected
                assert lua.eval("FRAME.PowerBar:GetValue()") == .6
                lua.execute("DB.custom_background={.2,.3,.4};update()")
                assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == .7
                assert tuple(lua.eval("{FRAME.PowerBar:GetBackgroundColor()}").values()) == (.2,.3,.4)
                lua.execute("DB.custom_background=nil")
                count += 1
            lua.execute("CONFIG=false;HAS_UNIT=true;FRAME.force_show=true;TOKEN='ENERGY';POWER_TYPE=3;update()")
            assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == .7
            count += 1
    if not before:
        lua = runtime(source)
        lua.execute("update(); CURRENT=OPAQUE;MAXIMUM=OPAQUE;update()")
        assert lua.eval("FRAME.PowerBar.public_values") is False
        assert lua.eval("FRAME.PowerBar.native_bg:GetAlpha()") == 0
        lua.execute("CURRENT=20;MAXIMUM=100;TOKEN='RAGE';POWER_TYPE=1;update()")
        assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == .7
        lua.execute("TOKEN=nil;POWER_TYPE=nil;update()")
        assert lua.eval("FRAME.PowerBar:GetBackgroundAlpha()") == .7
        count += 2
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--before", action="store_true")
    args = parser.parse_args()
    rel = "Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua"
    source = subprocess.check_output(["git", "show", "975eed9f2c904f1da57e95f870cc2f8dfc51fe33:" + rel], cwd=ROOT).decode() if args.before else (ROOT / rel).read_text(encoding="utf-8")
    count = check(source, args.before)
    print(f"PASS {'before reproduction alpha=.7' if args.before else 'mana alpha=0'} scenarios={count} real BarModules/BetterStatusBar/LiveStatusBar")
    if not args.before:
        suite = runpy.run_path(str(ROOT / "Collection/tests/pitbull4runtime/run.py"))
        for name in ("powerbar_one_event_one_redraw", "livestatusbar_texture_set_once", "altmanabar_unit_events_and_early_return"):
            suite[name]()
            print("PASS existing " + name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
