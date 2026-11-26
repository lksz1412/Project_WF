# Phase 32.1 작업 A 기록

## Step 81 · 원배율 좌표와 Dominos 경계

- 역할은 Codex A2 작업 담당이다. 기준 커밋은 `ff6d38d5`, 작업 가지는 `codex/hud-redraw-20261126`이다. 기존 애드온과 게임 폴더는 읽기만 한다.
- 변경 목록은 좌표 자료 `geometry.json`, 이를 재생성할 `tools/preview.py`의 좌표 추출 부분, 기준·한계를 설명하는 `index.md`다. Step 82의 PNG 작성은 다음 발주까지 대기한다.
- 신규 경로를 작성하기 전 해당 Git 사본과 기준 커밋을 확인했다. 마스터가 기록 중인 계획·대장 파일은 이 작업의 쓰기 범위에서 제외했다.

### 영향 지도

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| 3개 Presets, Composition.lua | 같은 좌표·규칙과 입력 생산자 | 전문 읽기, `appearance.*`, `coverage`, `gap`, `GetSurroundPlan` 기계 검색 | 확인만 | 동결된 배치와 실제 조립 코드가 좌표 원본 |
| appearance-27-hud-parts.md, appearance-28-devil-structure.md | 같은 규격의 참조 문서 | 전문 대조 | 확인만 | 최신 28의 칸 좌표를 원본 소스와 대조, 27의 이전 이음 중심은 당시 기록 |
| tools/preview.py → geometry.json → index.md | 새 출력의 소비자·호출자 | 새 인터페이스와 입력·출력 파일 명시 | 함께 작성 | 같은 좌표의 재현 경로 |
| tests/composition/parts.py, tools/hud_parts.py | 호출 대상·기존 시험 | 전문 읽기 | 확인만 | 실제 Lua Composition 실행과 부품 규격 재사용 |
| Dominos/core/buttonBar.lua, Masque/Core/Core.lua, Core/Regions/Normal.lua, Core/Utility.lua, Masque_Onyx/Skins.lua 및 TGA | Dominos 프레임·스킨 입력 생산자 | 전문 읽기와 TGA 알파 bbox 계산 | 확인만 | 프레임과 보이는 스킨 외곽의 차이 계산 |
| DevilForever_Skin_Dominos/Skin.lua, Masque_Dominos/Skins.lua | 스킨 관련 연결 | 전문 읽기 | 확인만 | 고정 Onyx 기본값과 변경 스킨의 범위 구분 |
| 기존 tests/composition/parts.py GEOMETRY | 기존 시험이 고정한 모형 | 실행과 원본 수식 대조 | 확인만 | 기존 모형은 insets=0의 전체 버튼 크기이며 실제 hitRect 프레임과 다름 |
| 다른 Claude·Codex 작업 사본 | 쌍둥이 사본 | 마스터 발주 경로 확인, 현재 사본 기준 커밋 확인 | 영향 없음 | 현재 작업 사본이 신규 결과의 원본 |
| 새 도구의 잠근 시험 | 기존 시험 없음 | 새 경로 존재 조회, 관련 parts 시험 검색 | 확인만 | 좌표 추출 실행에서 실제 preset과 Composition을 대조 |
| 과거 Step 기록·사용자 요청 대장 | 기록·이웃 결정 | 발주와 Phase 세부계획 확인 | 영향 없음 | 마스터가 관리하는 이력 |

### 원문 읽기

아래 범위는 작업 A가 실제 출력으로 읽은 구간이다. 출력이 잘린 곳은 더 작은 구간으로 다시 읽었다.

| 파일 | 범위 |
|---|---|
| 현재 발주문, 상속된 사용자 AGENTS 지시의 서브 몫 | 전문 |
| Codex/plans/2026-11-26-devil-forever-hud-redraw-phase32.1-세부계획.md | 1–12 |
| Collection/codex-briefs/appearance-28-devil-structure.md | 1–129 |
| Collection/codex-briefs/appearance-27-hud-parts.md | 1–88 |
| Collection/AddOns/DevilForever_Appearance/Composition.lua | 1–262, 263–518 |
| Collection/AddOns/!DevilForever_Core/Presets/fhd.lua | 1–375, 376–748, 잘린 531–661 재독 |
| Collection/AddOns/!DevilForever_Core/Presets/qhd.lua | 1–375, 376–748, 잘린 516–595 재독 |
| Collection/AddOns/!DevilForever_Core/Presets/uhd.lua | 1–375, 376–561, 562–748 |
| Collection/tests/composition/parts.py | 1–330, 331–659 |
| Collection/tools/hud_parts.py | 1–269 |
| Collection/AddOns/Dominos/core/buttonBar.lua | 1–369 |
| Collection/AddOns/Masque_Onyx/Skins.lua | 1–308 |
| Collection/AddOns/DevilForever_Skin_Dominos/Skin.lua | 1–176 |
| Collection/AddOns/Masque_Dominos/Skins.lua | 1–139 |
| Collection/AddOns/Masque/Core/Regions/Normal.lua | 1–266 |
| Collection/AddOns/Masque/Core/Core.lua | 1–211, 212–398 |
| Collection/AddOns/Masque/Core/Utility.lua | 1–220, 221–229 |
| Collection/AddOns/Masque/Skins/Defaults.lua | 1–160, 161–325 |
| 발주가 지정한 8개 정책 원본 | 전문, 최초 출력 절단 구간은 개별 재독 |
| 신규 tools/preview.py, index.md, 이 work_log.md | 각각 1–282, 1–31, 1–84 작성 후 전문 재독 |

### 경계 판정

- Onyx Normal의 중앙 앵커와 40/36 배율, 128픽셀 원본의 알파 영역을 실제 파일에서 대조한다. 프리셋은 Onyx를 기본값으로 둔다.
- Dominos `ButtonBar:Layout`은 `GetHitRectInsets`를 뺀 칸으로 프레임 크기를 잡고, 버튼은 `padW-left`, `-(padH-top)`에 둔다. 프레임 사각형과 전체 버튼 및 스킨 사각형은 서로 다른 값이다.
- 실제 게임의 native button 치수와 hitRect inset은 이 작업에서 관측하지 않았다. 기본 도면 수치는 기존 시험과 같은 45×45·insets=0 모형으로 표시하고, 모형의 한계를 명시한다. 스킨 외곽은 프리셋 수식상 native 정사각형 버튼 치수와 inset에 무관하게 고정 목표 좌표로 돌아온다.
- 2픽셀 gap을 0으로만 바꾸면 전체 버튼과 Onyx의 남는 여백이 계속 생길 수 있다. 실제 보이는 Normal의 투명 가장자리까지 제외한 경계를 구해서 테마를 맞대는 방향을 다음 작업 판단으로 넘긴다.

### 실행 근거

1. `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/preview.py`
   - 종료 0. `geometry presets=3 direct_preset_vs_harness=PASS dominos_layout_vs_harness=PASS`.
   - 실제 프리셋 등록에서 얻은 모든 `appearance.*` 사각형과 기존 Composition 시험의 입력을 대조했다. 실제 `ButtonBar:Layout`을 호출해 12개 버튼의 배치와 프레임 크기를 얻었고, native insets=0 모형은 기존 시험과 일치했다.
   - Masque 기본값과 Core 크기 계산 함수를 실행했다. native 45×45 버튼의 Onyx Normal은 50×50, 파일의 알파 bbox는 `[8,8,120,120)`, coverage는 0.972222222222다.
   - FHD 이음 중심 `[438,877,1288,1482]`, QHD `[619,1239,1715,1941]`, UHD `[954,1909,2580,2886]`.
   - 맞대는 안쪽 사각형은 FHD `[61,802,1859,850)`, QHD `[237,1118,2323,1174)`, UHD `[445,1724,3395,1804)`.
   - 기존 프레임 모형의 테마 안쪽과 Onyx의 틈은 네 변 모두 3픽셀이다. 같은 입력에서 gap=0만 적용할 경우 반올림 때문에 1픽셀 틈이 남는 계산이다.
   - native insets=4 합성 입력에서 Onyx 첫 왼쪽 경계는 동일하지만 현재 프레임 기반 테마는 2·2·4픽셀 안으로 침범한다. 실제 게임 inset 실측은 아니다.
   - 원 출력은 `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{5cb07c59-4a04-454d-924f-1cc4ee157dea}/Temp/hud-step81-a52z4hcd/geometry.log`.
2. 최초 실행은 `TypeError: NoneType * float`였다. Dominos의 실제 ActionBar가 정하는 12개 버튼 개수를 fixture가 주지 않은 것이 원인이다. fixture의 `NumButtons()`를 12로 지정해 실제 상단 바 입력을 맞춘 뒤 위 명령이 통과했다. 애드온 코드는 수정하지 않았다.
3. Lua 비교 전처리 도구에 `--lang lua`를 시도했으나 지원하지 않아 종료 2. 이후 FHD·QHD·UHD를 각각 전문으로 읽었다. 비교 완료 근거로 사용하지 않았다.
4. 생성 JSON을 Python으로 읽고 각 `sources.*.sha256`와 실제 파일 해시, 세 해상도의 칸·이음·바·버튼 수, 채팅창 너비 동일 여부를 대조했다. `PASS sources=12 presets=3 panels=15 joints=12 bars=9 buttons=108`. `git diff --name-only -- Collection`은 빈 출력이다.

### 단위별 판정

| 자연 단위 | 구성·대조·실행 판정 | 이유 |
|---|---|---|
| 프리셋·칸 좌표 추출 | 실제 Lua 등록값과 기존 harness 값 일치 | 확정 배치 그대로 사용 |
| Dominos 프레임·Onyx 경계 | 실제 Dominos Layout, Masque 크기 함수, TGA 알파를 대조 | 전체 버튼·hitRect·보이는 스킨을 구분 |
| geometry.json | 3개 해상도, 출처 해시, 기본 모형과 합성 inset 비교 포함 | 후속 원배율 렌더 입력 |
| index.md | 좌표 표와 미검증 조건 기록 | 그림 제작 경계의 해석 고정 |

### 결정 대기와 다음

- 작업 A의 제안은 기본 Onyx Normal 리전의 실제 위치·크기를 공개 `GetNormal`로 읽고 투명 가장자리만 제외해 맞대는 것이다. 프레임 크기에 고정 inset을 빼는 방식은 native hitRect에 의존한다.
- 다른 스킨·Masque 비활성은 기존 프레임 기반 호환 경로를 사용하는 정책이 가능하다. 픽셀 맞댐 보장은 기본 Onyx로 한정해야 한다. master 판단 대상으로 반환한다.
- 게임에서 버튼 크기·hitRect inset·필터링·배율을 직접 확인하지 않았다. Step 82 원배율 PNG는 다음 발주까지 대기한다.

## Step 82 · 원배율 도면과 테두리 비교

- 받은 발주에 따라 3개 기준 PNG와 접점 확대 그림, 실제 기존 그림의 합성 비교를 작성한다. `geometry.json`은 Step 81 기준 자료로 동결한다. 새 좌표 캡처에는 현재 HEAD와 파일 해시를 기록한다.
- 현재 복원 지점은 Step 81 커밋 `727d2425`다. 새 쓰기 범위는 기존 발주의 `preview.py`, `index.md`, 이 work_log, 같은 참조 폴더의 PNG다.

### 영향 지도

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| preview.py의 기본 CLI와 geometry() | 같은 규칙·호출자 | 이전 파일 전문과 출력 흐름 대조 | 함께 고침 | 기본 실행은 동결 JSON을 읽어 렌더, 새 캡처는 명시 출력 경로 사용 |
| geometry.json | 입력 생산자·동결 자료 | SHA-256 `dcb09f0e1c7c64516e3f7630f77b4ce5a9e1be08f285103a635c04f2e27e44ac` | 확인만 | Step 81 기준 보존 |
| Composition:GetPlan, GetPartsPlan, visible_parts | 실제 조립·호출 대상 | 앞 스텝 전문 읽기와 실제 Lua 반환값 대조 | 확인만 | 기존 통그림과 새 실물 부품의 실제 배치 재사용 |
| Onyx Base/Frame.tga | 원본 텍스처 입력 | 앞 스텝 파일·알파 해시 대조 | 확인만 | 같은 축별 배율로 실제 Normal 픽셀 표시 |
| 3개의 기준 PNG·접점 비교 PNG·기존 그림 비교 PNG | 새 소비 산출물 | 원배율·사각형 단위 대조 | 함께 작성 | 15개 구획과 3픽셀·0픽셀 비교 |
| index.md | 실행법·사용자 읽기 | 전문 읽기 | 함께 고침 | 새 렌더 명령과 모형 한계 기록 |
| 다른 참조 사본·Collection 소스 | 쌍둥이·기반 코드 | Git 상태 및 `geometry.json` 출처 해시 | 확인만 | 현재 작업에서 변경 범위 밖 |
| 기존 시험 | 새 렌더를 잠근 기존 시험 없음 | parts.py와 신규 CLI 조사 | 확인만 | 실제 렌더 치수와 좌표·픽셀 검사로 확인 |

### 추가 읽기

- Phase 32.1 세부계획 1–12, Step 81 index.md 1–31, work_log 1–86과 `preview.py` 1–282를 재확인했다.
- visual-design의 core_principles.md 1–144, accessibility.md 1–116, verification.md 1–51을 읽었다. 도면은 세 해상도의 동일 구조를 비교하는 정적 시리즈다. 색과 라벨을 함께 사용하고 실제 게임 갈무리와 구분한다.

### 구성·실행 결과

- 자연 단위는 고정 배치 도면, Onyx 접점 비교, 기존 통그림 재현, 실제 TGA 부품 합성 경로, 근거 문서로 나눴다. 각 단위는 기존 좌표·호출 계약과 대조한 뒤 아래 실행으로 함께 확인했다. 모든 그림은 시뮬레이션이다.
- `layout_{fhd,qhd,uhd}.png`는 실제 크기 1920×1080·2560×1440·3840×2160이다. 채팅 3칸·행동·미니맵의 외곽과 안쪽, 위 띠·ribbon·status, 실제 Onyx Normal의 알파 픽셀을 표시한다. Onyx 원본은 정사각형 알파 bbox를 자른 뒤 양축 동일 배율로만 그린다.
- `contact_{fhd,qhd,uhd}.png`는 각각 1312×402·1504×450·2016×578이다. 픽셀을 4배 정수 확대해 기존 3픽셀 틈, gap만 0일 때 1픽셀 틈, 목표 0픽셀 접점, 합성 inset 4의 2·2·4픽셀 겹침을 비교한다.
- `comparison_{fhd,qhd,uhd}.png`는 1920×788·2560×896·3840×1188이다. 실제 Devil 기존 TGA와 `Composition:GetPlan`의 조각 좌표·축별 크기를 사용해 늘어난 그림을 재현하고, 바로 아래에 고정 구획 도면을 원배율로 놓았다. 이 Pillow 필터 재현은 게임의 texture sampler 실측이 아니다.
- `horde_seam_comparison.png`는 1500×976이다. 채팅2↔행동 칸의 중앙 높이 y 956·1298·1972에서 기존 스트로크는 `[844,856)`, `[1193,1211)`, `[1845,1873)`다. 기존 중심 850·1202·1859와 목표 877·1239·1909의 차이는 −27·−37·−50픽셀이다. 중앙행 폭은 12·18·28픽셀, 목표 공유 폭은 14·18·26픽셀이다. 전체 장식 알파 폭으로 과장하지 않고 중앙행 밝기 문턱과 세로 연속 막대의 확대 대조라고 index에 명시했다.
- 실제 부품 합성은 `compose_tga_parts(theme, name, parts_root=None)` 및 CLI `--theme`, `--parts-root`로 지원한다. 기존 `parts.py`의 실제 Lua 실행, `visible_parts`의 좌표·layer·sublevel과 원본 TGA를 사용하며, 마지막 부품 조각은 자르고 늘리지 않는다. 아직 새 테마 부품은 만들지 않았으므로 스크래치의 기존 단색 견본 TGA 3세트로 이 경로를 실행했다.
- 기본 CLI는 동결된 geometry.json을 읽는다. `--geometry <새 경로>`만 현재 소스의 좌표 캡처를 생성하며 기존 파일 경로는 거부한다. 현재 HEAD와 입력 SHA-256, Collection dirty 경로를 새 캡처에 기록한다. Step 81 JSON은 변경하지 않았다.

### 실행 명령과 판정 줄

1. 저장소 루트에서 `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/preview.py`를 실제 실행했다. 종료 0.
   - `render fhd 1920x1080 current_gap=3 desired_gap=0 panels=5`
   - `render qhd 2560x1440 current_gap=3 desired_gap=0 panels=5`
   - `render uhd 3840x2160 current_gap=3 desired_gap=0 panels=5`
   - `horde fhd y=956 stroke=[844, 856] centre=850.0 target=877 offset=-27.0 shared_width=14`
   - `horde qhd y=1298 stroke=[1193, 1211] centre=1202.0 target=1239 offset=-37.0 shared_width=18`
   - `horde uhd y=1972 stroke=[1845, 1873] centre=1859.0 target=1909 offset=-50.0 shared_width=26`
   - 원 출력: `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{f5c8ea0b-6753-4f13-8771-c7ff77f9a191}/Temp/hud-step82-render-close-48q6ndhl/render.log`.
2. `python -X utf8 -I -`로 실제 출력 파일과 동결 JSON을 읽는 스크래치 검사를 실행했다. 종료 0. 각 패널의 8개 경계 픽셀, 네 변 두께, 12개 공유 막대 폭, 세 해상도, 목표 ring의 네 변과 0픽셀 틈을 확인했다. 같은 실행에서 `preview.py --geometry <새 스크래치/current-geometry.json>`를 호출해 현재 커밋과 dirty 경로를 대조하고, `hud_parts.write_placeholders` → `compose_tga_parts`로 실제 TGA 파일 3세트의 합성을 실행했다.
   - `fhd native=(1920, 1080) single_border=6 shared_stroke=14 current_gap=3 contact_gap=0`
   - `qhd native=(2560, 1440) single_border=8 shared_stroke=18 current_gap=3 contact_gap=0`
   - `uhd native=(3840, 2160) single_border=12 shared_stroke=26 current_gap=3 contact_gap=0`
   - `PASS panels=15 shared_strokes=12 native_sizes=3 gaps=3/0 capture=SHA real_TGA_path=3 baseline_hash=unchanged Collection_diff=empty`
   - 원 출력과 새 캡처·단색 TGA: `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{ecf4f78f-1aed-4317-96e1-a98cd75e2477}/Temp/hud-step82-close-3fuhpq9e/verify.log` 및 같은 폴더.
3. geometry.json SHA-256은 `dcb09f0e1c7c64516e3f7630f77b4ce5a9e1be08f285103a635c04f2e27e44ac` 그대로다. `git diff --name-only -- Collection`은 빈 출력이다. 마스터의 계획·요청 대장 변경은 건드리지 않았다.
4. FHD 배치·접점·기존 그림 비교 및 최종 Horde 확대 그림을 실제 이미지 뷰어로 확인했다. 해상도별 픽셀 좌표와 두께 판정은 위 기계 검사로 확인했다. 게임 실행·입력·갈무리는 수행하지 않았다.

### 후속 지시와 한계

- R250: 잘못된 호드 칸막이는 기존 그림을 재단하는 대신 확정 중심에 새로 그릴 대상이다. 기존 TGA와 preset은 수정하지 않았다.
- R251·R252: 모든 가로·세로 한 변은 6·8·12픽셀, 공유 막대는 14·18·26픽셀로 통일한다. 이음 부품의 그림 폭 16·20·32와 캔버스 폭 16·32·32는 별개다.
- R253: 문장은 채팅3 우측하단에 걸쳐 놓고 중앙 금지. 현재 Composition의 선택 부품 문장 65%·세로 중앙 위치는 이후 구현 대상이라고 index에 기록했다.
- R254: 채팅3칸의 안쪽을 전부 반투명 색 필터로 만들며 뒤가 보여야 한다. 현재 단색 도면은 구획용이다. 새 그림 단계의 목표로 기록하고 시뮬레이터 기능은 추가하지 않았다.
- 기본 Onyx 맞댐 경계는 코드·알파 원본으로 도출한 모형이다. 실제 게임의 native hitRect, sampler, UI scale과 다른 스킨은 미검증이다. 기존 프레임에서 2픽셀 gap만 제거하는 방식으로 완료할 수 없다는 근거를 전달한다.
- 이 작업은 Codex 구현·측정 결과다. R250–R254 목표는 마스터가 전달한 사용자 후속 지시이며 자체 판단과 구별했다. 외부 제작물인 기존 Onyx/테마 원본 파일 경로와 해시는 근거로만 기록했다.

### 반환 전 복구 읽기

- 상속된 AGENTS 지시 및 현재 발주·후속 메시지를 다시 읽고, 지정한 8개 정책을 전문 재독했다. 출력이 잘린 정책은 개별 재출력했다. 디스크 루트 `AGENTS.md`는 존재하지 않았으며 사용자 메시지의 원문이 현재 적용 지시다.
- Phase 32.1 세부계획 1–12 및 후속 13–16, work_log 1–109, index 1–31 → 수정 후 1–54, preview.py 1–230 및 221–543을 실제 출력으로 재독했다. appearance-27 1–88, appearance-28 1–129(잘린 71–95 재독), Composition.lua 1–180·181–518, parts.py 1–200·201–450·451–659, hud_parts.py 1–269를 재독했다.
- 이전 호출의 휘발 scratch 로그는 복구 읽기 시 경로가 없어 직접 다시 열지 못했다. 따라서 반환 근거를 남기는 최종 기계 검사를 새 scratch에서 실행하고 위 판정 줄을 저장했다. 이미 확정된 프리셋·애드온은 수정하지 않았다.

Step 82의 작업 A 산출과 실행 확인을 반환한다. 독립 검수와 커밋은 마스터 몫이며, 후속 그림·게임 반영은 이 발주 범위 밖이다.
