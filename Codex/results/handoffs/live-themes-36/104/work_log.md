# Step 104 작업 기록
변경 목록: 얼라이언스 공통 가로 프레임과 외측 곡면을 기존 픽셀로 컴파일, 세 규격 PNG 및 Whole TGA 재포장. 뒤이어 시험 오라의 실제 배치 높이 수정. 확정 원본 불변, 게임 쓰기 없음. 복원 기준 4ddb4aba. 기존 다른 작업자의 계획·대장 수정 보존.

## 수정 전 영향 지도
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| 35/alliance 3 PNG, 98/geometry.json | 입력 생성부·같은 좌표 | 98 변환기와 100 export-layout 전문, geometry 실데이터 | 확인만 | 확정 원본·좌표·알파 보존 |
| Appearance.lua / Composition.lua | 출력 소비·호출 양쪽 | 전문, Whole 검색 | 확인만 | 기존 Whole 선택·서명·배치 계약 유지 |
| WholeFrames.lua alliance 3 entry | 파싱 입력·같은 값 | 실제 데이터 추출 | 확인만 | 좌표·조각 크기·count·signature 고정 |
| live-themes-36/alliance/{preset}/hud.png 및 Themes/alliance/Whole | 생성 사본 | 기존 패키지 조각 대조 | 함께 고침 | 동일 컴파일 결과 |
| 104/compile-alliance.ps1 | 새 실행·호출 | PowerShell→C#→System.Drawing 및 TGA 쓰기 | 함께 고침 | 원본 한 장을 기준으로 공유 프레임 컴파일 |
| 기존 그림 시험 | 잠근 시험 | 100/export-layout 및 98/convert-base 전문 | 확인만 | 버튼 구멍·채팅 알파·PNG 왕복·재조립 검사 유지 |
| 다른 테마·기존 기록·README | 같은 용어·사본 | alliance/Whole, wholeSignature 검색 | 영향 없음 | 지정 범위 밖·역사 기록 |

## 정독
brief.md 전문, 계획 36 본문 1~137, 36.1 세부계획 전문, 요청 대장·TRIAGE·field 전문. 입력 그림 3장과 edge-before/base 배치 확인(텍스트 추출 없음). Appearance.lua 1~195, Composition.lua 1~326/327~616/617~895, 98/convert-base.ps1 1~73, 100/export-layout.ps1 1~137, 103/convert.ps1 전문(참고만). geometry.json 세 규격 실제값. D:/Projects/AGENTS.md 전문 및 사용자가 전달한 활성 지침. 발주 지정 흐름 정책, change-control SKILL과 4개 정책, unit_loop, full_file_read_required 전문. 첫 묶음 출력이 잘린 부분은 개별 호출로 다시 읽었다. 금지어 파일 전문.

## 공통 프레임 실행
명령: pwsh -NoProfile -File Codex/results/handoffs/live-themes-36/104/compile-alliance.ps1 -RunDirectory <python tempfile.mkdtemp 새 경로>
원 출력: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{0346c569-59d5-48a3-80f1-3f326737bdcb}\Temp\hud104-eqe_yvki/output.txt
PASS fhd changed=30692 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0
PASS qhd changed=50352 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0
PASS uhd changed=103767 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0
PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0
PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0
PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0
PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3
장식: 원본 UhdArt/NativeArt 배치와 같은 alpha mask를 재생성해 해당 원본 픽셀 보존. 외측 원 내부는 원본 x,y 그대로 유지. 34조각은 git 4ddb4aba 템플릿 헤더·행방향·footer 보존. 원본 PNG와 WholeFrames 불변. 확대 그림 직접 확인; 최종 시각 판정은 독립 검수·총괄 현장 몫.

외측 보정 실행: 같은 명령. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{0d78ed4f-f03c-42b1-80fc-1d8ab304e492}\Temp\hud104-lbamlnk6/output.txt. 방사 금속과 cy 원본 세로선을 y에 따른 cubic 보간, 외곽 radius 밖 alpha0, 내부 원본 보존. 판정: PASS fhd changed=30692 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0; PASS qhd changed=50352 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0; PASS uhd changed=103764 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0; PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0; PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0; PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0; PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3

외측 half ellipse(start~cy) 1px coverage 적용. 내부 방사 profile·원본 세로 보간 유지. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{7c7d7e5e-d3db-46c9-8720-5c0b13bfbcfa}\Temp\hud104-88_eggim/output.txt. PASS fhd changed=30692 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0; PASS qhd changed=50352 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0; PASS uhd changed=103764 protectedDiff=0 openingAlphaPixels=0 PNGroundtrip=0; PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0; PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0; PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0; PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3

## 오라 수정 전 영향 지도
변경 목록: 시험 모드의 readable 아이콘 배치 함수가 산출한 실제 높이를 외측 그룹 offset에 사용. 일반·전투 경로 유지. 없는 대상의 시험 미리보기 친화도는 샘플 생성 경로와 동일.
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Aura/Layout.lua | 호출·반환·같은 규칙 | 전문 1~555 | 함께 고침 | layout_auras의 표시 높이 반환, 시험 두 그룹 순서 배치 |
| Aura/Update.lua | 입력 생성부·호출 | 전문 1~423/424~835/836~1223 | 확인만 | 무기·정렬·시험 채움 후 실제 controls 목록 제공, 해제 때 Delete |
| Aura/Forever.lua | 소비·이웃 경로 | 전문 1~320/321~630 | 확인만 | force_show는 native 사용하지 않음, 전투 native anchor 유지 |
| tests/pitbull4runtime/run.py | 잠근 시험·같은 값 | 기존 전문 1~1438 (1~360/361~690/691~810/811~1140/1141~끝), 새 시험 53행 | 함께 고침 | 실제 Update→Layout 시험 채움·무기·해제 재현 추가 |
| Collection/patches/PitBull4.patch | 생성 사본 | tools/patches.py 전문 | 함께 고침 | upstream 대비 변경 재생성·적용 검증 |
| field.md 계정 저장값 | 입력·같은 수치 | 전문, 512/64/40/2/8 | 확인만 | 현장 재현 입력 |
| 프리셋 dfAuraGeometry | 입력 생성부 | 프로젝트 전체 키 검색 | 확인만 | 기존 by_reaction 규칙 유지 |
| 다른 호출부 | 호출측 | LayoutAuras/GetManagedLayoutDB 전수 검색 | 확인만 | 함수 공개 계약 불변 |
| 기록·README | 이웃 기록 | field·계획 전문 | 영향 없음 | 기존 사실 보존 |

오라 이전 재현: python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{04e1f845-6dd5-45a6-b41b-67199cf4e126}\Temp\aura104-before-g2_h9qsl/before.py (실제 Update·Forever와 git 4ddb4aba Layout). 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{04e1f845-6dd5-45a6-b41b-67199cf4e126}\Temp\aura104-before-g2_h9qsl/output.txt. REPRODUCED baseline: outer sample group follows actual visible first-group height: expected 2, got -38

패치 생성 시도: python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{04e1f845-6dd5-45a6-b41b-67199cf4e126}\Temp\patch104-wlnymlmv/patch.py. 판정 FAIL — Git diff.exe 시작 rc=3221225794(0xC0000142), stderr 빈 값. 원 출력은 해당 실행 폴더 output.txt. master가 같은 명령의 권한 검토·패치 생성·검증을 인수했고 추가 시도 없음.


## 오라 최종 판정
명령: python Collection/tests/pitbull4runtime/run.py
원 출력: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{dc7fdae8-424d-41f8-b83a-3fe19679491e}\Temp\aura104-2kx0w_r1/output.txt
판정: lupa=2.8 cases=28 passed=28 failed=0. Aura preview actual control bounds scenarios=3, overlap_pixels=0, sample_residue=0. 원본 4ddb4aba Layout로 동일 실제 입력은 gap=-38px 재현; 수정은 gap=2px.
Layout.lua만 제품 변경. Update.lua·Forever.lua 무수정, sample controls로부터 layout_auras 반환 높이를 사용한다. 전투 중 native 컨테이너 조회 추가 없음. 시험 종료 시 실제 무기 1개만 남고 샘플0 확인.
추가 읽은 근거: Aura.lua 1~151, V2.lua 1~231, tests/pitbull4runtime/run.py 전체 및 새 시험 블록, tools/patches.py 1~336. 호출·입력·시험 정독 뒤 최소 변경. 실제 게임·전투는 미검증이며 master 담당.
남은 결정 대기: 없음. 패치 생성·검증은 master 인수, 독립 검수·게임 설치는 이후 절차. commit·삭제·게임 조작 없음.

공백 확인: git -c core.whitespace=cr-at-eol diff --check -- Collection/AddOns/PitBull4/Modules/Aura/Layout.lua Collection/tests/pitbull4runtime/run.py → rc0. 기존 CRLF 유지. 기본 diff --check는 CR을 공백으로 보고했으며 제품·패치의 줄바꿈을 임의 변환하지 않았다. 패치 파일은 master가 작업 중이므로 수정하지 않음.

## R71~74 직각·두 금선 수정 · 재개
새 발주 square-brief.md 1~6, 기존 brief.md 1~8, 현재 compile-alliance.ps1 1~92, work_log.md 1~66, audit-initial.md 1~9 전문 재독. 최신 계획 1~137·36.1 세부계획 1~9·요청 대장 1~20·TRIAGE 1~4 전문. rail-left36/right36 전체 배치 확인(글자 추출 없음). geometry 세 규격 실제값 재확인. 활성 Codex AGENTS·D:/Projects AGENTS 및 발주 지정 change-control SKILL·4정책·흐름·unit_loop·전문 정독 정책 재독(잘린 구간 개별 재독). 새 실행 폴더에 현재 스크립트 사본 보존 후 시작.
변경 목록: 곡선·알파 마스크 제거, 두 외측 기둥 직각, 공통 금속 명암 보간, 바 하단 금선 복구·세로 금선과 연결, 전폭 채팅 금선 유지.
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| compile Compile·본문 호출 | 같은 값·호출 양쪽·잠근 검사 | 현재 전문·gold/curve/coverage 검색 | 함께 고침 | 직각·두 선으로 교체, 실제 좌표 검사 |
| 35/alliance PNG·geometry·장식 mask 입력 | 입력 생성·같은 수치 | 원본 픽셀 추출·기존 mask 코드 전문 | 확인만 | 장식·구멍·채팅 본문 보존 |
| live-themes-36/alliance 3규격 PNG·Whole 34조각 | 생성 사본 | 기존 출력·WholeFrames 실제 배치 | 함께 고침 | 같은 Compile 출력 재조립 |
| WholeFrames·Composition·Appearance | 파싱·소비 | 앞 104 영향 지도 및 현재 포장 호출 | 확인만 | 메타데이터·소비 계약 불변 |
| 오라·시험·patch·다른 테마·기존 기록 | 이웃·기록 | 현재 git 상태와 발주 경계 | 영향 없음 | 이번 수정 제외, 재시험하지 않음 |

## R71~74 실행·자체 확인
명령: pwsh -NoProfile -File Codex/results/handoffs/live-themes-36/104/compile-alliance.ps1 -RunDirectory C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{8748e588-0580-4e49-8ab6-66a83558a69d}\Temp\square104-cj4ljpx6
원 출력: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{8748e588-0580-4e49-8ab6-66a83558a69d}\Temp\square104-cj4ljpx6/output.txt (휘발 경로; 후속 호출에서 소멸 확인). 좌표 확인 출력은 아래 판정 줄에 보존.

PASS fhd barGold=117 chatGold=128 postGoldX=57 RGB=195,150,82 bothLinesAndPost=equal
PASS qhd barGold=135 chatGold=150 postGoldX=232 RGB=199,153,84 bothLinesAndPost=equal
PASS uhd barGold=193 chatGold=212 postGoldX=437 RGB=187,142,75 bothLinesAndPost=equal
MEASURE uhd x500 y203RGB=92,89,87 y204RGB=89,88,86
좌표 확인 명령: PowerShell System.Drawing.GetPixel로 원본 post 중간 높이와 출력 두 가로 금선·세로 연장선을 대조. 첫 확인은 PowerShell 나눗셈의 소수로 QHD 금선 행149를 읽어 FAIL, C#과 같은 floor나눗셈으로 행150을 읽어 통과. 제품 변경 없이 검사 좌표만 교정.
원본 장식차이0·구멍침범0·지정 마스크밖차이0·직각외측 alpha오류0, 세 규격 PNG 왕복·TGA 재조립 통과. grain의 행 평균을 보간해 y204 급격한 밝기변화 제거. 원본 장식 마스크 보존, y>=top의 x>=border~width-border 채팅 본문 불변. 바깥 기둥 첫2*border행은 같은x 아래 곧은 행으로 교체. 세 규격 확대 확인, 최종 UHD 금색 조정 재확인. 두 선과 세로 연장은 원본 세로 중간높이 색상으로 통일.
오라·patch·공유 작업자 파일 무수정. LIVE·설치·게임 조작·삭제·commit 없음. 독립 전체 검수 대기, 결정 대기 없음.

최종 컴파일 관측 판정 보존: rc0. fhd changed=30713, qhd changed=50509, uhd changed=103746. 세 규격 모두 protectedDiff=0 openingAlphaPixels=0 artDiff=0 cornerAlphaErrors=0 PNGroundtrip=0. fhd16/qhd6/uhd12 조각 reassemblyRGBA=0 gaps=0 overlaps=0. originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3. 영구 위치에 둔 실행 포인터는 staging 대상 아님. 최종 compile-alliance.ps1 전문 재확인(1~97), 여분 끝 공백 제거. 이전 audit-initial은 이전 사양 검수 중단 기록으로 보존.

R75 수정 실행: pwsh -NoProfile -File 104/compile-alliance.ps1 -RunDirectory C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{0019f45f-6bd3-41f3-adb9-2a3a7f8042a9}\Temp\material104-v3u2los1. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{0019f45f-6bd3-41f3-adb9-2a3a7f8042a9}\Temp\material104-v3u2los1/output.txt. PASS fhd changed=30722 protectedDiff=0 openingAlphaPixels=0 artDiff=0 cornerAlphaErrors=0 barGoldY=117 chatGoldY=127 postGoldX=57 PNGroundtrip=0; MATERIAL fhd y=117 Rmean=186.11 sd=4.34 Gmean=140.77 sd=4.61 Bmean=76.58 sd=3.50; MATERIAL fhd y=118 Rmean=86.10 sd=3.33 Gmean=64.23 sd=2.83 Bmean=35.54 sd=2.51; MATERIAL fhd y=127 Rmean=186.10 sd=4.34 Gmean=140.76 sd=4.62 Bmean=76.59 sd=3.50; MATERIAL fhd y=128 Rmean=57.53 sd=4.43 Gmean=37.90 sd=3.34 Bmean=16.30 sd=2.26; MATERIAL fhd y=126 Rmean=86.11 sd=3.34 Gmean=64.24 sd=2.83 Bmean=35.55 sd=2.52; MATERIAL fhd y=127 Rmean=186.10 sd=4.34 Gmean=140.76 sd=4.62 Bmean=76.59 sd=3.50; POST fhd x=51 Rprevious=50 Rrail=53; POST fhd x=52 Rprevious=51 Rrail=53; PASS qhd changed=50648 protectedDiff=0 openingAlphaPixels=0 artDiff=0 cornerAlphaErrors=0 barGoldY=135 chatGoldY=149 postGoldX=232 PNGroundtrip=0; MATERIAL qhd y=135 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.47 Bmean=84.44 sd=3.68; MATERIAL qhd y=136 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.71 Bmean=47.34 sd=3.43; MATERIAL qhd y=149 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.46 Bmean=84.44 sd=3.68; MATERIAL qhd y=150 Rmean=86.25 sd=4.96 Gmean=58.19 sd=3.94 Bmean=25.59 sd=2.18; MATERIAL qhd y=144 Rmean=70.05 sd=3.44 Gmean=70.17 sd=3.41 Bmean=70.11 sd=3.44; MATERIAL qhd y=145 Rmean=29.94 sd=2.86 Gmean=29.41 sd=3.75 Bmean=28.86 sd=4.95; POST qhd x=222 Rprevious=58 Rrail=62; POST qhd x=223 Rprevious=60 Rrail=60; PASS uhd changed=104319 protectedDiff=0 openingAlphaPixels=0 artDiff=0 cornerAlphaErrors=0 barGoldY=193 chatGoldY=212 postGoldX=437 PNGroundtrip=0; MATERIAL uhd y=193 Rmean=182.29 sd=4.95 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=194 Rmean=193.78 sd=4.97 Gmean=149.62 sd=5.02 Bmean=85.01 sd=4.27; MATERIAL uhd y=212 Rmean=193.77 sd=4.97 Gmean=149.62 sd=5.01 Bmean=85.01 sd=4.27; MATERIAL uhd y=213 Rmean=182.28 sd=4.96 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=200 Rmean=30.09 sd=2.89 Gmean=29.90 sd=2.91 Bmean=29.80 sd=2.65; MATERIAL uhd y=201 Rmean=64.85 sd=3.50 Gmean=64.74 sd=3.56 Bmean=64.89 sd=3.53; POST uhd x=421 Rprevious=51 Rrail=49; POST uhd x=422 Rprevious=50 Rrail=47; PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0; PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0; PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0; PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3

## R75 두 중간 결함 일괄 수정
재독: material-brief.md 1~10, audit-square.md 1~16, square-brief.md·brief.md·audit-initial.md·field.md 전문, 수정 전 compile 1~97, 자기 work_log 기존 전부, 최신 계획 1~137·세부계획 1~10·대장 1~20·TRIAGE 전문. geometry 세 규격 실데이터 재독, gold-left/right 이미지 전체 배치 확인(텍스트 추출 없음). 활성 Codex AGENTS와 D:/Projects AGENTS, 지정 change-control SKILL·4정책·흐름·unit_loop·전문정독 정책 전문 재독; 잘린 구간은 따로 읽음. 이전 스크립트는 새 Python tempfile.mkdtemp 폴더의 before.ps1로 보존. 기존 마스크·34조각 포장 helper와 호출부까지 최종 전문 재확인.
앞선 지적 두 곳 모두 실제 결함으로 재판정: 기둥 범위가 실제 시작보다 좁았고, 한 픽셀 반복이 금테 질감을 잃게 했다. 같은 평균값을 덧붙이는 방식 대신 공유 재질 함수와 실제 금테 띠 복사로 교체했다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Compile·검사·본문 호출 | 같은 수치·호출 양쪽·잠근 검사 | 전문 및 postGold/edge/metalTop/grain/allow 검색 | 함께 고침 | 실제 은색 기둥 시작417/218/47 포함, 같은 금속장 적용 |
| 35 PNG·geometry·장식 mask | 입력 생성·같은 수치 | 원본 상단 띠·기둥 픽셀 확인, mask helper 전문 | 확인만 | 원본과 보호영역 불변 |
| Appearance·Composition·WholeFrames | 파싱·소비 | 기존 지도·현재 포장 호출 계약 | 확인만 | 메타데이터 유지 |
| 36/alliance 3 PNG·edge·Whole | 생성 사본 | 원배율·3배 확대·조립 검사 | 함께 고침 | 단일 출력 |
| 오라·설정·다른 테마·기록 | 이웃·기록 | 발주·기존 영향 지도 | 영향 없음 | 범위 밖, 재시험·수정 안 함 |

금테 실제 입력: UHD 원본 y98~107 전부를 바 하단 y191~200에 복사, 밝은 중심 y193/194. 채팅은 반대 경사의 같은 원본 전체띠를 y206~215에 복사해 밝은 중심 y212/213. 가로 방향은 원본 x445~3394의 실제 결을 유지하며 좌우 직각에서 세로 단면과 사선 맞댐. QHD 원본 y69~75, FHD y60~65도 같은 원리. 단색 반복 없음.
은색은 원본 상단 금속의 실제 8행 grain을 사용하고 매 행 RGB 표준편차를 3.5로 맞춰 y201 같은 중간 질감 경계를 없앴다. 평균 명암은 전폭에 같은 연속 함수이며 기둥 전체 폭의 아래 2*border 구간이 바로 그 금속장으로 스며든다. 장식 mask와 원본 alpha0 제외. x421/422 y187→188 R=51→49 / 50→47, QHD x222/223=58→62 / 60→60, FHD x51/52=50→53 / 51→53.
기계 판정: 실행 rc0. 3규격 protectedDiff=0, openingAlphaPixels=0, artDiff=0, cornerAlphaErrors=0, PNGroundtrip=0. fhd16/qhd6/uhd12 조각 reassemblyRGBA=0 gaps=0 overlaps=0. 원본 PNG 및 WholeFrames 불변. 원배율 UHD 전체와 FHD/QHD/UHD 3배 확대에서 재질·기둥·두 금테를 직접 확인했다. 출력 위치를 먼저 master에 알린 뒤 기록했다.
명령과 RGB 평균·표준편차 판정 줄은 바로 앞 R75 실행 줄에 보존. y200은 이제 금테의 원래 홈 마지막 행이라 그 다음 은색 y201과 밝기가 다른 것이 정상이며, 이전 은색 내부의 질감 이음과 구분한다. 오라·patch·LIVE·게임 접근·삭제·커밋 없음. 최종 독립 검수 대기, 결정 대기 없음.

R75 alpha·금테방향·miter 추가 수정 실행: pwsh -NoProfile -File 104/compile-alliance.ps1 -RunDirectory C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{cd747e54-27f6-4c69-bf7d-943f2d38945e}\Temp\material104-fix-9kyghvnf. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{cd747e54-27f6-4c69-bf7d-943f2d38945e}\Temp\material104-fix-9kyghvnf/output.txt. PASS fhd changed=30723 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=117 chatGoldY=127 postGoldX=57 PNGroundtrip=0; MATERIAL fhd y=117 Rmean=86.10 sd=3.33 Gmean=64.23 sd=2.83 Bmean=35.54 sd=2.51; MATERIAL fhd y=118 Rmean=186.11 sd=4.34 Gmean=140.77 sd=4.61 Bmean=76.58 sd=3.50; MATERIAL fhd y=127 Rmean=186.10 sd=4.34 Gmean=140.76 sd=4.62 Bmean=76.59 sd=3.50; MATERIAL fhd y=128 Rmean=86.11 sd=3.34 Gmean=64.24 sd=2.83 Bmean=35.55 sd=2.52; MATERIAL fhd y=121 Rmean=64.37 sd=3.57 Gmean=64.37 sd=3.60 Bmean=64.27 sd=3.58; MATERIAL fhd y=122 Rmean=66.85 sd=3.52 Gmean=66.81 sd=3.58 Bmean=66.82 sd=3.59; POST fhd x=51 Rprevious=51 Rrail=50; POST fhd x=52 Rprevious=51 Rrail=51; PASS qhd changed=50591 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=135 chatGoldY=149 postGoldX=232 PNGroundtrip=0; MATERIAL qhd y=135 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.71 Bmean=47.34 sd=3.43; MATERIAL qhd y=136 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.47 Bmean=84.44 sd=3.68; MATERIAL qhd y=149 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.46 Bmean=84.44 sd=3.68; MATERIAL qhd y=150 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.70 Bmean=47.35 sd=3.43; MATERIAL qhd y=139 Rmean=60.50 sd=3.46 Gmean=60.49 sd=3.48 Bmean=60.58 sd=3.39; MATERIAL qhd y=140 Rmean=62.41 sd=3.36 Gmean=62.26 sd=3.43 Bmean=62.38 sd=3.40; POST qhd x=222 Rprevious=55 Rrail=60; POST qhd x=223 Rprevious=55 Rrail=60; PASS uhd changed=104254 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=193 chatGoldY=212 postGoldX=437 PNGroundtrip=0; MATERIAL uhd y=193 Rmean=193.78 sd=4.97 Gmean=149.62 sd=5.02 Bmean=85.01 sd=4.27; MATERIAL uhd y=194 Rmean=182.29 sd=4.95 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=212 Rmean=182.28 sd=4.96 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=213 Rmean=193.77 sd=4.97 Gmean=149.62 sd=5.01 Bmean=85.01 sd=4.27; MATERIAL uhd y=197 Rmean=59.45 sd=3.50 Gmean=59.38 sd=3.59 Bmean=59.39 sd=3.50; MATERIAL uhd y=198 Rmean=60.74 sd=3.49 Gmean=60.73 sd=3.58 Bmean=60.72 sd=3.52; POST uhd x=421 Rprevious=52 Rrail=48; POST uhd x=422 Rprevious=52 Rrail=50; PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0; PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0; PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0; PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3

## R75 추가 발주 3항목 검증
실행 후 위 발견으로 이전 R75 판정은 최종판이 아님. 현재 코드는 중앙 row<0에서 세로부를 읽지 않고, 원본 상단 금테의 불투명 안쪽 홈을 반대방향으로 배치했다. 바 하단은 홈이 버튼 쪽, 채팅 상단은 홈이 본문 쪽이다. 두 금테의 바깥쪽 3행 반복 홈을 원본 금속장과 보간해 전폭 검은 띠를 제거했다. 실제 세로 소스는 bar[1] 모서리가 아닌 기둥 중간 높이, miter는 안쪽 코너 방향으로 수정.
새 보호 게이트 railAlphaHoles=0을 세 규격 모두 실제 통과. FHD 원본에서 alpha0 행이 섞이던 금속 grain 입력은 실제 불투명 은색 3행(QHD4/UHD7)으로 교체, y122/123 빨강 sd=3.529/3.548로 단색행 제거. 최신 3규격 edge 직접 재확인.
직접 측정 명령: PowerShell Bitmap.GetPixel, UHD x500~3300 RGB 평균·표준편차 및 좌우 금색 중심 2×2.
UHD metal y=201 Rmean=64.81 sd=3.54 Gmean=64.83 sd=3.52 Bmean=64.85 sd=3.51
UHD metal y=202 Rmean=66.25 sd=3.54 Gmean=66.30 sd=3.55 Bmean=66.16 sd=3.62
UHD metal y=205 Rmean=70.33 sd=3.53 Gmean=70.25 sd=3.51 Bmean=70.29 sd=3.51
UHD metal y=206 Rmean=71.53 sd=3.59 Gmean=71.54 sd=3.59 Bmean=71.50 sd=3.55
JOINT x=437 y=193 RGB=183,138,75 alpha=255
JOINT x=437 y=194 RGB=184,137,74 alpha=255
JOINT x=438 y=193 RGB=198,153,86 alpha=255
JOINT x=438 y=194 RGB=178,132,70 alpha=255
JOINT x=3401 y=193 RGB=198,153,86 alpha=255
JOINT x=3401 y=194 RGB=179,135,72 alpha=255
JOINT x=3402 y=193 RGB=183,138,75 alpha=255
JOINT x=3402 y=194 RGB=184,137,74 alpha=255
최종 명령·원 출력·보호/조립 판정 줄은 직전 R75 alpha·금테방향·miter 실행 항목. 최종 compile 전문 재확인, 미해결 여부는 동일 B 재검수로 넘긴다. 오라·patch·LIVE 무수정.

최종 FHD 한정 수정: 수평 금테 source y를 bar[1]-1 이하로 제한. 원본 source66의 빈 개구부로 들어가지 않음. 명령 pwsh -NoProfile -File 104/compile-alliance.ps1 -RunDirectory C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{9c7592d1-750d-4ad1-a055-abe736c7739d}\Temp\material104-fhd-60otvlou. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{9c7592d1-750d-4ad1-a055-abe736c7739d}\Temp\material104-fhd-60otvlou/output.txt. 판정 rc0. PASS fhd changed=30723 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=117 chatGoldY=127 postGoldX=57 PNGroundtrip=0; MATERIAL fhd y=117 Rmean=86.10 sd=3.33 Gmean=64.23 sd=2.83 Bmean=35.54 sd=2.51; MATERIAL fhd y=118 Rmean=186.11 sd=4.34 Gmean=140.77 sd=4.61 Bmean=76.58 sd=3.50; MATERIAL fhd y=127 Rmean=186.10 sd=4.34 Gmean=140.76 sd=4.62 Bmean=76.59 sd=3.50; MATERIAL fhd y=128 Rmean=86.11 sd=3.34 Gmean=64.24 sd=2.83 Bmean=35.55 sd=2.52; MATERIAL fhd y=121 Rmean=64.37 sd=3.57 Gmean=64.37 sd=3.60 Bmean=64.27 sd=3.58; MATERIAL fhd y=122 Rmean=66.85 sd=3.52 Gmean=66.81 sd=3.58 Bmean=66.82 sd=3.59; POST fhd x=51 Rprevious=51 Rrail=50; POST fhd x=52 Rprevious=51 Rrail=51; PASS qhd changed=50591 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=135 chatGoldY=149 postGoldX=232 PNGroundtrip=0; MATERIAL qhd y=135 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.71 Bmean=47.34 sd=3.43; MATERIAL qhd y=136 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.47 Bmean=84.44 sd=3.68; MATERIAL qhd y=149 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.46 Bmean=84.44 sd=3.68; MATERIAL qhd y=150 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.70 Bmean=47.35 sd=3.43; MATERIAL qhd y=139 Rmean=60.50 sd=3.46 Gmean=60.49 sd=3.48 Bmean=60.58 sd=3.39; MATERIAL qhd y=140 Rmean=62.41 sd=3.36 Gmean=62.26 sd=3.43 Bmean=62.38 sd=3.40; POST qhd x=222 Rprevious=55 Rrail=60; POST qhd x=223 Rprevious=55 Rrail=60; PASS uhd changed=104254 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=193 chatGoldY=212 postGoldX=437 PNGroundtrip=0; MATERIAL uhd y=193 Rmean=193.78 sd=4.97 Gmean=149.62 sd=5.02 Bmean=85.01 sd=4.27; MATERIAL uhd y=194 Rmean=182.29 sd=4.95 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=212 Rmean=182.28 sd=4.96 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=213 Rmean=193.77 sd=4.97 Gmean=149.62 sd=5.01 Bmean=85.01 sd=4.27; MATERIAL uhd y=197 Rmean=59.45 sd=3.50 Gmean=59.38 sd=3.59 Bmean=59.39 sd=3.50; MATERIAL uhd y=198 Rmean=60.74 sd=3.49 Gmean=60.73 sd=3.58 Bmean=60.72 sd=3.52; POST uhd x=421 Rprevious=52 Rrail=48; POST uhd x=422 Rprevious=52 Rrail=50; PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0; PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0; PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0; PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3; PASS FHD y114 blackPixels=0 nonopaquePixels=0 QHD/UHD hashes=unchanged. 직접 확인: Bitmap.GetPixel로 x61~1858 y114 검사. 추가 재독 범위 정정: material-brief1~11, audit-square1~16, compile 최종1~110, 수정 전 work_log1~88 및 이후 본인 증분. 다른 규격 해시 불변, 이후 코드 변경 없음.
