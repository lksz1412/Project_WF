"""Run shipped presets, Dominos geometry methods and Skin.lua in Lua 5.1."""
from pathlib import Path
import argparse
from lupa import lua51

ROOT = Path(__file__).resolve().parents[5]
ADDONS = ROOT / 'Collection/AddOns'
HERE = Path(__file__).parent
SETUP = r'''
unpack=unpack or table.unpack
TEST_pixel=1; TEST_combat=false; TEST_timers={}
function InCombatLockdown() return TEST_combat end
function Clamp(x,a,b) return math.max(a,math.min(b,x)) end
function Round(x) return math.floor(x+.5) end
function copy(t) if type(t)~='table' then return t end local o={} for k,v in pairs(t) do o[k]=copy(v) end return o end
function hooksecurefunc(t,k,fn) local old=t[k];t[k]=function(...) local r={old(...)};fn(...);return unpack(r) end end
C_Timer={After=function(_,f) TEST_timers[#TEST_timers+1]=f end}
function flush() local t=TEST_timers;TEST_timers={};for _,f in ipairs(t) do f() end end
UIParent={GetEffectiveScale=function() return TEST_ui end,GetHeight=function() return 768/TEST_ui end}
PixelUtil={GetPixelToUIUnitFactor=function() return TEST_factor end}
function GetPhysicalScreenSize() return TEST_width,TEST_height end
ActionButton1={GetSize=function() return 45,45.000041961669922 end,GetHitRectInsets=function() return 0,0,0,0 end}
ChatFontNormal={GetFont=function() return 'font',14 end}
DevilForever_Core={CopyTable=copy,Log=function() end,
  Presets={Register=function(_,d) TEST_def=d end},
  Theme={GetSet=function() return 'clear' end,RegisterCallback=function(_,o,f) TEST_theme=f end},
  Edit={Get=function() return {} end,RegisterCallback=function(_,o,f) TEST_edit=f end,AfterBatch=function(_,o,f) f() end}}
DevilForever_Appearance={GetPixelUnit=function() return TEST_pixel end}
function CreateFrame() local f={};function f:RegisterEvent() end;function f:SetScript(_,fn) TEST_event=fn end;return f end
local context={};function context:Extend() return self end
TEST_addon={callbacks={Fire=function() end},ContextMenu=function() return context end}
function TEST_addon:CreateClass(_,base) local c={proto=base};c.__index=c;setmetatable(c,{__index=base});function c:Extend() end;return c end
LibStub=function(name) if name=='AceLocale-3.0' then return {GetLocale=function() return {} end} end;return {} end
function makebar(id,sets)
  local bar=setmetatable({id=id,sets=copy(sets),buttons={}},TEST_addon.ButtonBar)
  bar.sets.numButtons=12
  function bar:ClearAllPoints() assert(not TEST_combat);self.writes=(self.writes or 0)+1 end
  function bar:SetScale(s) assert(not TEST_combat);self.scale=s end
  function bar:GetParent() return UIParent end
  function bar:SetPoint(p,rel,r,x,y) assert(not TEST_combat);self.pos={p,rel,r,x,y} end
  function bar:SetFrameLevel() end
  function bar:SetSize(w,h) assert(not TEST_combat);self.w,self.h=w,h end
  for i=1,12 do
    local b={GetSize=ActionButton1.GetSize,GetHitRectInsets=ActionButton1.GetHitRectInsets}
    function b:ClearAllPoints() assert(not TEST_combat) end
    function b:SetParent() end
    function b:SetPoint(p,rel,r,x,y)
      assert(not TEST_combat)
      if type(rel)=='number' then self.x,self.y=rel,r else self.x,self.y=x,y end
    end
    bar.buttons[i]=b
  end
  bar:RestorePosition();bar:RestoreAnchor();bar:Layout()
  _G['DominosFrame'..id]=bar
  return bar
end
function installbars()
  for _,f in ipairs(TEST_def.fragments) do if f.folder=='Dominos' and f.version==1 then
    for i=1,5 do makebar(i,f.values.frames[i]) end
  end end
end
function snapshot(bar) return copy(bar.sets) end
function equal(a,b) if type(a)~=type(b) then return false end;if type(a)~='table' then return a==b end
  for k,v in pairs(a) do if not equal(v,b[k]) then return false end end
  for k in pairs(b) do if a[k]==nil then return false end end;return true end
'''


def load(lua, path, *args):
    fn = lua.eval('loadstring')(path.read_text(encoding='utf-8-sig'), '@' + str(path))
    assert not isinstance(fn, tuple), fn
    fn(*args)


def runtime(mode, ui=1, live=False):
    lua = lua51.LuaRuntime(unpack_returned_tuples=True)
    lua.execute(SETUP)
    g = lua.globals()
    width, height = {'fhd': (1920, 1080), 'qhd': (2560, 1440), 'uhd': (3840, 2160)}[mode]
    g.TEST_width, g.TEST_height, g.TEST_ui = width, height, ui
    g.TEST_factor = 768 / height
    g.TEST_pixel = g.TEST_factor / ui
    load(lua, ADDONS / 'Dominos/core/frame.lua', 'Dominos', g.TEST_addon)
    load(lua, ADDONS / 'Dominos/core/buttonBar.lua', 'Dominos', g.TEST_addon)
    load(lua, ADDONS / '!DevilForever_Core/Presets' / (mode + '.lua'))
    lua.execute('installbars()')
    if live:
        lua.execute('''
          for i=4,5 do local s=_G['DominosFrame'..i].sets
            s.x=1048.281359844738;s.y=i==4 and -999.0625846915776 or -1043.906338493029
            s.scale=1.01587295246293;s.dfPixel=0.5555555679731902
            s.spacing=-0.1562080515755469;s.rowSpacing=-4.1961669921875e-05
            for k in pairs(s.dfGeometry) do s.dfGeometry[k]=s[k] end
          end
        ''')
    load(lua, ADDONS / 'DevilForever_Skin_Dominos/Skin.lua')
    return lua


def verify(lua, mode):
    g = lua.globals()
    x, y, side, left, right, top, bottom = {
        'fhd': (887, 870, 47, 884, 1281, 866, 1020),
        'qhd': (1254, 1198, 54, 1248, 1706, 1194, 1368),
        'uhd': (1929, 1838, 77, 1922, 2567, 1832, 2080),
    }[mode]
    boxes = []
    for barid in (4, 5):
        bar = g['DominosFrame' + str(barid)]
        effective = bar.scale / g.TEST_pixel
        for index in range(1, 13):
            b = bar.buttons[index]
            w, h = b.GetSize(b)
            visible_w, visible_h = w * (40 / 36) * (112 / 128), h * (40 / 36) * (112 / 128)
            bx = (bar.pos[4] + b.x + (w - visible_w) / 2) * effective
            by = -(bar.pos[5] + b.y - (h - visible_h) / 2) * effective
            row = (index - 1) // 8 if barid == 4 else (1 if index <= 4 else 2)
            col = (index - 1) % 8 if barid == 4 else (index + 3 if index <= 4 else index - 5)
            expected = (x + col * (side + 2), y + row * (side + 2))
            assert abs(bx - expected[0]) < .001 and abs(by - expected[1]) < .001, (mode, barid, index, bx, by, expected)
            assert abs(visible_w * effective - side) < .001 and abs(visible_h * effective - side) < .001
            assert left <= bx and bx + visible_w * effective <= right
            assert top < by and by + visible_h * effective < bottom
            boxes.append((round(bx, 3), round(by, 3)))
    assert len(set(boxes)) == 24
    return boxes


def main():
    for mode in ('fhd', 'qhd', 'uhd'):
        lua = runtime(mode)
        lua.execute('TEST_upper={};for i=1,3 do TEST_upper[i]=snapshot(_G["DominosFrame"..i]) end;TEST_event(nil,"PLAYER_LOGIN")')
        initial = verify(lua, mode)
        lua.execute('for i=1,3 do assert(equal(TEST_upper[i],_G["DominosFrame"..i].sets)) end')
        for ui in (.64, 1.2, 1, .8, 1):
            lua.globals().TEST_ui = ui
            lua.globals().TEST_pixel = lua.globals().TEST_factor / ui
            lua.execute('TEST_event(nil,"UI_SCALE_CHANGED");flush();for i=1,14 do TEST_theme() end;DominosFrame5:Layout()')
            assert verify(lua, mode) == initial
        lua.execute('TEST_saved=snapshot(DominosFrame4);TEST_saved5=snapshot(DominosFrame5)')
        load(lua, ADDONS / 'DevilForever_Skin_Dominos/Skin.lua')
        lua.execute('TEST_event(nil,"PLAYER_LOGIN");assert(equal(TEST_saved,DominosFrame4.sets));assert(equal(TEST_saved5,DominosFrame5.sets))')
        verify(lua, mode)
        print('PASS', mode, '24 buttons: physical bounds, 8x3, tail 4+8, upper preserved, 5 scale changes, 70 theme callbacks, repeated load')
    lua = runtime('uhd', ui=.64, live=True)
    lua.execute('TEST_event(nil,"PLAYER_LOGIN")')
    verify(lua, 'uhd')
    print('PASS live saved geometry: reload-only repair to x1929 y1838/1917/1996 side77 gap2')
    for changed in ('DominosFrame4.sets.x=DominosFrame4.sets.x+10', 'DominosFrame4.sets.columns=7', 'DominosFrame4.sets.numButtons=11'):
        lua = runtime('uhd')
        lua.execute(changed + ';TEST_before=snapshot(DominosFrame4);TEST_event(nil,"PLAYER_LOGIN")')
        lua.execute('local a,b=DominosFrame4.sets,TEST_before;assert(a.x==b.x and a.y==b.y and a.scale==b.scale and a.spacing==b.spacing)')
    print('PASS manual position, columns and nonstandard count preserved')
    lua = runtime('uhd')
    lua.execute('TEST_before=snapshot(DominosFrame4);TEST_combat=true;TEST_event(nil,"PLAYER_LOGIN");assert(equal(TEST_before,DominosFrame4.sets));TEST_combat=false;TEST_event(nil,"PLAYER_REGEN_ENABLED")')
    verify(lua, 'uhd')
    print('PASS combat defers geometry until PLAYER_REGEN_ENABLED')
    if args.existing:
        import runpy
        parts = runpy.run_path(str(ROOT / 'Collection/tests/composition/parts.py'), run_name='parts_harness')
        parts['actual_core_cycle_clear_and_pet_edges_restore_without_residue']()
        print('PASS existing composition actual_core_cycle_clear_and_pet_edges_restore_without_residue')
    print('RESULT PASS lower-layout gates; client rendering and protected engine unverified')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--existing', action='store_true')
    args = parser.parse_args()
    main()
