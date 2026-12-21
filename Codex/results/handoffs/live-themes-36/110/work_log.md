# 110 작업 A 기록

상태: 구현·지정 실행 게이트 완료, 독립 검수 대기. 지정 작업 트리의 기존 변경은 보존한다.

읽은 범위: D:/Projects/AGENTS.md:1–80; change-control/SKILL.md:1–23 및 feedback_change_impact_analysis:1–65, code_ownership_scope:1–83, code_comment_discipline:1–41, post_edit_runtime_verification:1–46; feedback_flow_interruption:1–66; feedback_full_file_read_required:1–57; feedback_unit_loop:1–73. 원본 경로는 발주문 그대로다. 출력이 잘린 읽기는 개별 재읽기로 보완했다.
입력: 110/brief.md:1–11, 36장 계획:1–157, 36.2-rev2 세부계획:1–3, 요청 대장:1–7, TRIAGE:1–4 전문.
코드: DevilForever_ChatSetup/Chattynator.lua:1–430, ChatLayout.lua:1–304, DevilForever_Appearance/Composition.lua:1–916, tests/chatsetup/run.py:1–1624 전문. presets/fhd,qhd,uhd.lua는 배치 데이터로 Python 정규식 파싱하여 chat1–3와 ribbon의 x,y,width,height를 추출했다(각 768행; 전문 정독으로 세지 않음).
Chattynator/AGENTS.md:1 읽음. reference 사용 금지 문구가 있어 부모에게 충돌을 보고하고 해당 하위 Lua 읽기·수정을 보류했다.

변경 목록: 관리 영수증이 맞는 세 창의 탭·본문·입력·손잡이 공간을 안쪽 칸에 맞춘다. 폰트·채널·수동 변경 보존. 반 줄 표시를 완전한 줄 단위로 처리한다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| ChatSetup/Chattynator.lua | 같은 값·규칙, 생성·호출 | prepared/panelInner/placements/Follow 전문 및 rg | 함께 고침 | 현재 strip 위 탭 배치를 칸 안쪽으로 변경 |
| Chattynator/Display/Main.lua, ScrollingMessages.lua, Buttons.lua, Tabs.lua; Skins/DevilForever.lua | 소비·호출·피호출 | 전문과 부모 범위 확인 | Display 4개 함께 고침; 스킨 확인만 | 관리 receipt와 실제 본문·탭·입력·버튼·핸들 연동 |
| Core/Presets/fhd,qhd,uhd.lua | 입력 생성 | Python 배치 데이터 파싱 | 확인만 | 원본 데이터와 프리셋 보존 |
| Appearance/Composition.lua | 입력 생성·이웃 규칙 | 전문 | 확인만 | border=6/8/12, alliance textInset=10/14/20; troll 별도 inset 없음 |
| ChatSetup/ChatLayout.lua | 대체 흐름 | 전문 | 확인만 | Chattynator active 시 native 경로 정지 |
| tests/chatsetup/run.py | 잠근 시험·사용처 | 전문 | 함께 고침 | 기존 strip 기준 검사 변경, 실제 관리 receipt·본문 시험 추가 |
| patches/Chattynator.patch | 생성된 쌍둥이 사본 | rg MESSAGE_TOP/resizeWidget/TextInset 및 발주 | 영향 없음(부모 처리) | A 수정 금지 |
| 36장 계획·요청 대장·TRIAGE·발주 | 기록·포인터 | 전문 | 확인만 | A 소유 밖; 부모 기록 유지 |
| 덱·README | 사용자 표면 | 발주 대상 및 rg 범위 확인 | 영향 없음 | 이번 지정 대상 없음 |

기계 검색: rg -n appearance.chat[123]/appearance.ribbon/TextInset/FIT_VERSION/MESSAGE_TOP/resizeWidget Collection/AddOns/DevilForever_ChatSetup Collection/tests/chatsetup Collection/patches/Chattynator.patch. 결과는 기존 prepared 상수·Follow·시험·생성 패치 연결.
실행: 제품 시험 아직 미실행. 파일 행수 조회용 python -c는 PowerShell 인용 오류로 rc=1; stdin 스크립트 재실행은 rc=0, 파일별 행수 및 3규격 배치 12개 추출 완료. 제품 시험 판정으로 세지 않음.
결정 대기: Chattynator/AGENTS.md 충돌은 부모 확인 대기. 게임·설정·패치·commit·스폰·삭제 없음.

부모 확인: 현재 설치 대상 자체의 필수 연동부를 수정하는 범위로 계속 진행 지시를 받았다. AGENTS 원문 유지. 수정 전 사본: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{4e670f8d-fbe9-44a6-a4e7-9d9cdb67e1c7}\Temp\wf110-before-j69griyc
영향 지도 보완: Display/Main.lua:1–315, ScrollingMessages.lua:1–288, Buttons.lua:1–394, Tabs.lua:1–611, Skins/DevilForever.lua:1–286 전문 정독. Main·ScrollingMessages·Tabs 함께 고침으로 시작, 이후 버튼 상대 anchor 연동으로 Buttons도 함께 고침. 스킨은 확인만. Main의 관리 receipt 판정·탭·resize·입력 공간 및 ScrollingMessages의 줄 스크롤/줄 경계 clip을 함께 변경한다. 생성 패치는 부모 처리.

## 구현과 판단

- prepared는 탭·입력 포함 창 전체를 panelInner에 배치한다. 관리 창만 최소 80×80을 적용하여 fhd×0.555555568의 안쪽 너비 236.1111164도 240으로 늘어나지 않는다. 일반 창의 원래 240×140 기준은 보존한다.
- FIT_VERSION=2 유지: 현장 버전2의 유효 receipt 창만 이동하며 수동 창은 관리에서 빠진다. seed는 WINDOWS 변경 알림 전에 receipt를 만든다.
- Main은 탭 오른쪽 26단위를 손잡이에 남기고, 버튼 30단위와 본문을 분리한다. Buttons의 상대 offset도 -2/+2로 함께 변경하여 본문이 밀린 만큼 버튼도 밀리는 중복을 해소했다. 아래 입력은 좌우 8단위·아래 4단위를 남긴다. 입력기(IME, Input Method Editor) scale 1과 기존 폰트 경로는 유지했다.
- ScrollingMessages는 관리 창에서 상단 clip을 래핑 줄 경계로 조정하고 긴 메시지를 통째 버리지 않는다. lineOffset은 현재 메시지의 행 수 미만이며 fetch 수를 늘리지 않는다. 여러 메시지 체인의 최신 메시지는 visibleLines[1]로 고정했다. 새 메시지 수신 중 읽던 메시지와 offset을 유지한다. 행 높이는 실제 FontString 높이/행 수로 계산한다. 아래 경계도 행 사이에 맞춘다.
- Chattynator가 먼저 로드되는 TOC 순서를 확인했다. Setup 공개 전 Reset은 저장 크기를 최소 크기로 강제 변형하지 않고, Setup 첫 Follow는 좌표가 같아도 WINDOWS 알림을 한 번 보내 실프레임을 재평가한다. 이후 좌표 미변경 Follow는 다시 알리지 않는다.

추가 영향 지도: Chattynator.toc:1–71, ChatSetup.toc:1–11, Chattynator/Core/Initialize.lua:1–256은 로드 순서·생성 호출 입력(확인만). Core/Objects.lua:1–11, Constants.lua 전문, Config.lua:1–405, Fonts.lua:1–175, Skins/Main.lua:1–114 전문. Skins/Dark.lua:1–170은 버튼 크기 26×28 확인을 위해 읽은 부분이며 전문 읽음으로 세지 않는다. 나머지 Dark 출력의 중간 truncation은 판단 근거에서 제외한다.
편집 후 정독: Main 변경 함수 및 Reset/WINDOWS/UpdateEditBox 호출(diff와 216–330), ScrollingMessages:1–334, ChatSetup:1–255 및 Follow/새 predicate 300–375, Tabs PositionTabs 변경 문맥, Buttons Update의 inside 좌우 분기, 시험 run.py:1581–1855 및 변경한 기존 geometry 검사 문맥. 새 run_selected.py:1–12 전문. Lua 제품은 LF, 시험 run.py는 최초 읽기에서 감지한 CRLF를 유지했다. Git 저장 blob은 LF라 git diff 줄바꿈 정규화 값과 작업 사본 값은 구분했다.

## 실행 명령과 판정

작업 위치는 전부 D:/Projects/Project_WF/_local_only/hud35. 매 실행 Python tempfile.mkdtemp로 새 스크래치를 생성했으며 삭제하지 않았다.

1. `python -I Collection/tests/chatsetup/run.py`: rc=0; `lupa=2.8 cases=49 passed=49 failed=0`. 당시 47개 기존+새 2개. 원 출력: wf110-test-n8l4eu9n/chatsetup.txt (도구가 반환한 sandbox Temp 경로).
2. `python -I -` stdin에서 runpy로 suite를 읽고 CASES를 다음 3개 이름으로 골라 main 실행: chattynator_message_area_is_the_panel_inner_rect / chattynator_managed_long_message_scrolls_by_complete_rows / chattynator_prepared_bounds_input_handle_and_button_methods. rc=0; `lupa=2.8 cases=3 passed=3 failed=0`. 원 출력: wf110-fix-test-_35r4erc/chatsetup.txt. 수정된 너비·버튼·최신/오래된 메시지 체인 게이트.
3. 동일 stdin 실행 방식으로 current_receipts_refit_without_reclaiming_manual_windows / prepared_bounds_input_handle_and_button_methods / reload_before_setup_keeps_small_saved_size_and_refreshes_once(모두 chattynator_ 접두사). rc=0; `lupa=2.8 cases=3 passed=3 failed=0`. 원 출력: wf110-reload-test-v6oqp483/chatsetup.txt. Setup 지연 공개·최초 reflow 수정에 연동된 시험만 재실행.
4. `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_theme_text_insets_still_drive_the_whole_window`: rc=0; `lupa=2.8 cases=1 passed=1 failed=0`. 원 출력: wf110-inset-test-5ppnt90v/chatsetup.txt. 3규격 alliance TextInset 호출과 직사각형 확인.
5. `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_managed_long_message_scrolls_by_complete_rows`: 행 높이 계산 수정 후 rc=0; `lupa=2.8 cases=1 passed=1 failed=0`. 원 출력: wf110-row-test-u5dgfphr/chatsetup.txt. 아래 행 경계 정정 후 같은 시험의 마지막 실행도 rc=0; `lupa=2.8 cases=1 passed=1 failed=0` (원 출력 경로는 마지막 도구 반환의 wf110-bottom-row-test-* /chatsetup.txt).
6. stdin `python -`에서 lupa.lua51 loadstring으로 변경 Lua 5개 컴파일: rc=0; `PASS Lua 5.1 compile files=5`. `git diff --check --` 뒤 변경 Lua 5개와 tests/chatsetup/run.py 지정: rc=0, 출력 없음. 컴파일은 위 실제 메서드 실행을 대신하는 판정이 아니다.

현재 CASES 총 52개다. 기존 성공 시험 전체를 반복하지 않았으며 마지막 전체 묶음 52개 실행이라고 쓰지 않는다. 제품의 후속 수정마다 해당 메서드/연계 시험만 재실행했다. 시험은 실제 제품 Lua를 Lupa Lua 5.1에서 불러 실행하며 게임 FontString/프레임은 stub이다. 실게임의 실제 글자 측정·시각적 첫 줄·한영 전환·드래그·입력 활성화 확인은 총괄 몫으로 남긴다.

최종 변경: 제품 5개(ChatSetup/Chattynator.lua, Chattynator/Display/Main.lua·ScrollingMessages.lua·Tabs.lua·Buttons.lua), tests/chatsetup/run.py, 110/run_selected.py, 이 work_log.md. 패치·게임·설정·다른 작업자 파일·AGENTS 변경, commit·spawn·삭제 없음. 원 출력과 사전 사본은 휘발 스크래치라 판정 근거는 위 판정 줄이다. 사전 사본의 후속 조회는 sandbox Temp 교체로 FileNotFoundError(rc=1)가 났으며 제품 시험 실패로 세지 않는다. HEAD 추적 소스 복원 가능 상태는 유지했다.
결정 대기 없음. 독립 검수와 부모의 생성 패치·실게임 적용은 미수행. 검수 발견이 있으면 이 세션을 다시 불러 수정한다.


## 검수 중간 1 수정 — 역방향 행 경계

컴팩션·재개 없음, 같은 A 세션에서 앞선 읽기 상태를 유지했다. 이번 정독: audit_log.md 전문(1–56), API/CustomTab.lua:1–72, ScrollingMessages.lua:1–100 및 306–334, tests/chatsetup/run.py:1641–1740, run_selected.py:1–11. 검수 재현과 실제 offset<0 분기를 대조하여 결함을 확인했다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| ScrollingMessages ScrollByAmount 및 Render의 행 offset 처리 | 같은 규칙·호출·소비 | 검수 1건 원문과 제품 함수 대조 | 함께 고침 | 역방향 새 메시지 행 수를 Render 측 측정으로 복원; 최신·오래된 경계 고정 |
| tests/chatsetup/run.py의 managed_long_message 시험 | 잠근 시험·소비 | 기존 실제 제품 Lua 메서드 호출 시험 정독 | 함께 고침 | 최신2행/이전3행 왕복, 양끝 및 기본 창 회귀 |
| CustomTab.lua | 지도 밖 연결·소비 | 1–72 전문 | 확인만 | 전투 기록 영역 사용, 이번 행 스크롤 변경의 직접 소비 없음 |
| Messages 입력·FontString pool | 입력 생성·피호출 | 앞선 Render 전문 및 이번 측정 문맥 | 확인만 | GetNumLines 측정 계약 유지 |
| patches/Chattynator.patch | 생성 사본 | 이전 지도·이번 발주 | 영향 없음(부모 처리) | A 변경 금지 |
| 기존 brief/TRIAGE/audit | 기록·포인터 | 발주 및 audit 원문 | 확인만 | 기존 기록 보존 |

변경 전 판정: (1,0)→+2→(2,0)→-1은 (1,1)이어야 하나 offset=0 강제가 행을 생략한다. 새 메시지의 실제 행 수는 Render에서 이미 측정하므로 음수 offset을 그곳에서 해석한다.

수정 후 정독: ScrollingMessages.lua:49–84 및 313–340; run.py:1691–1755. 음수 offset을 새로 렌더한 메시지의 rows+offset으로 바꾸며, 최신 경계에서는 0, 오래된 경계를 넘으면 마지막 메시지의 첫 행(rows-1)에 머문다. 일반 창의 분기는 변경하지 않았다. 실제 최신2행·이전3행 제품 Render/ScrollByAmount 왕복에서 (1,0)→+2→(2,0)→-1→(1,1)→+1→(2,0)를 확인했다. 한 줄 왕복·양끝 경계·기본창·기존 긴 메시지/새 메시지 수신 검사도 같은 수정 시험 안에서 통과했다.
실행 명령: `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_managed_long_message_scrolls_by_complete_rows`.
판정: rc=0; `PASS chattynator_managed_long_message_scrolls_by_complete_rows`; `lupa=2.8 cases=1 passed=1 failed=0`.
원 출력: sandbox Temp의 `wf110-reverse-row-test-4jle7n1c/chatsetup.txt`. 새 tempfile.mkdtemp 사용, 삭제 없음. 바뀐 시험만 실행했고 기존 성공 시험 전체 반복 없음.
이번 변경 파일은 ScrollingMessages.lua, tests/chatsetup/run.py와 이 기록뿐. Lua LF·Python CRLF 보존. CustomTab·brief·TRIAGE·패치·게임·설정·타 파일 미수정. commit·spawn 없음. 결정 대기 없음. 동일 검수 B의 재검증 대기.


## 현장 1번 창 복귀와 입력기 여백

같은 세션이며 compaction 없음. field-fix.md:1–11 전문, ChatSetup/Chattynator.lua:1–417 재독, Main.lua:226–270, run.py:1739–1804, Skins/DevilForever.lua:251–286 및 ChatLayout.lua:1–70 연결 재확인(이 두 파일의 앞선 전문 읽기 상태 유지). rg -n -i dfchatfit/DEVILFOREVERCHATFIT Collection/AddOns 결과 0으로 새 명령 충돌 없음 확인. 검색은 원문 정독 보조다.

| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| ChatSetup/Chattynator.lua | 규칙·생성·소비·호출 | Follow, prepared, seededProfile, bridge | 함께 고침 | 좌표 하드코딩 없이 seeded 현재 프로필의 public만 명시적으로 한번 재정렬 |
| Display/Main.lua | 피호출·표시 소비 | ApplyPreparedInterior | 함께 고침 | 오른쪽 입력기 여백 24단위 |
| tests/chatsetup/run.py | 잠근 시험·입력 | 실제 현장 window 상태와 command 실행 | 함께 고침 | receipt가 nil인 public만 회수, 나머지 불변·이후 수동 이동 보호 |
| Skins/DevilForever.lua, ChatLayout.lua | 입력·전역·bridge | 기존 전문 및 이번 연결 재확인 | 확인만 | 실제 WINDOWS 알림과 전역 공개 계약 유지 |
| 생성 patch | 쌍둥이 사본 | 기존 지도 | 영향 없음(부모 처리) | A 수정 금지 |
| field-fix·brief·TRIAGE | 기록·포인터 | 발주 및 현장 기록 | 확인만 | 기존 기록 보존 |

선택: /dfchatfit 명령. 특정 게임 좌표를 제품에 넣지 않는다. 현재 seeded 프로필에서 공통 prepared 계산으로 1번만 재정렬하고 receipt를 다시 만든다. 자동 Follow는 나중의 수동 이동을 계속 보존한다. 총괄이 직접 게임에서 명령을 실행하며 사용자에게 입력을 요구하지 않는다.

수정 후 정독: ChatSetup/Chattynator.lua:351–396 및 끝 16행(명령 등록), Main ApplyPreparedInterior의 TOPRIGHT 인수 -24, run.py:1866–1925(현장 상태·명령·수동 보호 시험) 및 1780–1782 입력 여백 assertion. 기존 Lua LF·Python CRLF 유지.
실행 명령: `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_explicit_public_refit_restores_only_requested_window chattynator_prepared_bounds_input_handle_and_button_methods`.
판정: rc=0; 두 named case 모두 PASS; `lupa=2.8 cases=2 passed=2 failed=0`. 실제 field-fix의 position/size와 nil receipt를 시험 입력으로 넣고 `/dfchatfit` 실제 등록 handler를 실행했다. 1번 prepared 위치 복구·2/3번 불변·이후 수동 이동 보존·전투 중 미실행·kept 프로필 미회수·명령 충돌 시 기존 alias 보존을 확인했다. Main 실제 메서드의 오른쪽 inset=24도 확인했다.
원 출력: sandbox Temp `wf110-field-refit-test-mxhrp5xe/chatsetup.txt`. 새 tempfile.mkdtemp 사용, 삭제 없음. 수정한 두 시험만 실행, 이전 성공 시험 반복 없음. 지정 세 파일의 `git diff --check --` rc=0, 출력 없음.
총괄 후속: 이 제품과 생성 패치 반영 및 리로드 후, 총괄이 게임 입력으로 `/dfchatfit`을 직접 한 번 실행한다. 사용자가 명령을 입력할 필요는 없다. 이후 자동 Follow는 다시 사용자의 수동 위치를 보존한다. 실게임 1번 복귀·한영 아이콘의 실제 43px 여유는 미검증이다.
이번 변경 파일: ChatSetup/Chattynator.lua, Display/Main.lua, tests/chatsetup/run.py, work_log.md. 좌표는 시험에만 있고 제품 하드코딩 없음. 패치·게임·타 파일·설정 변경, 스폰·커밋·삭제 없음. 결정 대기 없음.


## R100 관리 창의 평상시 본문 여백

같은 세션·compaction 없음. edge.md:1–10 전문, 현재 REQUEST_LEDGER_phase36.2-rev2.md:1–12, 세부계획:1–5 및 TRIAGE 전체, Main.lua:1–352 재독. Buttons Update 271–375 재확인. 기존 전문 읽은 Tabs·ScrollingMessages·CustomTab·Skins 및 ChatSetup 연결은 앞선 문맥 유지.

| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| Display/Main.lua | 규칙·생성·호출·소비 | ApplyPreparedInterior, 기존 0.08초 ticker, Refresh Locked | 함께 고침 | 숨은 탭/버튼 칸을 해제, 창 전체 hover와 기존 hide 완료에 따라 공간 확보 |
| Display/Buttons.lua·Tabs.lua | 입력·호출·피호출 | 기존 전문 및 Update/OnEnter/OnLeave 문맥 | 확인만 | 기존 너비·높이·2초 hover 숨김 유지; 세로 버튼은 열릴 때만 공간 확보 |
| ScrollingMessages.lua·CustomTab.lua·Skins/DevilForever.lua·Dark.lua | 표시 소비·입력 | 이전 전문/부분 범위와 제품 연결 | 확인만 | 기존 메시지 인덱스·행 offset 유지한 Render 재호출; 폰트/행 높이/스킨 변경 없음 |
| ChatSetup/Chattynator.lua | 관리 판정·명령 호출 | 앞선 전문 및 현재 발주 | 확인만 | /dfchatfit와 receipt 보존 |
| tests/chatsetup/run.py | 잠근 시험·사용처 | prepared_bounds 시험 및 새 hover 메서드 시험 | 함께 고침 | 평상시 여백·hover 열림/지연닫힘·수동창 보존 |
| 생성 patch | 쌍둥이 사본 | 기존 지도 | 영향 없음(부모 처리) | A 수정 금지 |
| edge·요청·계획·TRIAGE | 기록·포인터 | 전문 | 확인만 | 현장 요청과 보존 범위 대조 |

선택: 별도 가로 도구줄을 만들지 않고 기존 탭과 버튼 hover를 유지한다. 본문을 닫힌 상태에서는 wrapper left=4/right=-1, FontString의 기존 +3/-1 및 ScrollingMessages right=-5와 합쳐 좌우7단위(4K 약12.6px)로 맞춘다. top은27→4단위. 도구를 표시할 때만 원래 칸을 확보하고 기존 hide 완료까지 기다린다.


### R101–104 추가 지시 반영 — R100 초안의 본문 안 탭 배치는 취소

추가 정독: edge.md:1–14 전문(실물 관측자는 총괄), 요청 대장:1–16을 앞선 읽기+추가 행으로 커버, 세부계획:1–7, TRIAGE:1–21. Tabs.lua:45–87 및 Main.lua:236–335 변경 후 문맥, ChatSetup:163–181·233–247, run.py:1906–2047(추가 시험) 정독. 3규격 ribbon/panel 배치 데이터는 이전 Python 추출 값과 대조했다.

| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| ChatSetup/Chattynator.lua | 입력 생성·규칙·호출 | rootRect(appearance.ribbon), seed | 함께 고침 | ribbon 아래 끝에서2px 안쪽 중심선 제공; 새 seed 끝에서만 LOCKED=true |
| Main.lua | 소비·호출·피호출 | title anchor, UpdatePreparedHover, 기존 ticker·Locked refresh | 함께 고침 | 제목을 독립 띠에, 본문 top=-4 고정; 왼쪽8단위 hot edge/활성 버튼에서만 폭 변경 |
| Tabs.lua | 소비·클릭·표시 | PositionTabs, 기존 DevilForever 스킨의 글자 anchor | 함께 고침 | managed+devilforever만 높이12와 글자 중앙·hit rect 0; 폭과 다른 스킨 보존 |
| Skins/DevilForever.lua | 탭 입력 | 기존 전문과 Tab font/underline anchor | 확인만 | 폰트 크기 보존, PositionTabs의 관리 분기에서 실제 탭 모양 조정 |
| Buttons.lua | hover·hide 입력 | 기존 실제 OnEnter/OnLeave/Update | 확인만 | 기존 fade와2초 timer 재사용, 새 timer 없음 |
| ScrollingMessages.lua | 본문 소비 | Render 호출 계약 | 확인만 | 제목 hover에는 Render 없음; 버튼 rail 전환 때만 기존 index/lineOffset 유지한 Render |
| run.py | 잠근 시험 | 실제 Main/Buttons/Tabs 함수 실행 | 함께 고침 | 제목3개·hover·hit area·락·3규격·수동·다른 스킨 |

최종 구현: 평상시 본문 좌우7 UI단위(4K 약12.6px), 위4단위. 세 제목은 ribbon 기준 4K y=1818, qhd1184/fhd858 중심. 탭·클릭 높이12 UI단위라 4K y1807.2–1828.8 안에 들어간다. 클릭/hit 영역을 확장하지 않는다. 제목 hover와 잠금은 본문 top·폭을 바꾸지 않는다. 버튼 rail은 왼쪽8단위(4K 약14.4px) 또는 이미 활성인 버튼 열 위에 포인터가 있을 때만 열며 본문 일반 링크·스크롤 위치는 hot area가 아니다. 기존 숨김 완료 전에는 rail을 유지한다. 잠기면 손잡이 미노출, 탭 전환/hover 유지. 기존 프로필 lock은 강제 변경하지 않고 새 seed 끝의 b.Set(LOCKED,true)만 추가했다. /dfchatfit 및 IME 오른쪽24 유지.

실행 이력(전부 새 tempfile.mkdtemp, 원 출력은 해당 sandbox Temp):
- R100 초안 해당2시험: `python -I .../110/run_selected.py chattynator_prepared_bounds_input_handle_and_button_methods chattynator_managed_hover_uses_idle_margins_and_waits_for_hidden_tools` → rc=0; `lupa=2.8 cases=2 passed=2 failed=0`, wf110-edge-test-bqh000rg/chatsetup.txt. 이 결과를 취소된 제목 배치의 최종 근거로 쓰지 않는다.
- 추가 띠·잠금 구현 후 같은2시험 → rc=1; cases=2 passed=1 failed=1. 신규 시험에서 1번 창까지 순회할 때 테스트 ChatFrame1EditBox 대체 객체를 만들지 않은 오류였다. 제품 오류로 판정하지 않았다. wf110-strip-test-aa31xxo7/chatsetup.txt.
- 시험 객체 보완 후 `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_managed_hover_uses_idle_margins_and_waits_for_hidden_tools` → rc=0; `lupa=2.8 cases=1 passed=1 failed=0`, wf110-strip-test-fix-l4lt7qw3/chatsetup.txt.
- 3규격·다른 스킨 보존 추가 후 같은1시험 → rc=0; `lupa=2.8 cases=1 passed=1 failed=0`, wf110-strip-final-test-gsfkmao9/chatsetup.txt.
- 실제 locked 탭 전환 함수와 기존 프로필 reload/해제 보존 추가 후 같은1시험 → rc=0; `PASS chattynator_managed_hover_uses_idle_margins_and_waits_for_hidden_tools`; `lupa=2.8 cases=1 passed=1 failed=0`, wf110-lock-tab-test-6d3se7ae/chatsetup.txt.
- `git diff --check --` 뒤 ChatSetup/Chattynator.lua, Display/Main.lua·Tabs.lua, tests/chatsetup/run.py 지정 → rc=0, 출력 없음.

검사 방법: 실제 제품 Lua Main·Buttons·Tabs의 hover/PositionTabs/SetTabSelectedAndFilter를 Lupa에서 실행. 게임 widget·timer·fade는 대체 객체를 사용했다. 본문 일반 포인터에서 렌더0회, 제목 hover에서 추가 렌더0회, 버튼 열 열림·닫힘에서만 각1회, index/lineOffset 불변, 잠금 후 손잡이 숨김·탭 선택·reload 유지 및 사용자 해제 보존을 확인했다. 실게임 글자·클릭 영역 육안·최종 배치/잠금 입력은 총괄 몫이며 이 A는 게임 접근하지 않았다.
이번 최종 변경 파일: ChatSetup/Chattynator.lua, Display/Main.lua·Tabs.lua, tests/chatsetup/run.py, work_log.md. Buttons·ScrollingMessages·스킨·패치·게임·설정·다른 제품 파일 수정 없음. Lua LF·Python CRLF 유지. 결정 대기 없음. 패치 재생성과 실제 게임 적용·잠금은 총괄 담당.


## R105 입력칸을 단축바 위로 분리

같은 세션·compaction 없음. input.md:1–10 전문, Main.lua:236–399(ApplyPreparedInterior/UpdateEditBox), 관련 시험 검색 및 prepared_bounds 문맥을 재독. Core/Overrides.lua:1–251 전문: 기존 Activate/Deactivate의 Show/Hide, KEEP_EDIT_BOX_VISIBLE 소비가 입력 표시를 맡으므로 그 흐름은 변경하지 않는다. 3규격 presets는 Python으로 appearance.upper의 x/y/width/height를 추출: fhd y=-802, qhd=-1118, uhd=-1724(데이터 전문 정독 아님).

| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| ChatSetup/Chattynator.lua | 입력 생성·규칙·피호출 | rootRect(appearance.upper) | 함께 고침 | upper.top-20px의 입력 하단 UI 좌표 제공 |
| Display/Main.lua | 소비·호출 | ApplyPreparedInterior, UpdateEditBox | 함께 고침 | 관리 public의 bottom 입력을 위쪽 별도 자리로 이동, 본문 하단7단위 공통 |
| tests/chatsetup/run.py | 잠근 시험·입력 | 실제 Main 메서드·3규격 | 함께 고침 | 활성/비활성 본문하단 불변, 입력 y와 폭, scale1 |
| Core/Overrides·Skins/DevilForever·ChatLayout·presets | 표시·입력 연계 | Overrides 전문, 기존 전문·데이터 추출 | 확인만 | 기존 입력 활성화·한영·폰트·잠금 보존 |
| 생성 patch | 사본 | 기존 지도 | 영향 없음(부모 처리) | A 수정 금지 |

선택: 기존 bottom 옵션은 보존하고 관리 창1에만 분리 앵커를 적용한다. 입력 하단=upper.top-20px, 좌우8/24단위 유지. 본문 wrapper bottom은 세 창 모두7단위이며 입력의 표시/높이가 바꾸지 않는다.

수정 후 정독: ChatSetup/Chattynator.lua:164–183, Main.lua:261–280, run.py:2051–2110(3규격 입력 시험) 및 prepared_bounds 변경 assertion. 입력 하단은 fhd782/qhd1098/uhd1704 물리px, 기존 body 하단7단위는 활성/비활성 및 창1–3 모두 동일. 입력은 기존 scale1·높이·font 적용을 거친 뒤 별도 BOTTOMLEFT/BOTTOMRIGHT로 옮겨진다. 입력 표시·초안·잠금은 바꾸지 않는다.
실행1: `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_prepared_bounds_input_handle_and_button_methods chattynator_input_floats_above_upper_without_shortening_public_body` → rc=1, cases=2 passed=1 failed=1. prepared_bounds는 PASS. 새 시험의 기대 입력 하단을 TOPLEFT의 음수 y 대신 양수로 적은 시험 부호 오류였다. 원 출력 sandbox Temp wf110-input-test-bc571yx1/chatsetup.txt.
실행2: 기대 y 부호 수정 후 `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_input_floats_above_upper_without_shortening_public_body` → rc=0; `PASS chattynator_input_floats_above_upper_without_shortening_public_body`; `lupa=2.8 cases=1 passed=1 failed=0`. 원 출력 sandbox Temp wf110-input-test-fix-8vxlcd6z/chatsetup.txt. 새 tempfile.mkdtemp 사용, 삭제 없음. 바뀐 시험만 실행했다.
지정3파일의 `git diff --check --` rc=0, 출력 없음. 기존 /dfchatfit·탭·hover·잠금·채널·수동 창 규칙은 수정하지 않았다. Lua LF·Python CRLF 유지. 변경 파일은 ChatSetup/Chattynator.lua, Display/Main.lua, tests/chatsetup/run.py와 이 기록뿐. 패치·게임·스폰·commit·삭제 없음. 실게임 위치·한영 입력 표시는 총괄 확인 대기, A의 결정 대기 없음.


## R105 최종 장식 간격

같은 세션·compaction 없음. input.md:1–11 전문(최종 간격 포함), ChatSetup/Chattynator.lua:121–133·164–184 및 run.py:2053–2109 재독. 총괄이 측정한 39장 알파 첫 행과 현장 장식 위치를 발주 입력으로 사용했으며 A가 재측정했다고 쓰지 않는다.

| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| ChatSetup GetChattynatorInputBottom | 규칙·입력 생성·호출 | rootRect upper 및 partSizes의 preset family 규칙 | 함께 고침 | fhd24/qhd48/uhd64px 간격으로 y778/1070/1660 |
| run.py 입력 분리 시험 | 잠근 시험·소비 | 3규격 UpdateEditBox 실제 메서드 시험 | 함께 고침 | 새 하단 목표로 기대값 변경 |
| Main ApplyPreparedInterior | 소비·피호출 | 앞선 전문과 이번 함수 계약 | 확인만 | 별도 입력 bottom 반환 계약 그대로 |
| run.py prepared_bounds의 offset117 검사 | 같은 값·잠근 시험 | 기계 검색과 앞선 정독 | 범위 확인 대기 | 이전 y1704를 잠근 간접 검사가 있어 부모에 단일 assertion 동반 갱신 보고 |
| presets·스킨·Overrides·ChatLayout | 입력·연계 | 이전 전문/데이터 추출 | 확인만 | 좌표 입력·IME·본문·잠금 불변 |
| 생성 patch | 사본 | 기존 지도 | 영향 없음(부모 처리) | A 수정 금지 |

총괄이 간접 prepared_bounds assertion 동반 변경을 허용하고 그 시험도 한번 실행하도록 추가 지시했다. uhd 시험의 창 top=-1821, 새 입력 하단=-1660이므로 상대 offset=161로 변경했다(종전117).
수정 후 정독: GetChattynatorInputBottom:174–182, 입력 시험의3규격 기대 하단 행 및 prepared_bounds의 BOTTOMLEFT offset assertion. partSizes와 같은 ^(%a+) family 추출, 간격 fhd24/qhd48/uhd64 적용. Lua LF·Python CRLF 보존.
실행1: `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_input_floats_above_upper_without_shortening_public_body` → rc=0; `PASS chattynator_input_floats_above_upper_without_shortening_public_body`; `lupa=2.8 cases=1 passed=1 failed=0`. 원 출력 sandbox Temp wf110-input-gap-test-b4bykdu1/chatsetup.txt.
실행2(추가 허용 연계 검사): `python -I Codex/results/handoffs/live-themes-36/110/run_selected.py chattynator_prepared_bounds_input_handle_and_button_methods` → rc=0; `PASS chattynator_prepared_bounds_input_handle_and_button_methods`; `lupa=2.8 cases=1 passed=1 failed=0`. 원 출력 sandbox Temp wf110-input-gap-linked-test-uj8u81xg/chatsetup.txt.
지정2파일의 git diff --check rc=0, 출력 없음. 매번 새 tempfile.mkdtemp 사용, 삭제 없음. 최종 변경은 GetChattynatorInputBottom·지정 입력 시험 기대3개·추가 허용 연계 assertion1개와 이 기록뿐. Main·패치·게임·다른 작업자 변경·commit·spawn 없음. 결정 대기 없음. 실게임 재검증은 총괄.
