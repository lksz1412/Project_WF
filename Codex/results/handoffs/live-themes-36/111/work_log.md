# 111 작업 A

상태: 발주·대상·연계 정독 후 구현 시작. 같은 세션, compaction 없음. 적용 규칙은 앞선 발주에서 읽은 D:/Projects/AGENTS.md 및 change-control/SKILL.md와 영향·범위·주석·runtime 4정책, flow_interruption/full_file_read_required/unit_loop이며 계속 적용한다. 이전 110은 이번 입력에 사용하지 않는다.

읽기: 111/brief.md 전문, 현재 36.2-rev2 계획·요청 대장·TRIAGE 전문. 자체 DetailsLayout/Layout.lua 전문, Core/Defaults/Grid2.lua 전문, Core/Presets/V2.lua 전문(출력 잘린 뒤 후반 재독), Party.lua 전문(끝부분 재독), 두 자체 애드온 toc 전문. Details class_instance_snap.lua:1–752, Grid2/GridLayout.lua:1–1193(구간 읽기, 잘린 구간 보완 진행); detailslayout/run.py:1–436; layoutv2/run.py:1–836(구간 읽기, 잘린 부분 재확인 진행). 자세한 실제 범위와 미완 읽기는 반환 전 정정한다.
Native 연동 메서드 범위: Details/core/windows.lua:247–287,413–516; frames/window_main.lua:7374–7434,8089–8112; class_instance.lua:239–267,1924–1950,2584–2645. 메서드 단위 정독이며 대형 native 파일 전문을 읽었다고 세지 않는다. 기존 시험은 이 실제 native 메서드를 발췌해 실행한다. Grid2 GetFramePosition은 PosX/Y를 frame effective scale로 나눈다. Details BaseFrameSnap은 RefreshGeometry를 호출하며 기존 saved snap을 끊지 않는다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| DetailsLayout/Layout.lua | 동일 규칙·생성·호출·피호출 | 전문 및 FirstSetup/Apply/restore/ready | 함께 고침 | 기존·현장 자리만1회 정렬, 1↔2 수직 snap 지원, 실제 title17/gap20 및 HIGH strata |
| Core/Defaults/Grid2.lua | 기존 배치·입력 적용 | 전문·현재 fragments 기록(총괄 확인) | 함께 고침 | 관리 기록 있고 이전기본/현장 위치인 창만1회 미세정렬, 수동 보호 |
| Core/Presets/V2.lua | 새 입력 생성 | 전문 및 Grid2 분기 | 함께 고침 | fresh 배율=.64 물리크기, 새 TOPRIGHT 자리; layoutRevision 불변 |
| Grid2/GridLayout.lua | 소비·피호출 | 전문/RestorePosition/GetFramePosition | 확인만 | 직접 수정 금지·좌표 단위 대조 |
| Details native windows/snap/strata | 소비·피호출 | 해당 실제 메서드 및 snap 파일 | 확인만 | 외부 addon 변경 금지, BaseFrameSnap/SetFrameStrata 사용 |
| Core/Party.lua | 동일 위치 안내·호출 | 전문 및 총괄 추가 범위 | 안내 문구만 함께 고침 | 퀘스트 왼쪽 안내를 미터기 왼쪽으로 정정 |
| detailslayout/run.py·layoutv2/run.py·firststart/run.py | 잠근 시험·소비 | 제품 실행 시험 및 위치 단언 검색 | 관련 부분 함께 고침 | 기존 보호 검사 유지, 새 위치·scale·snap·실패·수동·조건부 겹침 측정 |
| presets fhd/qhd/uhd | 원본 입력 | Python 대상 Grid2/패널·단축바 데이터 추출 | 확인만 | 생성 데이터 읽기 전용 |
| 생성 패치·설정·이미지 | 사본·원천 | 발주 | 영향 없음 | 변경 금지 |

구현 선택: 4K 목표 그대로, qhd는 Details body1(2351,976,209,126)/2(2351,830,209,126), Gridright2343 top813. fhd body1(1559,696,361,92)/2(1559,583,361,93), Gridright1551 top566. 기존 셀의 .64 물리크기로 5행 높이에 약1px 이내 정렬하며 하단은 단축바 위. 필요 겹침은 실제 맵으로 측정해 보고하고 타 애드온은 움직이지 않는다.


## 최종 구현·연계 판정

추가 지시 반영: fhd/qhd는 우하단을 유지하고 미터 폭을 각각202/269px로 줄였다. 앞선87/534 상단 배치 탐색은 채택하지 않았다. 최종 Details 본문은 fhd 1={1718,696,202,92},2={1718,583,202,93}; qhd1={2291,976,269,126},2={2291,830,269,126}; uhd1={3437,1504,403,200},2={3437,1283,403,201}. Grid2 right/top는1710/566,2283/813,3429/1266. 전체창과 미터 사이8px, 상단동일, 아래끝 오차 fhd.56/qhd.36/uhd.24px. title 실제17px, 연결간격20px이므로3px 양수 간격이다. 기존 check_stack의 `<`는 유지했다.

Details는 created=2 stack=1이고 예전 지정 자리 또는 발주에 적힌 현재4K 자리인 두 창만 한번 정렬한다. 1[4]=2↔2[2]=1 수직 snap 또는 독립 두 창만 허용하고 다른 방향/창 연결은 거부한다. 기존 연결을 지우지 않고 공개 BaseFrameSnap 메서드로 정합한다. 기존 현재 창 정렬은 applyText를 부르지 않아 글자/색/모드를 보존한다. native SetFrameStrata(HIGH)를 사용하며 본문/제목은 일반 UI 앞, DIALOG 설정창 아래다. 실패 시 위치·배율·strata 복원. 아직 준비되지 않은 창·pixel·height는 aligned를 쓰지 않고 기존 재시도로 남긴다.

Grid2는 원본 데이터 대신 V2의 Grid2Layout fragment만 바꿨고 layoutV2Revision=11은 유지했다. 새 프로필의 물리 셀·간격 크기는 기존의.64이며 기존 셀/서체 값은 바꾸지 않는다. 기존 프로필은 실제 Grid2Layout fragment 적용 기록과 현재 profileKeys를 확인하고 이전 기본점 또는 현재4K(-412,-1265px)에서만 한번 이동한다. FrameDisplay=Raid와 layouts.party=By Group을 그대로 유지한다. 이후 수동 위치 및 외부 프로필은 덮지 않는다. ADDON_LOADED에서는 Grid2Layout.frame/db.profile 미초기화 시 live RestorePosition을 부르지 않으며 저장 좌표를 다음 native 초기화가 읽는다. 월드 진입과 전투 종료도 같은 한번 판정을 따른다.

변경된 잠근 시험의 근거: R99가 퀘스트 뒤 가림을 허용했으므로 퀘스트 사각형은 충돌 금지 대상에서 제외했다. 과거 퀘스트 왼쪽 좌표 단언은 미터기 왼쪽 목표로 교체했다. qhd 미터 폭269는 단축바와 x 범위가 겹치지만 y가16px 떨어지므로 `right of upper` 대신 실제2차원 no-overlap을 검사한다. Grid2의40인·5인 사각형은 ScaleSize/UI 배율.64를 반영해 계산했다. 새 위치의 조건부 겹침은 임의 무시하지 않고 실제 map으로 측정한 목록과 정확히 같은지 잠갔다.

### 조건부 겹침(실제 제품 좌표 모델, 게임 관측 아님)

`111/geometry.json`에 매 규격의 raid/party/Details 사각형과 겹치는 각 대상의 실제 좌표를 저장했다. fhd40인 창={1354.16,566,355.84,221.44}, qhd={1819.64,813,463.36,288.64}, uhd={2726.28,1266,702.72,437.76}. 일반 플레이어·대상 본문·단축바·토템/펫 버튼은 겹침0이다. 대상의 소환수와 하위 두 대상이 있을 때는 그 유닛/오라와 겹친다. 해당 소환수 몸체는 fhd{1373,609,178,56},qhd{1816,885,236,74},uhd{2698,1402,356,112}; 하위 둘은 각각 fhd y673/x1373·1467,size84×23; qhd y967/x1816·1939,size113×30; uhd y1522/x2698·2881,size173×45. 타 애드온은 이동하지 않았다. 40인 정확 겹침 수7/7/8(오라의 alone/avoided-shown 시험 표현 중복 포함), 5인은0/0/1. uhd의 나머지1개는 오른쪽 장식의 경계 상자{3348,1548,256,256}이며 실제 불투명 픽셀 겹침으로 단정하지 않는다.

### 정독 범위 보완

자체 제품 원본: DetailsLayout/Layout.lua:1–339(현재386행, 변경 단위 재독), Defaults/Grid2.lua:1–208 및 새209–257, V2.lua 원본전문/현재1–236, Party.lua:1–427. 현재 정의와 위치 명령·분기·입력 생성·실패 복원 문맥을 읽었다. tests/detailslayout/run.py:1–436 및 새변경 단위(현재497행), layoutv2/run.py 원본1–836(현재823행, 구간출력과 잘린 부분 재읽기로 보완), firststart/run.py:1–1095(1–120,121–380,381–760,701–770 보완,761–930,931–1095) 전문. Core harness는 이번 판단에 필요한 상단 API 및 Session.boot/load_addon:171–221를 확인했으며 대형 harness 전문 읽기로 세지 않는다. 실행기의 독립 기존 검증은 재작성하지 않았다.
Native GridLayout.lua:1–1193 전독을 마쳤고890–1040을 추가 재독했다. Details class_instance_snap.lua:1–752 전독; 대형 windows/window_main/class_instance 파일은 앞서 명시한 해당 메서드 단위 정독이다. 본체로 쓰는 근거 메서드는 실제 Lua를 시험에서 불러 실행했다. 최초 업무규칙은 앞선 읽기 상태 그대로이며 원본 경로·범위는 위머리와 앞선 발주 기록에 명시한 그대로다.
111/check_geometry.py:1–59, check_remaining.py:1–51 전문 및 geometry.json은 DB형 측정 자료로 key/사각형/대상 항목을 Python으로 확인했다.

## 실행 명령·판정

모든 cwd는 D:/Projects/Project_WF/_local_only/hud35, 매 실행 tempfile.mkdtemp의 새 폴더 사용, 삭제 없음. 원 출력은 아래 sandbox Temp 폴더의 파일에만 두며 판정 근거는 이 판정 줄이다.

1. `python -I Collection/tests/detailslayout/run.py` 최초 수정 실행 rc=0. PASS first setup21 cases / actual slash-native6 preset-factor pairs /28 refusal cases. 원 출력 wf111-details-test-wb47s7om/details.txt.
2. 같은 실행기에 새 현재 .64/snap/수동/실패 사례 추가 후 rc=0. 추가 `PASS current .64 managed alignment ... (5 cases)`와 기존21/6/28 모두 PASS. 원 출력 wf111-flow-test-y6m8tqjf/details.txt. 이때 `python -I 111/check_geometry.py` 탐색 실행 rc=0,3규격 조건부 겹침 확인. 중간 탐색 결과는 최종 합격 대신 쓰지 않는다.
3. `python -I Collection/tests/layoutv2/run.py` 초기 rc=1: 테스트 등록 시 GetPhysicalScreenSize 미정의. 테스트에서 실제 게임과 같이 등록 전 screen API를 제공했고 제품도 nil시 해당 프리셋 폭을 쓰도록 했다. 원 출력 wf111-layout-test-d045l6di/layout.txt.
4. 같은 layoutv2 실행 두 중간 실패: 비표준3862폭의 새 절대위치 단언 갱신 누락, qhd 폭 변경 뒤 옛 x-only 간섭 단언. 변경된 실제 계약대로 수정했다. wf111-layout-flow-test-i4qj0h4r/layout.txt 및 wf111-grid-lifecycle-t3tc9ixm/layout.txt. check_geometry의 초기 KeyError profileKeys는 Core 프레임 대체 환경에서 native AceDB profileKeys 생성이 빠진 시험 입력이 원인. 실제 순서대로 selfFill을 추가했다.
5. 최종 `python -I Collection/tests/layoutv2/run.py`: rc=0. 출력 마지막 `PASS uhd layout catch-up ... once per revision; fresh install and foreign profile -> nothing`까지 모든 기존 실행 구간 완료. 원 출력 wf111-grid-flow-fix-u2p7q5ni/layout.txt. 최초·base/v2·3규격/3862·3배율·실제 native 소비·광범위 revision 불변 검사 통과.
6. `python -I Codex/results/handoffs/live-themes-36/111/check_geometry.py`: rc=0; 3규격 geometry PASS3, lifecycle PASS3, 마지막 `PASS 111 geometry and Grid2 lifecycle`. 기존 위치/현재4K/첫등록/두번째 수동/표시조건 보존, 초기 native frame 미준비 안전 확인. 원 출력 wf111-grid-flow-fix-u2p7q5ni/grid.txt.
7. `python -I Codex/results/handoffs/live-themes-36/111/check_remaining.py`: rc=0. `PASS Grid2 combat defer, foreign receipt protection, actual native RestorePosition/GetFramePosition .64`; 관련 firststart 사례3개 PASS, 마지막 `PASS firststart selected=3`. 원 출력 wf111-remaining-test-0zqv7iqo/remaining.txt. 기존 firststart 전체 반복은 하지 않았다.
8. `python -I -` stdin에서 runpy로 detailslayout/run.py 로드 후 `check_current_alignment()`만 실행: rc=0; `PASS pixel/height readiness keeps alignment retryable (2 cases)` 및 기존 현재 .64 5사례 PASS. pixel/height guard 수정에 연결된 범위만 실행. 원 출력 wf111-details-readiness-4b_j9e90/details-current.txt.
9. 기본 `git diff --check --`는 기존 CRLF 파일의 추가행 CR을 trailing whitespace로 판정해 rc=1. 줄바꿈을 보존하고 `git -c core.whitespace=cr-at-eol diff --check --` 뒤 지정7제품/시험 파일 실행: rc=0, 출력 없음. Grid2.lua 및 Python3시험 CRLF, 다른 자체 Lua LF 원래 꼴 유지.

### 실제 미확인 범위와 반환 상태

클라이언트 실제 보호 프레임·입력 이벤트·렌더/가림·5/40인 전투 및 캐릭터 소환수 동시 표시는 미검증이다. Details native BaseFrameSnap 진입은 실행했으며 그 아래 snap framework의 실제 게임 앵커 전파는 프레임 대체 객체 한계라 실게임 확인이 필요하다. saved reciprocal snap 보존·native 위치/scale·실제 SetFrameStrata 메서드·실패 복원은 실행 확인했다. 원본39장/이미지/설정/게임/외부 애드온/패치 수정 없음. 스폰·커밋·삭제 없음. 다른 작업자 변경을 되돌리지 않았다.
제품 변경4개: DevilForever_DetailsLayout/Layout.lua, Core Defaults/Grid2.lua, Presets/V2.lua, Party.lua(안내 문구만). 시험3개: detailslayout/run.py, layoutv2/run.py, firststart/run.py. 111 아래 work_log/check_geometry/check_remaining/geometry.json 추가. 남은 사용자 결정 없음. 총괄의 설치·실게임 대조와 독립 검수 대기.
