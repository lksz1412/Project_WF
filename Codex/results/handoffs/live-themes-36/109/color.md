# R85·86 파란 배경 원인
사용자 제공 원본 63863d4e의 너비 3840에서 x1326~1587, y1484~1505의 262×22 영역을 읽었다. 5,764개 모두 빨강·초록·파랑이 (17,17,102)다. x1300~1316 같은 높이의 전경 중앙값은 (0,0,134)다. BetterStatusBar.lua 798~800과 832행 계산에서 (0,0,1)에 0.2씩 더해 3으로 나누고 255를 곱하면 (17,17,102)다. 일반 표시는 막대 텍스처를 사용하고, 1535행에서 별도 게임 배경은 흰 텍스처에 색을 입힌다. 1348·1360행에서 이 두 표시가 교체된다. 첨부 당시 어떤 경로가 선택됐는지 화면만으로 단정하지 않는다.
추가 질문을 검증하기 위해 보조 모듈 없이 기본 alpha 1과 첨부 당시 비율로 시험했다. 게임 API가 제한된 경로는 불투명 값 대역으로 모의한다.
```python
from pathlib import Path
import runpy,subprocess
root=Path('D:/Projects/Project_WF/_local_only/hud35')
f=root/'Codex/results/handoffs/live-themes-36/109/check_mana.py'
test=runpy.run_path(str(f))
rel='Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua'
for version,src in [('before',subprocess.check_output(['git','show','975eed9f2c904f1da57e95f870cc2f8dfc51fe33:'+rel],cwd=root).decode()),('after',(root/rel).read_text('utf8'))]:
 l=test['runtime'](src)
 l.execute('DB.alpha=1; DB.background_alpha=1; CURRENT=66; MAXIMUM=255; update(); assert(FRAME.DruidManaBar==nil)')
 for mode in ['public','native']:
  if mode=='native':l.execute("CURRENT=OPAQUE;MAXIMUM=OPAQUE;update()")
  r,g,b=l.eval('FRAME.PowerBar.bg:GetVertexColor()')
  rgb=tuple(round(x*255) for x in (r,g,b))
  alpha=l.eval('FRAME.PowerBar.bg:GetAlpha()')
  assert rgb==(17,17,102) and alpha==(1 if version=='before' else 0)
  print(version,mode,'background',rgb,'alpha',alpha,'foreground alpha',l.eval('FRAME.PowerBar:GetNormalAlpha()'),'alt module absent')

```
python -I -B -X utf8 - 실행 종료 0. 이전 public과 native 모두 (17,17,102), 배경 alpha 1. 이후 모두 같은 원색에 배경 alpha 0. 네 경우 전경 alpha 1. 보조바를 불러오지 않아도 기본 마나바 자체가 이 색을 그린다. 현재 주 자원이 마나면 AltManaBar.lua 70행에서 실제 표시를 거부한다. 122행은 시험 수치 55%다.