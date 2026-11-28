# 데빌 · 새 원화로 만든 세 해상도

이 그림은 제품 Lua 배치와 실제 TGA를 읽어 만든 합성이다. 사용자가 R41에서 `d4bcae92` 데빌 외관을 확정했다. 게임 안의 필터링·글 가독성·장식 층 연결 확인은 Claude 후속 범위다.

현재 R39 데빌 상태띠는 **사용자의 명시 결정에 따라 전폭 알파255**다. 기존 흑철 RGB와 맨 아래1px 금속선, 채팅 검정 #111314/92를 유지했다. 직전 `2133601d`의54개 제품과 비교해9개 부품의 상태 알파만 바뀌었고, 전체 RGB·상태 영역 밖 알파 차이는0이다. [R39 전후 측정](status-r39-diff.json).

R35의 전폭255는 당시 총괄의 미확정 시험이었고 R36에서 반투명 기본 제품으로 복원했다. 이번 R39는 그 뒤의 명시 지시로, 보관된 국소 변경을 다시 대조해 정상 생성 경로에 적용한 것이다. [R35 당시 비교](uhd-status-finish-1x.png)·[시험 측정](status-fill-diff.json)·R36 반투명 대안과 보관 stage는 이력으로 유지한다. [게임 배경 자료](uhd-gameplay-sample.png)는 master의 별도 합성이다.

현재 R34 채팅 바탕은 원본의 검정 계열 `#111314`(RGB 17,19,20), 알파 92/255다. 사용자는 검정 계열 반투명을 요청했고 정확한 RGB는 총괄이 477eb062 원래 채팅 1·2의 면에서 골랐다. 세 해상도 실제 Lua 합성의 세 채팅창 전체가 RGBA(17,19,20,92)다. [R34 전후 측정](chat-black-diff.json)은 `951b9c4c` 대비 54개 제품 중 9개 TGA의 기존 alpha92 내부만 변경, 모든 알파·그 밖 RGB 차이0과 원본 표본을 담은 이번 이력이다. 일반 검사에 과거판을 고정하지 않는다.

R33의 밝은 쇳빛 `#625E5B`(RGB 98,94,91)는 R34에서 검정으로 교정된 이전 판이다. [R33 당시 픽셀 대조](chat-tint-diff.json)와 [당시 비교 그림](fhd-chat-tint-compare.png)은 보존한다. 아래 정규 견본은 R39 불투명 상태띠를 적용했다.

- [UHD 하단 · 연결 제안 포함 · 어두운 바탕](uhd-complete-dark.png) · [밝은 바탕](uhd-complete-light.png) · [양끝 1:1](uhd-mobile-complete-1x.png)
- [QHD 하단 · 연결 제안 포함](qhd-complete-dark.png) · [밝은 바탕](qhd-complete-light.png) · [양끝 1:1](qhd-mobile-complete-1x.png)
- [FHD 하단 · 공식 end 포함](fhd-complete-dark.png) · [밝은 바탕](fhd-complete-light.png) · [양끝 1:1](fhd-mobile-complete-1x.png)

## 실제 부품과 제안의 구분

`<해상도>-parts-dark/light.png`는 기본 16개 부품의 실제 `Composition:Apply` 결과다. [UHD 기본 부품](uhd-parts-dark.png). 좌우 cap에는 새 어깨의 화면 끝 쪽 조각이 같은 native 좌표로 들어간다. 기본 부품만으로 QHD·UHD 어깨 전체가 표시되는 것은 아니다.

`<해상도>-official-dark/light.png`는 그 위에 제품의 공식 `end_left/right.tga`를 얹은 모형이다. [UHD 공식 end 모형](uhd-official-dark.png). 이 층은 manifest에 등록했지만 기존 Lua는 아직 그리지 않는다.

`<해상도>-complete-dark/light.png`는 공식 end에 QHD 15px·UHD 113px의 추가 연결 제안을 더한 완성 외관 모형이다. 기존 앵커 밖 그림을 기본 제품에서 작동한다고 표시하지 않는다. FHD는 추가 연결이 없어 official과 complete가 같다. cap·end·연결 조각의 지원체 픽셀은 중복 없이 분리되며 합치면 원본 native 지원체 RGBA와 일치한다.

| 해상도 | 좌우 지원체 실제 크기 | 공식 end 폭 | 추가 연결 좌표 `[x1,y1,x2,y2)` | alpha>0 제안 픽셀 좌/우 |
|---|---|---:|---|---:|
| FHD | 55×64 / 55×63 | 55 | 없음 | 0 / 0 |
| QHD | 각 229×76 | 214 | 좌 [214,1110,229,1186), 우 [2331,1110,2346,1186) | 1140 / 1140 |
| UHD | 각 433×108 | 320 | 좌 [320,1712,433,1820), 우 [3407,1712,3520,1820) | 10256 / 10222 |

새 원화는 [FHD](../artwork/devil-redraw/fhd-paint.png), [QHD](../artwork/devil-redraw/qhd-paint.png), [UHD](../artwork/devil-redraw/uhd-paint.png) 각각 한 장이다. 다른 해상도 그림이나 구판 래스터 픽셀을 재질로 입력하지 않는다. R34의 단색 RGB는 원본 표본에서 고른 지정값이다. 정규 도구는 Git `9313a13a`의 고정 알파에서 R39의3부품×3해상도 유효 상태 사각형만255로 바꾸고, 그 밖의 마스크·패딩을 그대로 검사한다. 공통 알파의 devil 예외도 deck_fill에만 한정한다. 가로대·상태띠는 두께 기준, 기둥은 폭 기준으로 등비 축소하고, 필요한 길이는 새 그림의 자체 몸통을 반복한다. 지원체는 등비 축소 후 QHD 위쪽1px, UHD 위쪽4/3px만 마감했다. 실제 bbox·축척·해시·셀은 [sources.json](sources.json)에 있다.

## 재현과 검사

작업 폴더 `D:/Projects/Project_WF/_local_only/rf27`에서 실행한다.

```powershell
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py
# 출력된 STAGE 경로를 다음 명령에 넣는다.
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py --stage <STAGE 경로>
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --install <STAGE 경로>
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py
```

생성은 격리 stage에 먼저 쓰고 검사 후 제품 48+6장과 공용 manifest의 devil 행만 교체한다. stage·교체 전 사본은 이 폴더 `.gitignore`의 `/stages/`로 제외한다. 교체 중 예외가 나면 전용 가지의 54장과 공용 manifest를 직전 사본으로 복구하고 예외를 다시 보고한다. 게임 경로에는 쓰지 않는다. 해당 예외 분기는 이번 정상 실행에서 발생하지 않았다.

R39 정규 생성·설치 뒤 실제 제품 검사 `checks=211 passed=211 failed=0 actual_Lua_Apply=True game_observed=False`, 부품 검사 `part files=660 problems=0 shipped table compared=True` — 모두 rc=0이다. 상태띠의 양끝·기둥·마지막 줄을 포함한 전 픽셀255, 채팅9곳의 #111314/92를 검사했다. [현재 픽셀 검사](checks.json) · [13테마 공통 알파](common-alpha.json) · [실제 Lua 결과](runtime.json) · [제품 TGA 해시 54개](generated-tga-sha256.json) · [작업 기록](work_log.md).

R39 상태 사각형 밖 고정 알파 차이·보호 영역 침범·공식 end 허용 상자 초과·지원체 픽셀 중복은 각각 0이다. 합성 후 위 몸통 완전 투명 비율 FHD 98.03%, QHD 94.39%, UHD 93.14%. 지정 상태띠 부품의 최대 밝기 범위는 각각 23.114 / 16.000 / 26.772로 40 이하다. 도미노스 측면의 alpha≥150 접촉 줄은 좌/우 각각 FHD 60/59, QHD 72/72, UHD 104/104이며 바로 아래4px를 연결된 불투명 덩어리로 잇는다. 다른 테마·Lua·프리셋 등 812개 파일의 해시 차이는 0이다. 수치는 R39 실제 검사 결과다.

배경을 바꾸는 호출은 `tools/devil_redraw.py`의 `render_scene(preset, mode="complete", background=PIL_RGBA_Image)`다. background는 해당 프리셋 전체 화면 또는 하단 발췌 크기이며 배경만 바뀐다. `mode`는 `parts`, `official`, `complete` 중 하나다. 기본값은 실제 제품 경로를 읽고 반환형은 하단 RGBA 이미지다. 게임 배경·텍스트 밀도 합성은 master의 별도 검토 자료다.
