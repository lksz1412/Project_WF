# Step 73 review B report (bada-b-auditor a026e364deb2725e4, returned 2026-11-26 ~19:09 +0900) — stored verbatim by master

중대 0 · 중간 4 · 경미 6 (등급은 모두 제안이다)

Step 73 검수 B 보고. 대상은 Codex 저장소 `D:/Projects/Project_WF/_local_only/codex-hud-redraw-20261126`, 가지 codex/hud-redraw-20261126, HEAD 9313a13a, 기준 ff6d38d5다. 읽기 전용으로 일했다. 저장소 파일은 만들거나 고치지 않았고, 명령마다 끝난 뒤 `git status --short`가 비어 있는 것을 확인했다. 실행 출력은 모두 스크래치 `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/r73.uajl/`에 썼다. 아래 판단은 모두 나(검수 B)의 판단이다.

## 중간

### M1. 문서 셋이 제품 상태를 서로 반대로 적었다: 「등록 표는 시험 런타임에서만 채움」과 「Onyx 3px」가 남아 있다
- 근거 원문:
  - `References/codex-appearance/28-devil-structure/artwork/index.md:37` 「현재 이 렌더는 `Composition.lua`의 등록 표를 시험 런타임에서만 채운 결과다. 제품 등록 표는 다음 단계에서 반영한다. Onyx 주 단축바 주위에는 현재 합성기의 3픽셀 여백이 그대로 보이며, 목표 0픽셀 맞댐은 Step 85의 코드·통합 검증 대상이다.」
  - 같은 파일 `:39` 「실제 코드의 중앙 배치를 변경하는 것은 Step 85 대상이다.」
  - `References/codex-appearance/28-devil-structure/index.md:14` 「아직 새 그림 묶음은 제작하지 않았다.」
  - 같은 파일 `:32` 「현재 `Composition:GetSurroundPlan`은 Dominos 프레임의 둥근 픽셀 좌표에서 2픽셀 바깥에 테마 안쪽을 둔다.」
  - 같은 파일 `:54` 「현재 선택 부품 문장의 65%·세로 중앙 배치(`Composition.lua` 294–297행)는 이후 수정 대상이다.」
- 실제 HEAD 코드:
  - `Collection/AddOns/DevilForever_Appearance/Composition.lua:57-68`이 제품 코드에서 13개 테마 × 3개 해상도의 `PARTS_SHIPPED`를 채운다.
  - `:304-310`은 문장을 chat3 안쪽 오른쪽 아래에 놓는다.
  - `:344-361`·`:408`은 Onyx 외곽으로 0px 맞댐을 한다.
- 시험 실행 결과:
  - `parts.py` → `PASS production_registration_uses_all_shipped_parts_and_corner_crests`
  - `hud_parts.py --check` → `part files=660 problems=0 shipped table compared=True`
- 무엇이 깨지나: master나 사용자가 artwork/index.md만 읽으면 이 가지를 병합하거나 설치해도 게임 화면이 그대로라고 판단하게 된다. 실제로는 설치하는 즉시 13개 테마 전부가 부품 그림으로 바뀌고, 둘레 틀과 문장 위치도 바뀐다. 브리프 10라운드가 찾으라고 한 「시험 런타임을 제품처럼 적은 글」의 반대 방향 판이다. final-runtime/index.md:25 「실제 Lua 등록으로 39가지 배치를 확인했다」와도 정면으로 모순된다.
- 이어진 곳: `artwork/*_report.json`과 `catalogue_report.json`의 `"runtime_registered": False`. 이것은 `paint.py:615`·`:635`가 그 시점에 쓴 기록이다.
- 기준(ff6d38d5)에 있었나: 없었다. 이 가지가 새로 만든 문서다.

### M2. 채팅 칸 윗변의 불투명 테두리가 6/8/12가 아니라 12/16/24px이다
- 「모든 가로 테두리 6·8·12」라는 주장과 실측이 어긋난다.
- 근거 원문:
  - `index.md:50` 「목표의 모든 가로 테두리와 각 칸 한 변은 6·8·12픽셀이다.」
  - `artwork/index.md:33` 「모든 테마의 변 유효 두께는 FHD 6, QHD 8, UHD 12픽셀이다.」
  - 원 발주문 `Collection/codex-briefs/appearance-28-devil-structure.md:8` 「칸 테두리 두께(모든 칸·모든 테마 같음): fhd 6 · qhd 8 · uhd 12 px」
- 실측 방법: 제품 등록 경로로 실제 TGA를 합성하고(스크래치 `tokens.py`), x=100 세로 열의 알파 구간을 쟀다.
  - FHD: `(850, 854, 88), (854, 866, 255), (866, 1046, 92), (1046, 1052, 255)` — 윗변은 854–866으로 12px이고, 아랫변은 1046–1052로 6px다.
  - QHD: `(1178, 1194, 255)` — 16px.
  - UHD: `(1808, 1832, 255)` — 24px.
  - 13개 테마 모두 같다.
- 원인 코드:
  - `paint.py:303`의 `image.alpha_composite(metal_strip(width, border, palette), (0, height - border))`가 band_fill 아래 끝에 금속 띠를 그린다.
  - `paint.py:281`의 deck_base가 deck 위 끝에 같은 띠를 또 그린다.
  - 그래서 테마 띠(ribbon, 850–860)의 60%가 불투명 금속이 되고, 띠 바로 아래에 두 띠가 겹쳐 쌓인다.
  - 그 위로 둘레 틀의 아래 변(FHD 850–856)이 2px 겹친다. QHD는 4px, UHD는 8px 겹친다.
  - `final-runtime/horde_uhd_contact_4x.png`의 아래쪽에서 금속 띠 세 줄이 겹친 모습이 보인다.
- 무엇이 깨지나: 사용자는 「테두리 두께가 테마·칸마다 같아야 한다」고 했다(R216–R218). 실제로는 채팅 칸 윗변만 양옆·아랫변의 두 배로 보인다. 문서는 6px라고 적어서, 검토자가 수치만 믿고 넘기게 된다.
- 판정은 master에게 넘긴다: 이 겹침(6+6, 세로 칸막이 14의 가로판 격)이 의도한 구조라면 결함은 문서 쪽이다.
- 기준에 있었나: 없었다. 새 그림이다.

### M3. Codex가 발주 범위 밖의 코드를 바꿨다: PARTS_SHIPPED 밖 동작 변경과 새 훅·타이머
- 근거 원문:
  - `Collection/codex-briefs/appearance-27-hud-parts.md:76` 「다른 줄은 고치지 않는다.」
  - `appearance-28-devil-structure.md:126` 「A: `Composition.lua` 의 `PARTS_SHIPPED` 에 실은 부품 … — 다른 줄은 고치지 않는다.」
  - Codex 자기 계획 `Codex/plans/2026-11-26-devil-forever-hud-redraw-plan.md:45` 「…`Composition.lua`의 테두리 그리기 좌표만 국소 조정한다.」
  - 같은 계획 `:92` 「사용자 ‘고’. … 필요 시 테두리 그리기 좌표만 조정하는 §11 범위로 착수한다.」
  - 같은 계획 `:96`: 문장 위치는 사용자 재지시로 편입했다고 적었다.
- 실제 diff(ff6d38d5..9313a13a)에서 좌표 밖으로 바뀐 것:
  - `Composition.lua:489-496` `queueSurround`: 새 `C_Timer.After(0, …)` 경로.
  - `:510`, `:524-534`: Masque Normal 리전마다 `SetPoint`·`SetSize`·`SetTexture`·`SetTexCoord`에 `hooksecurefunc`를 건다. 막대 3개 × 버튼 12개 × 4개 메서드다.
  - `:331-341` `onyxNormal`: 텍스처 경로와 TexCoord로 Onyx인지 판별한다.
  - `:316-329` `rootRect`: 시그니처가 바뀌었다(crop, parent).
  - `:424`: margin 계산을 바꿨다.
  - 시험 `parts.py` +214줄, `run.py:110`(등록 표를 비우는 줄).
- 무엇이 깨지나: master가 R162 원칙(그림은 Codex, 코드·위치는 Claude)대로 이 가지를 「그림 묶음」으로 보고 병합하면, 리뷰를 거치지 않은 이벤트 훅이 제품에 들어간다. Masque가 Normal을 갱신할 때마다 다음 프레임에 PaintSurround가 한 번씩 돈다.
- 내가 확인한 범위:
  - 시험 17/17, 8/8 통과.
  - Masque `Normal.lua` 1–266 정독: Onyx에는 EmptyTexture·TexCoords가 없어서 빈 칸도 같은 경로로 판별된다. 정확성 결함은 찾지 못했다.
  - 게임 안 호출 빈도는 미검증이다.
- 기준에 있었나: 없었다.

### M4. 「Onyx 네 변 0px」를 게임 사실처럼 적었는데, 근거는 가정을 그대로 되돌리는 모형이다. report.json의 0은 측정값이 아니라 고정값이다
- 근거 원문:
  - `final-runtime/index.md:25` 「Dominos의 Onyx 기본 스킨은 네 변이 0픽셀 간격으로 맞닿는다.」
  - 같은 파일 `:31`의 미확인 목록은 「실제 게임 안의 필터링, 게임 배경과 글자 가독성은 미확인이다」뿐이고, 맞댐은 빠져 있다.
  - `tools/final_runtime.py:183`의 `"gap_px": [0] * 4, "overlap_px": [0] * 4`는 상수 리스트다.
  - 실제 판정은 `:173`의 `assert inner == [first["x1"], …]`이다.
  - 이 assert가 기대는 모형 `Collection/tests/composition/parts.py:212`의 `local pad = pixels / 14`는 Normal 리전 = 보이는 크기 × 128/112라고 가정해서 만든 것이다. 코드 `Composition.lua:350`의 `8 / 128` 잘라내기는 같은 가정을 거꾸로 푼다. 그래서 이 시험은 실제 Masque 배치를 재지 않고, 가정이 맞으면 통과하도록 짜여 있다.
  - 28/index.md:38은 「게임에서 관측한 native 버튼 치수 … 미검증」이라고 따로 적어 두었다.
- 무엇이 깨지나: 사용자와 master가 final-runtime 요약만 보면 R158·R160의 핵심(Dominos가 테두리를 가리던 문제)이 게임에서 확인된 것으로 받아들인다. 그러면 발주문 28 §4에 적힌 게임 안 확인 항목을 건너뛸 수 있다.
- 기준에 있었나: 없었다.

## 경미 (5건 적음, 그 밖 1건)
1. 오른쪽 끝 마감과 반복 띠가 만나는 x=W−cap(FHD 1872, UHD 3744)에서 nightelf·tauren·troll·skyborne-horde(나뭇결 재질)의 deck 윗변 열 차이가 13.0이다. 주변 중앙값은 1.25–1.5이고, 채널당 약 4단계 차이다. 원인은 `paint.py:112`의 결 주기가 부품 길이(48과 256)마다 따로 정해지는 것이다. 4배 확대에서도 겨우 보이는 정도다.
2. 둘레 틀의 모서리 부품(`paint.py:327-338`)이 변 부품의 베벨과 명암이 달라서, 네 모서리에 밝은 사각형이 보인다(`final-runtime/horde_uhd_contact_4x.png` 왼쪽 위).
3. `final-runtime/horde_chat3_before_after.png`는 커밋된 도구로 만들 수 없다. 만든 것은 git이 무시하는 `_local_only/verify-crest70-1f6cd9d1/check.py:128`이다.
4. `final-runtime/index.md:3`의 ZIP 링크는 git이 무시하는 Codex 작업본 안 파일을 가리킨다. 다른 저장소로 병합하면 끊긴다.
5. `run.py:110`이 제품 등록 표를 비운다. 그래서 docstring(`run.py:10-14`)의 「every theme and preset paints its own top surface and the reviewed deck」는 이제 부품 파일이 없을 때의 대체 경로만 검사하는 셈이다.
- 그 밖 1건: `metal_strip`의 위상 `/(length-1)` 때문에 반복 띠가 이어지는 자리마다 같은 열이 한 번 겹친다. 눈에 띄지 않는다.

## 라운드별 결과 (관점 · 읽은 창 · 결과)

**1. 렌더**
- 읽은 것: `final_runtime.py:1-218`, `preview.py:1-543`, `paint.py:1-330, 330-647`. 이미지: themes_13, horde_fhd_light, horde_chat3_before_after, horde_uhd_contact_4x, comparison_fhd.
- 명령과 결정 출력:
  - TGA 헤더 660개 → `Counter({(0, 0, 2, 32, 8, True): 660})`. type 2, 32bpp, 알파 8bit, TGA 2.0 꼬리 전부 일치.
  - 캔버스 크기와 그림 밖 알파 → `problems [] 0`.
  - `final_runtime.py --output <스크래치> --zip …` → `runtime combinations=39 crest corners=36 Onyx gap=0 …`, `ZIP paths=660 hash mismatches=0`. 다시 만든 PNG 20장이 커밋본과 픽셀 단위로 모두 「same」이고, report.json도 차이가 없다.
- ZIP:
  - 브리프가 적은 `D:/Projects/Project_WF/_local_only/hud-pitbull4-crest70/`에는 없다.
  - Codex 작업본 안 `_local_only/hud-pitbull4-crest70/DevilForever-0.1.5.zip`에 있고, SHA-256 `c1c4c35f…ff4ad4ff`로 index 기재값과 같다.
  - ZIP 안 애드온 파일 3457개 전부가 작업본과 바이트 단위로 같다.
  - 이전 ZIP 두 개와 비교하면 바뀐 파일이 38개다(deck_crest 36개 + Composition.lua + SHA256SUMS). index의 「문양 36개와 합성기」와 맞는다.
- 중대·중간: 없음.

**2. 토큰·게이트** (실제 TGA, 13 × 3 측정)
- 세로 칸막이:
  - 알파 255 구간 FHD `(431,445)…`: 14px, 중심 438/877/1288/1482.
  - QHD 18px, UHD 26px.
  - 옆 테두리 6/8/12.
- 나사: 8/10/16, 좌우·상하·대각 대칭, 면적 43.33(이상값 43.47) 등. 13개 테마의 마스크가 하나로 같다.
- 채팅 바탕: 안쪽 알파는 92이고, Devil의 안쪽 사각형 비-92 픽셀은 0이다. 다른 테마의 비-92 픽셀은 chat3 안 문장뿐이다.
- 문장 알파 ≤55는 `final_runtime.verify_crest`의 assert로 통과했다.
- 결과: M2(윗변 12/16/24).

**3. 연계**
- 읽은 것: `Composition.lua:1-598` 전문(diff를 길잡이로), `parts.py:1-861`, `run.py:1-244`, 호출 측 `Appearance.lua:1-192`, `Crests.lua:1-17`, `ChatSetup/Chattynator.lua:1-416`, `Presets/fhd.lua:1-748`, qhd.lua(fhd와의 diff로 확인), `V2.lua:1-215`, `Core/Presets.lua:240-320`, `Masque/Core/Regions/Normal.lua:1-266`, `Masque_Onyx/Skins.lua:85-105`.
- 시험: `parts.py` 17/17, `run.py` 8/8, `hud_parts.py --check` problems=0.
- 대체 경로: 부품이 빠지면 GetPlan으로 돌아간다. 이것은 `parts.py:594` 시험으로 확인된다.
- 반증 시도와 결과:
  - V2 레이아웃 전용 프리셋은 활성 프리셋을 바꾸지 않는다(`Presets.lua:296-301`).
  - 둘레 틀 바깥 사각형은 대체 경로에서 이전과 같다. gap을 rect에 더하고 margin=border로 바꿔도 mergeRects 판정 거리가 같다.
- 설치하면 보이는 것: 배치를 편집하지 않은 13개 테마 전부가 부품 그림, 0px 둘레 틀, 오른쪽 아래 문장으로 바뀐다.
- 결과: M1, M3.

**4. 완결성**
- 테마·해상도 39개 묶음 모두 필수 16장이 있고, Devil을 뺀 36개 묶음에 문장이 있다. 빠진 파일과 짝 없는 파일은 0개다.
- 문장 원본은 `Themes/Crests/<theme>.tga`다(skyborne-horde는 skyborne). `paint.py:254-276`이 같은 배율로 줄이고 왼쪽 위 70%를 잘라 쓰며, `final_runtime.py:130-154`가 픽셀 단위로 대조한다.
- 중대·중간: 없음.

**5. 뜻·의도**
- 나사가 둥근 것, 칸 구조가 13개 테마 모두 같은 것, 세 채팅 칸이 같은 너비(437/618/953)에 2px 간격인 것, 문장이 chat3 오른쪽 아래에 70%만 보이는 것, Devil에 문장이 없는 것: 모두 충족한다.
- 결과: M2. 결정 대기 항목은 아래 목록에 둔다.

**6. 늘림·반복**
- 부품 배치는 coords = 그림 크기 / 캔버스 크기이고 SetSize도 그림 크기라서, 한 텍셀 = 한 픽셀이다.
- 반복 띠는 마지막 한 장을 잘라 쓴다(`Composition.lua:238-252`).
- 이음 측정(스크래치 `seams.py`)에서는 반복 띠끼리의 접합부는 깨끗했다.
- 결과: 경미 1.

**7. 구획 동일성** (art 알파로 측정)
- 받침 영역 알파 마스크(chat3 안쪽 제외): 해상도마다 서로 다른 마스크 수 `1`.
- 둘레 틀 마스크도 `1`이다. 바깥 사각형 FHD (55,796,1865,856), QHD (229,1110,2331,1182), UHD (433,1712,3407,1816).
- 중대·중간: 없음.

**8. 채팅 맞춤**
- `Chattynator.lua:147-185`의 안쪽 사각형 = 칸 사각형 − border(6/8/12)다.
- 글 영역의 왼쪽·오른쪽·아래는 안쪽 사각형에 맞고, 위쪽은 안쪽 윗변 아래에 온다. 이 파일은 이 가지에서 바뀌지 않았다.
- 문장은 안쪽 사각형 안에서 글 아래층에 깔린다.
- 중대·중간: 없음.

**9. 단축바 1–3 둘레**
- 그리기 순서: 둘레 틀은 막대와 같은 strata에 있고 단(level)은 최고값+1이다. 즉 Onyx 위에 그려진다(`parts.py:534` 통과).
- 막대 사이 2px와 버튼 사이 2px 틈으로 뒤가 비친다.
- 남은 일: 게임 안 확인.
- 결과: M4.

**10. 적대**
- 「39조합」: 맞다. 제품 등록 경로로 확인된다(`final_runtime.py:40`이 `onyx_session`, 즉 `registered=True`를 쓴다).
- 「바이트 단위」: 맞다(3457개 일치).
- 「늘리지 않음」: 맞다.
- 「6px」: 틀렸다 → M2.
- 「0px」: 근거가 순환 모형이다 → M4.
- 문서 사이 모순 → M1.

## 지도 밖에서 찾은 연결
- `Composition.lua:299-301`의 아래 나사(y = bottom − 2×rivet, FHD 1058–1066)는 상태띠(1052–1074) 안에 놓인다. 칸막이도 상태띠를 관통한다. 게임에서 상태 막대가 그 위를 덮을 수 있다. 이 코드는 기준(ff6d38d5)부터 있었고, 이번에 처음 그림으로 활성화됐다.
- 채팅 탭 줄은 테마 띠 가운데(FHD 855)에 걸리는데, 그 자리가 둘레 틀 아래 변·band 띠와 겹친다. Chattynator 배치는 이 가지보다 먼저 있던 것이다.

## 읽지 않은 범위
- `Presets/uhd.lua` 전문(값은 parts.py 하네스의 파싱 결과와 geometry.json으로 확인했다).
- `ChatSetup/ChatLayout.lua`, `ChatSetup.lua`(grep에서 Composition 참조가 Chattynator.lua에만 있었다).
- `Defaults/SexyMap.lua`(96행 주석만 봤다).
- JSON은 필요한 값만 Python으로 뽑았다.

## Decision Queue (사용자나 master가 정할 것 · 내 관찰)
1. 위 띠 몸통의 기본은 투명이다(FHD 736–850 알파 0). 행동 칸 바닥도 알파 92로 비친다. 그래서 게임에서는 단축바 뒤와 버튼 사이 2px 틈으로 게임 화면이 보인다. 예전 Devil은 불투명 금속 받침이었다(`comparison_fhd.png` 위쪽). 이 모습이 요청과 맞는지 정해야 한다.
2. 13개 테마의 차이가 색과 48–96px 끝 마감뿐이다(themes_13.png). 예전 테마 그림의 장식이 사라졌는데, 받아들일지 정해야 한다.
3. 아래 나사와 칸막이가 상태띠 안에 놓이는 기존 사양(발주문 27 §2)을 유지할지 정해야 한다.
4. 브리프에 적은 ZIP 위치와 실제 위치가 다르다(실제는 Codex 작업본 안).
