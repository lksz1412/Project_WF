# Step 105 작업 기록
발주 105/brief.md·convert-log.md 전문. 범위: 테마14종·트롤Whole·clear 전환과 필수 연동 시험. 104 및 다른 작업자 변경 불변. 복원 기준2542f587, 기존 추적 파일 git 복원 가능 상태 확인. 새 스폰·게임·설치·삭제·커밋 없음.
## 수정 전 영향 지도
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Core/Theme.lua·Commands.lua | 같은 선택·호출 양쪽·저장 | 전문 및 devil2/troll/clear 검색 | Theme 함께 고침, Commands 확인만 | 0~11 유지,12troll13clear, 구판 이관 |
| Crests·Composition·WholeFrames·OrnamentsData | 등록·파싱·소비·쌍둥이 데이터 | 전문/정적 배치 테이블 실제 키 추출 | 함께 고침 | troll Whole 전용, clear 장식 숨김, devil2 등록 제외 |
| Appearance·기본 토큰3개·Dominos/Skin.lua | 호출·입력 생성·빈 값 | 전문 | 확인만 | 기능 앵커·전투 가드·petEdge 잔류 방지 |
| 제공 troll-data/Whole34개·convert-log | 생성 입력·사본 | 배치 데이터·파일별 바이트 | 함께 고침 | 새 제품 Whole로 복사만 |
| build.py·hud_parts.py | 포장·같은 테마 목록 | 전문·테마 검색 | 함께 고침 | devil2 제외·실제 부품 등록 목록 일치 |
| core/run.py·composition/{parts,run}.py·statusstrip/theme_switcher.py·install/verify_archives.py | 잠근 시험·소비 연계 | 전체 파일 300~450행 연속 정독 | 함께 고침 | 14종·실제Apply·Whole·복귀·잔류 시험으로 대체/추가 |
| statusstrip/run.py·기존 미술도구·설치기·계정·104 | 이웃·기록 | harness 전문·발주 경계 | 확인만/영향 없음 | 기존 기능·원본 보호, 104 재시험 안 함 |

첫 연동 실행: python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{8e7629e0-a054-4acc-9a83-4c640dbd99a6}\Temp\themes105-vzpfc99e/run.py. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{8e7629e0-a054-4acc-9a83-4c640dbd99a6}\Temp\themes105-vzpfc99e/output.txt. 실행 결과는 후속 판정에 기록. 기존 parts 시험의 휘발 placeholder만 생성, 실제 제품 그림 생성/편집 없음. TemporaryDirectory는 새 임시폴더를 남기도록 실행 wrapper에서 처리.

연동 재확인 명령 python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{1543c314-501f-4f61-8964-a61cca3c5578}\Temp\themes105-check-fgo7ygoj/check.py. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{1543c314-501f-4f61-8964-a61cca3c5578}\Temp\themes105-check-fgo7ygoj/output.txt. PASS theme_numbers_select_and_save_the_built_in_themes; PASS fourteen_shipped_themes_cycle_restore_and_retire_devil2; PASS retired surfaces; FAIL gate expected oldTrollExcluded=88, actual=91 (원 출력 스크래치 경로).

Archive 단독 재확인 python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{1d2dc318-d041-4fc2-a9fd-c0167681d4e2}\Temp\archive105-2hdi4ds5/check.py. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{1d2dc318-d041-4fc2-a9fd-c0167681d4e2}\Temp\archive105-2hdi4ds5/output.txt. FAIL 기존 dwarf/qhd prepared center 비교. 앞 gate의88은 새 제외분이며, source에는 이미 제외되던 legacy deck3장도 있어 전체91로 판정함. 전체 빌드·설치 없이 실제 runtime_files의 메모리 ZIP을 검증기에 전달.

Archive 새 연동 및 기존 실패 대조: python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{d37dd6a2-061e-4b54-aef6-b961f3a04b1d}\Temp\archive105-baseline-3o568634/check.py. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{d37dd6a2-061e-4b54-aef6-b961f3a04b1d}\Temp\archive105-baseline-3o568634/output.txt. PASS current archive registration/Whole/paths: prepared=72 crests=13 trollPieces=34; BASELINE FAIL same prepared dwarf/qhd center comparison at 2542f587; no 105 art change

R76 실제 은색 실행: python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{2c91c9f2-857a-430e-b828-7cfd5cc0559f}\Temp\silver105-l2_fsdb8/check.py C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{2c91c9f2-857a-430e-b828-7cfd5cc0559f}\Temp\silver105-l2_fsdb8 → pwsh -NoProfile -File 104/compile-alliance.ps1 -RunDirectory C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{2c91c9f2-857a-430e-b828-7cfd5cc0559f}\Temp\silver105-l2_fsdb8. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{2c91c9f2-857a-430e-b828-7cfd5cc0559f}\Temp\silver105-l2_fsdb8/output.txt. PASS fhd changed=30716 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=117 chatGoldY=127 postGoldX=57 PNGroundtrip=0; MATERIAL fhd y=117 Rmean=86.10 sd=3.33 Gmean=64.23 sd=2.83 Bmean=35.54 sd=2.51; MATERIAL fhd y=118 Rmean=186.11 sd=4.34 Gmean=140.77 sd=4.61 Bmean=76.58 sd=3.50; MATERIAL fhd y=127 Rmean=186.10 sd=4.34 Gmean=140.76 sd=4.62 Bmean=76.59 sd=3.50; MATERIAL fhd y=128 Rmean=86.11 sd=3.34 Gmean=64.24 sd=2.83 Bmean=35.55 sd=2.52; MATERIAL fhd y=121 Rmean=112.13 sd=13.53 Gmean=108.65 sd=12.61 Bmean=104.45 sd=11.90; MATERIAL fhd y=122 Rmean=110.48 sd=12.99 Gmean=106.91 sd=12.47 Bmean=102.63 sd=11.77; MATERIAL fhd y=122 Rmean=110.48 sd=12.99 Gmean=106.91 sd=12.47 Bmean=102.63 sd=11.77; POST fhd x=51 Rprevious=67 Rrail=75; POST fhd x=52 Rprevious=61 Rrail=72; PASS qhd changed=50599 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=135 chatGoldY=149 postGoldX=232 PNGroundtrip=0; MATERIAL qhd y=135 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.71 Bmean=47.34 sd=3.43; MATERIAL qhd y=136 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.47 Bmean=84.44 sd=3.68; MATERIAL qhd y=149 Rmean=200.22 sd=5.04 Gmean=152.97 sd=5.46 Bmean=84.44 sd=3.68; MATERIAL qhd y=150 Rmean=116.34 sd=3.58 Gmean=86.97 sd=3.70 Bmean=47.35 sd=3.43; MATERIAL qhd y=139 Rmean=101.05 sd=12.24 Gmean=98.45 sd=11.62 Bmean=94.78 sd=11.01; MATERIAL qhd y=140 Rmean=108.42 sd=14.38 Gmean=105.47 sd=13.55 Bmean=101.36 sd=12.74; MATERIAL qhd y=142 Rmean=110.30 sd=13.17 Gmean=106.80 sd=12.59 Bmean=102.58 sd=11.84; POST qhd x=222 Rprevious=56 Rrail=62; POST qhd x=223 Rprevious=57 Rrail=65; PASS uhd changed=104242 protectedDiff=0 openingAlphaPixels=0 artDiff=0 railAlphaHoles=0 cornerAlphaErrors=0 barGoldY=193 chatGoldY=212 postGoldX=437 PNGroundtrip=0; MATERIAL uhd y=193 Rmean=193.78 sd=4.97 Gmean=149.62 sd=5.02 Bmean=85.01 sd=4.27; MATERIAL uhd y=194 Rmean=182.29 sd=4.95 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=212 Rmean=182.28 sd=4.96 Gmean=136.91 sd=5.29 Bmean=72.52 sd=3.24; MATERIAL uhd y=213 Rmean=193.77 sd=4.97 Gmean=149.62 sd=5.01 Bmean=85.01 sd=4.27; MATERIAL uhd y=197 Rmean=98.01 sd=10.95 Gmean=95.42 sd=10.44 Bmean=91.71 sd=9.89; MATERIAL uhd y=198 Rmean=101.17 sd=12.35 Gmean=98.54 sd=11.74 Bmean=94.87 sd=11.12; MATERIAL uhd y=202 Rmean=110.57 sd=13.41 Gmean=107.03 sd=12.88 Bmean=102.79 sd=12.21; POST uhd x=421 Rprevious=68 Rrail=69; POST uhd x=422 Rprevious=76 Rrail=66; PASS fhd pieces=16 reassemblyRGBA=0 gaps=0 overlaps=0; PASS qhd pieces=6 reassemblyRGBA=0 gaps=0 overlaps=0; PASS uhd pieces=12 reassemblyRGBA=0 gaps=0 overlaps=0; PASS originalPNGhashes=unchanged WholeFrames=unchanged allianceOnly=3; PASS gold centers unchanged fhd pixelDiff=0; PASS gold centers unchanged qhd pixelDiff=0; PASS gold centers unchanged uhd pixelDiff=0; PASS silver UHD y202 meanR=110.57 sdR=13.41 sourceY=521 correlation=0.999760

최종 통합 변경 시험: python C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{7a9addcb-10e9-459b-a60b-e7e208437bda}\Temp\integration105-u4nx2j33/check.py. 원 출력 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{7a9addcb-10e9-459b-a60b-e7e208437bda}\Temp\integration105-u4nx2j33/output.txt. PASS actual Core->Composition->Dominos 3 presets x 14 choices x 2 directions clear petEdge checked>0 rawequal callbacksErrors=0 combat defer/restore

## 판정·정독·반환 상태
정독은 서브 발주에서 파일 단위로 유지하라는 추가 지시에 맞춰 수행했다. core/run.py 기존1~2447(1~450,451~900,901~1350,1351~1800,1801~2250,2251~끝), composition/parts.py 기존1~1147(1~400,401~800,801~끝) 전문, composition/run.py·statusstrip/theme_switcher.py·statusstrip/run.py·install/verify_archives.py·build.py·hud_parts.py 전문. 출력이 잘린 곳은 범위를 좁혀 연속 구간 보완. Core Theme·Commands, Appearance·Crests·Composition 1~300/301~600/601~끝, 기본 토큰3개, Dominos Skin 전문. WholeFrames·OrnamentsData는 정적 배치 데이터로 keys·대상 entry·좌표·파일 경로를 실제 Lua로 읽고 소비 구조 대조. brief·convert-log·silver-brief·최신 계획/세부계획/대장/TRIAGE/field 전문, 지정 코드 정책·unit_loop·full_file_read_required·flow 전문 재독. 수정 뒤 해당 diff·새 시험 전체 재확인.

연동 기계 판정:
- 제공 트롤34조각 제품 복사 byteMismatch=0. 3규격 실제 Composition.Apply는 Whole만16/6/12조각 표시, 수신 PNG와 재조립 픽셀 일치. 구판 parts/ornament/surface 호출 없음. 누락 시 부분 출력·구판 잔류 없음.
- Core 실제 등록 14종,0~11 유지·12troll13clear, 양방향 순환·저장·troll/clear 다음 로그인 복원 통과. devil2 미등록/선택 거절·저장값devil 이관·info1회·다음 로그인 유지·오류/저장알림 없음 통과. 변경된 core 시험2개 PASS 관측.
- parts 첫22개 PASS, 남은 기존 side-piece1개와 신규2개는 실패 후 같은 시험만 수정 재실행하여 전부 PASS. side-piece의 above_surround 경로는 퇴역 테마 대신 기존 devil 부품에 같은 flag를 주는 fixture로 보존했다. 기존 나머지22개를 반복하지 않았다. 실제 Core→Composition→Dominos는 3규격×14종×양방향, clear base fill/Whole/ornaments/ring/petEdge 잔류0·복귀·전투 유예·callback 오류0. petEdge 비교는 Lua rawequal 및 검사 개수>0으로 확인.
- 상태띠 전체 스크립트의 14종 양방향/숫자·슬래시/전투/저장/통계와ticker/이미지/clear 텍스트 fallback/복귀 시험 통과 관측. 기존 독립 시험 반복 없음.
- 실제 build.runtime_files가 트롤 구판91개(기존 대체 deck3개 포함)를 제외하며 Whole34개와 Crest·이름만 사용. 기존 source 실파일은 남김. 실제 런타임 메모리 ZIP에서 새 archive 연동 검증은 prepared72·crests13·trollWhole34 통과. 전체 빌드·설치 없음.
- archive의 기존 reviewed_chat=True 중앙 비교는 dwarf/qhd_deck_reviewed.tga에서 실패. 2542f587의 build·검증기·Crests/Composition/WholeFrames/OrnamentsData를 그대로 불러 같은 실패를 재현했다. 해당 그림은 105 무수정, 기존 검증 단언도 유지. 이 baseline 실패는 master에 전달했으며 전체 archive 검증 성공으로 보고하지 않는다.

## R76 영향 지도·판정
| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
|104 compile 은색 생성·FHD 바깥열|같은값·호출·잠근 보호검사|최종 전문·silver brief|함께 고침|원본 footer 동일x/1대1y, 공통 광택만 배율|
|35/alliance PNG·geometry·mask|입력·생성부|허용 원본 행과 실제 픽셀|확인만|원본 불변|
|36/alliance 3PNG·edge·Whole|사본·소비|원배율·확대·재조립|함께 고침|같은 결과|
|Composition·Appearance·WholeFrames alliance|파싱·배치|기존 계약·변경 diff|확인만|테마 연동 변경과 은색을 구분, alliance entry 불변|
|104 기록·오라·다른 테마|기록·이웃|범위 확인|영향 없음|변경·반복시험 없음|
은색 원본은 fhd316~335/qhd368~389/uhd508~533. 같은x, 원본20/22/26행을 세 규격 레일에 y1대1 배치, 남은 UHD 가장자리1행만 반사. 행 평균·무작위·표준화·평면색 제거. 공통 RGB 배율(.9~1.55)의 넓은 반사광으로 원래 색·질감 관계를 보존. UHD y202는 원본y521과 상관0.999760, 평균R110.57·sd13.41. 주 금테 중심3규격 픽셀 차이0. 장식/본문/버튼/레일알파/조립 보호 통과. FHD x55의 세로 복사 갈색은 원본 은색으로 교체하되 x57 금테 유지. 세 규격 확대와 UHD 원배율 전체에서 실제 질감을 확인했다.
새 참조 설치 경로: Appearance/Themes/troll/Whole/{fhd,qhd,uhd}/frame_N.tga 34개. 기존 Crests/troll.tga와 StatusStrip/Media/ThemeSwitcher/{preset}/name_troll.tga도 사용. clear는 새 그림 없음. 설치할 코드 파일은 이번 diff의 Core/Theme.lua, Appearance/{Crests,Composition,WholeFrames,OrnamentsData}.lua, StatusStrip/ThemeSwitcher.lua. 은색 패키지는 기존 alliance Whole의 변경10조각.
미검증: 실제 게임 표시·설치·전투. master 담당. 새 스폰·삭제·커밋·설치·계정 변경 없음. 기존 archive baseline 실패의 처리 판단은 master에게 전달. 다른 결정 대기 없음.

정독 원본/현재 정확한 행수(앞 범위 표기가 다르면 이 실제값 적용):
Collection/tests/core/run.py 원본1~2444, 수정본1~2449
Collection/tests/composition/parts.py 원본1~1130, 수정본1~1230
Collection/tests/composition/run.py 원본1~262, 수정본1~257
Collection/tests/statusstrip/theme_switcher.py 원본1~361, 수정본1~364
Collection/tests/statusstrip/run.py 원본1~784, 수정본1~784
Collection/tests/install/verify_archives.py 원본1~286, 수정본1~303
Collection/tools/build.py 원본1~410, 수정본1~412
Collection/tools/hud_parts.py 원본1~286, 수정본1~286
최종 공백 검사 git -c core.whitespace=cr-at-eol diff --check -- Collection/AddOns Collection/tests Collection/tools 104/compile-alliance.ps1 rc0. 변경 diff 및 새 시험 전체 대조. 위 원본 read 범위는 자연 단위마다 앞→뒤 연속으로 실제 끝까지 읽은 범위를 뜻한다.
