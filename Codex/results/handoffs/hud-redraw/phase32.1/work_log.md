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
