# R41 · 호드와 얼라이언스 부품 제작

출발 `d4bcae9275caaed0a22dd42a66662a32068234ce`. 사용자 ‘데빌 완료 호드 얼라 진행’에 따른 같은 작업 A. 기존 master 문서·상위 index·데빌 index·타우렌 기록과 미추적 반려 자료는 다른 소유자의 변경으로 보존한다. Git index 수정·commit/push·삭제·실게임 설치 없음.

## 변경 전 영향 지도

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| tools/devil_redraw.py | 생산자·동일 규칙·호출/피호출: 전체와 theme/경로/색/alpha 문자열 전수 검색 | 함께 고침. theme 선택으로 새 원화·출력·고정 마스크를 분리하며 기본 devil 호출·기존 그림 출력은 보존. |
| tools/devil_redraw_verify.py | 출력 소비자·잠근 시험: 전체 및 실제 runtime 호출 대조 | 함께 고침. 진영 고정 alpha162/끝255와 crest 원바이트·70% crop·Lua 배치를 추가; devil255 기대값은 devil에만. |
| tools/preview_devil_gameplay.py | 소비자·동일 출력의 별도 사본: 전체 읽기 | 함께 고침. 동일 theme 선택, faction-redraw/<theme>에만 게임 배경 시뮬레이션 출력. 기본 devil 호환. |
| 새 paint 6장·make_devil_paint_guides.py | 입력 생산자·쌍둥이 위치: 계약과 guide 전체 대조 | 확인만. master 소유, 각 preset 독립 원화만 RGB 입력. 원화 대기 중 대용 그림 금지. |
| 실제 Composition.lua·hud_parts.py·final_runtime.py·composition/{parts,run}.py | 불려 가는 쪽·기존 검사: 전문 읽기와 실제 배치/등록 대조 | 확인·실행만. 게임 Lua/프리셋/28 폴더 변경 없음. |
| horde/alliance Parts·Ornaments·공용 manifest 두 행 | 생성 사본·등록·쌍둥이 | 새 stage 검사 후 기존 제품을 사전 보관하고 정상 설치. crest 6장은 현재=9313 확인 후 복사만. |
| 승인 devil/orc/tauren 등 다른11테마·기존 기록 | 이웃 규칙·경계·역사 | 확인만. 해시 보호, 현재 task의 예상 두 진영 변경과 분리. 과거 반려 그림 RGB 사용 없음. |

입력 색은 총괄 지정: 호드 채팅(26,15,11,92), 얼라이언스 채팅(11,20,34,92). 상태띠는 각 진영의9313 고정 알파와 마지막 금속선, RGB는 새 그림에서 온다. QHD15/UHD113 연결은 제안으로만 분리한다.

읽기: 사용자 AGENTS 전문(대화 입력), R41 발주·추가 색 지정 전체. 두 발주문 1–81/1–165(29 발주 앞부분1–95 별도 재독으로 잘린 표 보완), R40 검토 보고 전문, Step94 호드/얼라 전문. devil_redraw.py1–370, devil_redraw_verify.py1–202, preview_devil_gameplay.py 전문, make_devil_paint_guides.py 전문, final_runtime.py1–218, hud_parts.py1–269, Composition.lua1–끝, composition/parts.py1–끝·run.py1–끝. 영향·실행검증·코드범위·정독·Git 보호 정책 전문 재독(합본에서 잘린 범위/정독 정책은 별도 재독).

## 호드 · 순차 생성·설치

도구에 `--theme devil|horde|alliance`를 추가했다. 기본 호출은 devil이고 새 기본 부품은 그대로다. 기본 진입을 격리 출력에 실행해 `devil redraw checks=211 passed=211 failed=0 actual_Lua_Apply=True game_observed=False` rc0. runtime의 실제 part 경로 한 곳은 QHD 예비 실행에서, CLI 동적 import의 theme 전달 누락은 호출체인 정독에서 발견해 제품 적용 전에 고쳤다. 첫 OS scratch를 후속 호출에서 찾지 못해 이후 scratch는 이 폴더의 ignored `horde/stages/`에 실행별로 만들었다. 실패한 예비 폴더는 삭제하지 않았다.

첫 호드 UHD는 등비433폭에서118높이라4px 미세 마감 한도를 넘어 총괄에게 반환했다. 총괄이 원화만 재작화한 뒤 현재 UHD는433×104/106, FHD55×64/64(위1px 마감), QHD229×76/76(위1px 마감)이다. 강제로 높이·폭을 각각 늘리지 않았다. 세 원화와 게임 배경 좌우 확대를 직접 열어 외벽 접촉과 채팅 윗틀 안착을 확인했다.

명령 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde` → rc0, `stages/paint-qg4gwq9s`. 동일 도구 `--theme horde --install References/codex-appearance/29-theme-decoration/faction-redraw/horde/stages/paint-qg4gwq9s` → rc0, 격리218/218·제품220/220, `INSTALLED horde Parts=51 Ornaments=6; other themes/Lua untouched; game_observed=False`. raw는 `horde/stages/run-stbfrj10/{build,install}.log`.

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme horde --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp` → rc0, `complete gameplay-background simulations: fhd-gameplay-sample.png, qhd-gameplay-sample.png, uhd-gameplay-sample.png`; raw는 같은 실행 폴더 `gameplay.log`. 이는 실제 제품·Lua 배치에 장면/예시 글/아이콘을 얹은 시뮬레이션이며 게임 관측이 아니다.

공통 명령 `python -X utf8 Collection/tools/hud_parts.py --check` → rc0, `part files=660 problems=0 shipped table compared=True`; `python -X utf8 Collection/tests/composition/parts.py` → rc0, `lupa=2.8 cases=18 passed=18 failed=0`; `python -X utf8 Collection/tests/composition/run.py` → rc0, `lupa=2.8 cases=8 passed=8 failed=0`. raw `horde/stages/tests-nn06v6px/{hud_parts,parts,run}.log`. 두 진영의 crest6장 모두 현재=9313 바이트 동일이다. 진영 작업의 경계 검사에서는 이번 소유인 두 진영을 함께 제외하되 여섯 crest는 포함해 보존하고, 다른11테마·Lua·프리셋은 계속 잠근다. 공용 manifest도 두 작업 행 이외를 비교한다.

## 얼라이언스 · 최종 재질과 설치 범위

얼라 UHD의 첫 원화는433폭에114높이여서6px 절삭을 하지 않고 총괄에게 반환했다. 총괄의 새 원화 `66f4a2a86641e239…`를 받아433×108로 등비 맞췄다. FHD는55×63, QHD는229×76이다. 새 여섯 입력은 독립 해시이며 `sources.json`의 실제 소스 해시와 파일이 같다.

QHD 초기 검사에서 레일 반복축 명도차43.9(한도24), 이후 모서리·칸막이 접합2항목이 실패해 제품 교체 전에 멈췄다. 새 원화의 레일 RGB만 사용해 모서리는 실제 끝 위상을 맞추고 칸막이 이음은 두 극단 단면을 혼합해 고쳤다. 중앙의 한 평균 곡선만 보정한 첫 정규 판은 반복 광택점이 남아 총괄이 지적했다. 최종은 두께 행별 평균·bevel·금색 경계를 유지하며 길이 방향 저주파 광택을 빼고 작은 미세 결을 남긴다. 최종 중앙640×24와 UHD 전체·좌우·우하단을 직접 열어 반복되는 큰 밝은 점이 사라진 것을 확인했다. `rail-finish-diff.json`: 실제57장 대조,45장의 레일 RGB만 변경, 레일 밖 RGB0·전체 알파0. 첫 전후 측정의 Ornaments 이름 규격 조회 오류는 분리해 재실행했다.

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme alliance` → rc0, 최종 `alliance/stages/paint-b4r6niq2`; 동일 도구 `--theme alliance --install References/codex-appearance/29-theme-decoration/faction-redraw/alliance/stages/paint-b4r6niq2` → rc0, 격리218/218·제품220/220. raw `alliance/stages/run-j9pvckc7/{build,install}.log`. 원화 원본·어깨·기둥 몸통·스터드·채팅·상태 무늬는 레일 보완에서 바뀌지 않았다.

설치 자체에도 이번 한 테마만 제외한 좁은 전후 비교를 추가했다. 최종 각 `install-scope.json`은812개 비대상 파일 차이0·다른 진영을 포함한 manifest 행 보존true이며, 직전 사본과 해시를 before-install 폴더에 둔다. 호드도 같은 원본 stage로 재설치해 이를 실제 실행했다: `horde/stages/scope-install-9esax9ks/install.log`, rc0·218/218·220/220. 최종 호드TGA는 앞선 정상 산출과 동일하다. 실패 복원 분기는 이번 최종 정상 설치에서 작동하지 않았다.

`preview_devil_gameplay.py --theme horde|alliance --capture <위 R219 경로>`를 각각 실행 → 둘 다 rc0, 각3해상도 gameplay-sample와 UHD 좌우 및 우하단480×220 생성. raw `horde/stages/gameplay-final-ze8jx1pj/{horde,alliance}.log`. 우하단 범위는 각 gameplay-preview.json에 저장한다. 최종 제품 대상 hud_parts --check도 rc0·660개 문제0이며 raw `horde/stages/final-parts-toy0aghp/hud_parts.log`다. 18/18·8/8은 위 실제 실행 결과이며, 후속 미술 RGB 변경 뒤 실제 Lua 조립·픽셀 검사는 각 설치220/220으로 확인했다.

## Devil 호환·최종 판정

`devil_redraw.py --output <새 격리 경로>`를 theme 인자 없이 실행하고 `devil_redraw_verify.py --stage <생성 stage>` → 모두 rc0, 격리209/209. 승인 Devil54TGA·34기술PNG와 격리 산출은 모두 바이트 동일했다. raw `horde/stages/default-devil-h99sh1ui/{build,verify}.log`, 판정 `devil-compatibility.json`. 예전 Devil 경계/manifest 스냅샷과 그림은 덮지 않았다. 쓰지 않게 된 periodic의 start 인자와 gameplay OUT 상수만 제거했다.

최종 도구3개 diff·실제 그림·sources/checks/등록·해시를 대조해 자체검수1회 완료. 기본/공식/별도 연결 제안을 구분하고 실게임 관측False를 유지한다. 최종 제품 변경은 호드54장·얼라54장, crest6장과 다른11테마·Lua·프리셋은 동일하다. 현재 두 theme 검사 각220/220·공용 부품660 오류0, 보호 침범/공식 상자 초과/지원체 중복0. 산출·원화 해시 대조와 정확한 변경 목록은 `delivery-check.json`이다. 추가 승인·실게임 확인은 총괄 후속이며 커밋·스테이징·push·helper·삭제 없음. 다음은 같은 검수 B의 직렬 검수다.

## R42 · 두 진영 외관 반려 뒤 재작화

사용자 “다시. 둘다 테마가 잘 안 살았어”. 출발 `9a03bc2fb83f8a38fce8883a5f32047269b9691c`, 승인 데빌은 `d4bcae92`, 고정 구획은 `9313a13a`다. 위 R41 기록은 당시 기술 통과 기록이며 외관 승인이 아니다. R42 시작 때 A 소유 제품·세 도구·기술 결과는 Git9a03과 같았다. master의 계획·대장·Step, 타우렌 로그와 미추적 반려 자료는 보존한다. 테마별 새 원화3장이 준비됐다는 총괄 통지 뒤에만 해당 테마를 생성·검사·설치한다.

| 곳 | 유형·확인 방법 | 영향도·처리 |
|---|---|---|
| 새 여섯 원화·기하 가이드·prompt-set | 입력 생산자·계약: 원문·실제 bbox와 해시 | 확인만. master 소유. 원본 RGB는 새 해상도별 원화만 사용, 임의 교체/회화 생성 없음. |
| devil_redraw·verify·gameplay 세 도구 | 같은 규칙·호출/피호출·기존 시험: 전문과 관련 theme/경로/알파 검색 | 필요한 경우만 함께 고침. 정상 진입·등비 패킹·162/255 상태띠·92 채팅·70% 문양·고정 보호/이음 검사를 유지한다. |
| 두 진영 Parts/Ornaments·manifest 두 행 | 생성 사본·등록 | 새 stage 통과 후 정상 설치. 단일 진영만 제외한 직전·직후812파일 및 다른 manifest 행 검사로 나머지 진영도 보호한다. |
| faction-redraw의 정규 그림·sources/checks·delivery-check·index | 소비자·사용자 표면·사본 | 함께 갱신. 실제 R42 제품/원화 해시와 정합, 새 판정은 새 실행에서만 기록한다. |
| R41 rail-finish-diff·devil-compatibility·이전 work_log | 지난 측정·쌍둥이 이력 | 영향 없음(역사). 그대로 보존하고 R41 자료임을 표기한다. 9a03 실물과 새 결과 비교는 별도 R42 측정으로 둔다. |
| 게임 Lua/프리셋·기하·다른11테마·문양6장 | 이웃 규칙·보호 영역 | 확인만. Git9a03 및 고정 원문 대조, 수정·실게임 설치 없음. |

재개 읽기: 대화 AGENTS와 R42 발주 전체, 두 발주문1–81/1–165, R41/R42 Step94 전문, 세부계획 현재 R42 포함1–끝, work_log1–49·index1–42, 세 도구1–445/1–227/1–149와 가이드 도구 전문, 입력 prompt-set의 실제 schema·preset 레코드. 영향·실행검증·범위·정독·Git 보호 원본 전문을 다시 읽었다. R42 원화 준비 통지 전에는 구판 그림을 새 그림으로 처리하거나 제품 생성 gate를 실행하지 않는다.

R42 세로부품 보완 영향: 총괄의 두 `uhd-material-detail-1x.png`와 실제 post 원화·extend_post 호출을 대조했다. native 폭의 절반만 끝으로 보존하던 기존 길이 구성에서 더 큰 끝 장식 일부가 반복 shaft에 들어간 것이 원인이다. 두 진영에만 원화 위28%·가운데35–65%·아래32%를 고르고 끝은 한 번, 무장식 가운데만 반복한다. 짧은 divider-foot은 같은 가운데 평면 재료를 쓴다. 함께 고침=extend_post와 foot 호출·생성된 deck_joint/양쪽 deck_cap의 세로 RGB·기술 결과. 확인만=고정 알파/폭/높이·스터드·어깨/레일·문양·Devil 및 다른 테마. 생성 전후57장씩의 픽셀 차이를 이 범위와 대조하고 실제 1:1 기둥에서 잎/끝쇠가 중간에 반복되지 않는지 확인한다.

### R42 실행·복구와 최종 결과

호드 첫 UHD `becf4c662495…`는 마지막 연결행이 비어 stage217/218이었다(`horde/stages/r42-run-n_frrhqn/install.log`). 작업 A가 접점8열만 보고 하단1행을 자른 후보는218/218·제품220/220을 통과해 임시 적용됐으나, 전체 끝행433열 중219열 alpha≥150·89열≥220의 유효 밑면까지 잘랐음을 다시 측정했다. 이 후보는 최종으로 사용하지 않는다. 사전 보관 후 자기 호드 제품57장·기술 출력51개만 Git9a03으로 국소 복원했고, 제품57개 해시 차이0을 확인했다. 사본·판정은 `horde/stages/r42-before-invalid-restore-rhse12fa/`에 있다. 임시 하단트림 코드도 전부 제거했다. 총괄은 이후 밑면을 새로 그린 `5f0412144787…` 원화를 제공했다. 최종 UHD는 좌우433×102, 하단 절삭0, 실제4px 접촉 [8,8,8,8]이다. 첫 후보의 검사 숫자는 최종 새 원화 검사와 구분한다.

얼라는 준비 통지 뒤 `alliance/stages/paint-f839bsx5`로 정상 생성·설치·R219 합성을 먼저 확인했다. 이후 총괄의 기둥 반복 지적에 같은 A가 국소 보완했다. 최종 생성·설치 명령은 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme <theme>` 및 동일 도구 `--theme <theme> --install <STAGE>`다. 최종 STAGE=호드 `faction-redraw/horde/stages/paint-id5efpdg`, 얼라 `faction-redraw/alliance/stages/paint-1w6u40ux`(둘 다29번 폴더 아래). 각 rc0, 격리218/218·실제제품220/220, `actual_Lua_Apply=True game_observed=False`. raw=호드 `horde/stages/r42-post-erdyn7gw/{build,install}.log`, 얼라 `alliance/stages/r42-post-j1s1c9mu/{build,install}.log`.

세로 보완 전후 각57개 실제 TGA를 대조했다. 양 테마 모두 deck_joint·deck_cap_left/right의3해상도9장 RGB만 바뀌었고, 세로/foot 영역 밖 RGB 차이0·전체 알파 차이0이다(`*/post-finish-diff.json`). 실제 기둥을 같은 위치에서 발췌해 확인했다: 얼라 가운데의 은빛 점 반복0·아래 세 잎1회, 호드 중간 사선 쇠 반복0·위/아래 끝 각1회. 기둥/외벽 하단의 끝 장식은 채팅 아래 금속선 위에서 온전히 끝나고 상태띠 foot에는 무장식 같은 재료만 둔다. 고정폭·높이·알파·스터드·어깨·가로 레일은 보완에서 바뀌지 않았다. 임시 확인 발췌는 `horde/stages/r42-post-gameplay-ren2p3o8/*-post-inspection-4x.png`이고 제품은 native TGA다.

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme <theme> --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp`를 각각 새로 실행했다. 두 진영 각3해상도 gameplay-sample·UHD 좌우·우하단 원배율과 crop 해시가 갱신됐고 rc0이다. raw `horde/stages/r42-post-gameplay-ren2p3o8/{horde,alliance}.log`. 원화와 최종 UHD의 넓고 접힌 면·가죽/남색·금선·기둥 끝·상태띠를 직접 열어 확인했다. 총괄의 모바일 비교/원화 자체는 수정하지 않았다.

최종 새 시험: `python -X utf8 Collection/tools/hud_parts.py --check` → rc0, `part files=660 problems=0 shipped table compared=True`; `python -X utf8 Collection/tests/composition/parts.py` → rc0, `lupa=2.8 cases=18 passed=18 failed=0`; `python -X utf8 Collection/tests/composition/run.py` → rc0, `lupa=2.8 cases=8 passed=8 failed=0`. raw `horde/stages/r42-final-tests-c5izjcem/{hud_parts,parts,run}.log`. 최종 설치별 `install-scope.json`:812개 비대상 파일 차이0·다른 manifest 행 보존true. 사본은 각 installation.json의 backup 경로에 있다.

Devil 기본 호출도 새 격리 경로에서 `devil_redraw.py --output <격리 root>`와 `devil_redraw_verify.py --stage <생성 STAGE>`로 실제 재실행했다. rc0·209/209, 승인54TGA·34기술PNG 바이트 차이0. `devil-compatibility-r42.json`, raw `horde/stages/r42-default-7mr0codm/{build,verify}.log`. 예전 Devil 기록과 R41 compatibility/rail-finish-diff는 그대로 보존했다.

최종 전후 측정 `delivery-check.json`은 R42/기준9a03, 제품702경로 중 변경108(호드54·얼라54), 지정 밖0·기존 crest6장 동일·다른 manifest 행 동일·새 독립 원화6장 해시 일치다. `r42-vs-r41.json`은6개 실제 원화·기본 부품/완성/게임배경 이미지를 같은 크기로 대조했고, 다섯 창 내부와 Onyx 내부 RGBA 차이0을 새로 측정했다. 이 파일들의 이미지 SHA는 기둥 보완 뒤 최종 출력으로 갱신했다. 기존 숫자를 새 판정으로 옮기지 않았다. 최종 소유 변경은 도구1개·두 진영 제품/등록·기술 결과와 index/work_log다. master 문서·다른11테마·Lua·프리셋·실게임 경로 미변경, commit/stage/push/helper/삭제 없음. 최종 diff·기록과 실제 결과를 대조해 자체검수1회 후 같은 B로 넘긴다. 외관 승인·실게임 필터링/가독성·장식 층 연결은 후속이다.


## R43 · 선호판 기준 재제작 준비

사용자는 직전 비교에서 `9a03bc2f`가 `5e77cde5`보다 낫다고 했다. 현재 제품은 반려된 R42 `5e77cde549a384a0fb2e483e23092ab8cffbfd73`이며, 아직 R43 원화를 제품에 적용하지 않았다. R41 선호판·R42 반려판은 각 커밋으로 재현하고 r42 이름의 측정과 과거 이력은 그대로 보존한다. 현재 소유 제품/도구/기술 결과는 clean이고 총괄의 계획·가이드·가이드 도구 및 타우렌 기록 변경은 건드리지 않는다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| 새 여섯 paint·guide·prompt-set | 입력 생산자·같은 규칙: 두 발주·R43 Step/계획·실제 입력 계약 | 확인만. 총괄의 해당 입력 준비 통보 뒤 독립 SHA와 실제 좌우/재료를 확인한다. 이전 그림으로 새 제품 생성 금지. |
| 기존 생성·검사·gameplay 도구 | 호출/피호출·잠근 시험: 세 파일 전문 및 support/extend_post/sources/boundary 검색 | 확인만. 정상 build→격리검사→실물 확인→install→실제 Lua 검사 경로 사용. 현 안전 검사/마스크/구획 변경 없음; 새 문제는 총괄에 반환. |
| 두 진영 Parts/Ornaments·manifest 두 행 | 생성 사본·등록·쌍둥이 | 새 stage 통과 뒤 함께 갱신. 설치 직전 사본과 단일 진영만 제외한 좁은 비대상 비교를 유지한다. 문양6장 원바이트 보존. |
| faction-redraw 정규 결과·checks/sources·index/work_log | 소비자·사용자 표면·별도 사본 | 함께 갱신. R43 시작 측정/최종 측정 구별, 현재 파일에 맞는 값만 기록한다. 총괄 비교 카드/도구는 확인만. |
| r42-*·R41/R42 finish-diff·이전 로그 | 과거 기록·쌍둥이 이력 | 영향 없음(역사). 새 판정으로 재사용하거나 덮지 않는다. |
| Lua/geometry/preset·다른11테마·승인 Devil/Orc/Tauren | 이웃 규칙·보호 영역 | 확인만. 전체 제품 기준 해시와 설치 전후 비교, 기능/도미노스 보호0 유지. 실게임 변경/관측 없음. |

복구 읽기: 대화 AGENTS·R43 발주 전문, 두 발주문1–81/1–165, 현재 Step94 1–84, 세부계획1–90, work_log1–82·index1–42, devil_redraw.py1–462·devil_redraw_verify.py1–227·preview_devil_gameplay.py1–149. 지정 영향65·실행검증46·코드범위83·정독57·Git보호81행 원본 전문 재독(출력에서 잘린 코드범위/정독은 별도 전독). 수정 전 파일 사본은 새 ignored stage에 둔다.

실행 순서: 총괄 준비 통보→해상도별 독립 원화 확인→정규 새 stage→좌우·바닥·4px 접점·기둥/레일 실제1x 확인 및218 gate→정상 제품 설치220 gate→R219 합성·660/18/8 시험→5e77 반려판 및9a03 선호판과 구별한 전후/범위/해시 인계. 실패 gate는 제품에 쓰지 않고 원인과 stage를 반환한다. 아직 새 미술·새 제품 검증은 미실행이다.


R43 UHD만 먼저 확정 통보받아 기존 `produce("uhd", appearance, output)`·`actual_layer`·`render_scene`와 gameplay 예시 함수를 새 격리 root에서 실행했다. 명령 `python -X utf8 <새 scratch>/run.py` → rc0, raw/재현 스크립트 `horde/stages/r43-uhd-pilot-u0c4gb1j/{run.py,run.log}`. 각 하위 horde/alliance에 UHD 기본/공식/완성 밝고 어두운 합성·R219 예시·좌우/우하단1:1·19TGA와 `uhd-pilot-measurements.json`을 저장했다. 호드 입력017d01f2f11b…·좌우433×103·4px접촉[8,8,8,8]·끝433, 얼라3e05071ebc06…·좌우433×104·접촉[8,8,8,7]·끝432 실측. 양쪽 전체/원배율을 직접 열어 낮은 단일 곡선·접합·기둥/레일의 반복 장식 없음 확인. 이는 UHD 부분 예비 결과이며 전체218/220 판정이나 제품 설치가 아니다. FHD/QHD 확정 전 기존 제품·정규 결과를 유지한다.


R43 첫 호드 stage `paint-df1p0nds`는217/218(rc1): FHD 오른쪽 코너 가로12.583>11.75·아래 코너 세로12.042>11.833의 이음 기준 한 항목 실패로 제품에 쓰지 않았다. raw `horde/stages/r43-run-ksov07ek/stage-verify.log`. 원인은 호드 corner가phase0인 반면 반복 edge의 마지막 위상이 달랐기 때문이다. 총괄이 해당 도구 분기1줄의 소유를 추가 승인했다. 영향 지도 추가: 함께 고침=surround_corner의 기존 실제 끝 위상 조건을 두 진영으로 확대·생성된 호드 corner RGB·기술 결과; 확인만=Devil 기본 분기/치수/알파/안전기준·edge와 다른 부품57개 전후 대조. 기존 실패 stage와 코드 사본은 보존, 검사 기대값은 바꾸지 않는다. 얼라이언스 stage `paint-unzja2qy`는218/218(rc0)이며 F/Q/U 양쪽 실물을 열어 확인했다.


### R43 최종 실행·실측

총괄의 F/Q/U 여섯 입력 확정 통보 뒤 실제 RGBA를 모두 열고 해시를 대조했다. 호드 F c93db6d90533/Q f9472a3aef49/U017d01f2f11b, 얼라 F8fc484cb345e/Q90e903c76ccb/U3e05071ebc06. 정규 명령 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme <theme>`로 새 stage를 만들고 `devil_redraw_verify.py --theme <theme> --stage <STAGE>`를 실행했다. 최종 호드 STAGE=`horde/stages/paint-hb5jquha`, 얼라=`alliance/stages/paint-unzja2qy`, 각각 생성·격리검사 rc0·218/218. raw=호드 `horde/stages/r43-corner-run-ejdejas6/{build,stage-verify}.log`, 얼라 `alliance/stages/r43-run-2mf5wxqm/{build,stage-verify}.log`.

동일 정상 생성기의 `--theme <theme> --install <STAGE>`로 두 진영을 차례로 적용했다. 설치 raw 마지막 판정은 각각 `checks=220 passed=220 failed=0 actual_Lua_Apply=True game_observed=False`와 `INSTALLED ... Parts=51 Ornaments=6; other themes/Lua untouched; game_observed=False`다. raw는 위 실행 폴더별 install.log이며 얼라 설치 명령 rc0도 직접 확인했다. 각 install-scope.json은 비대상812개 차이0·다른 진영을 포함한 manifest 행 보존true다. 사전114개 제품은 시작 커밋5e77과 동일했고 실제 설치 전 사본은 각 installation.json에 기록됐다.

호드 코너 위상 분기 보완 전후57TGA를 직접 대조해 9개 surround_corner의RGB만 달라지고 다른 부품 바이트 차이0·전체 알파 차이0이었다(`horde/corner-phase-diff.json`). FHD 실제 오른쪽/아랫면 확대와 세 해상도 양끝1:1을 열어 이음과 접합을 확인했다. 원화 위/아래 절삭은 양 진영 모든 preset/side에서0이다. 좌우 크기는 호드55×61/229×73/433×103, 얼라55×61/229×72/433×104, 외벽 alpha≥150 접촉 높이는 호드57/57·69/69·99/99, 얼라57/57·68/68·99/99다. 4px 간격은 매 행 연결되고 UHD 얼라 마지막 둥근 끝행은8열 중7열의 불투명 덩어리로 이어진다. 투명 여백/1알파 접촉으로 통과시키지 않았다.

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme <theme> --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp` → 양쪽 rc0, 각 F/Q/U 전체·UHD 양끝·우하단 실제1:1 저장. raw=호드 위 r43-corner 실행의gameplay.log, 얼라 `horde/stages/r43-final-tests-mk75w0_u/alliance-gameplay.log`. 최종 전체/좌우/우하단을 직접 열어 단일 낮은 어깨·짙은 진영색·은면/가는금선·문양·상태띠를 확인했다. 기둥 몸통과 긴 레일에 끝 장식/다중 밝은 띠가 반복되지 않는다. 게임 배경/예시 내용 합성이며 실게임 관측은 아니다.

새 최종 시험 `python -X utf8 Collection/tools/hud_parts.py --check` → rc0, `part files=660 problems=0 shipped table compared=True`; `python -X utf8 Collection/tests/composition/parts.py` → rc0, `lupa=2.8 cases=18 passed=18 failed=0`; `python -X utf8 Collection/tests/composition/run.py` → rc0, `lupa=2.8 cases=8 passed=8 failed=0`. raw=`horde/stages/r43-final-tests-mk75w0_u/{hud_parts,parts,run}.log`.

추가한 코너 분기는 Devil 기본 경로에 적용되지 않는다. `devil_redraw.py --output <새 격리root>`와 theme 없는 `devil_redraw_verify.py --stage <STAGE>`를 실제 실행→rc0·209/209, 기존 승인54TGA·34기술PNG와 바이트 차이0. 판정 `devil-compatibility-r43.json`, raw=`horde/stages/r43-default-3f39_t8c/{build,verify}.log`. 승인 Devil의 기록·제품은 덮지 않았다.

최종 `delivery-check.json`은 R43/기준5e77·선호9a03를 구별한다. 702제품 경로 중108변경(호드54·얼라54), 지정 밖0·문양6장 보존·다른manifest행동일·독립6소스해시일치다. `r43-vs-previous.json`은 선호9a03 및 반려5e77 각각과 새 여섯 조합을 대조한12레코드이며, 각 기본RGBA/완성/장면PNG의 실제 차이·현재해시와 다섯창/Onyx내부 차이0을 기록했다. 원래 r42-*·과거 finish-diff/compatibility는 보존했다. R42 delivery 원본도 commit과 새 scratch `horde/stages/r43-delivery-zawbzebh/r42-delivery-check.json`에 남겼다. 실제 바뀐 도구는 승인한 corner 분기1줄뿐이며 나머지는 두 진영 제품/해당 등록·기술 결과·index/본기록이다. 총괄의 원화/가이드/비교·계획·다른11테마·Lua·프리셋·실게임 경로 수정, commit/stage/push/helper/삭제는 하지 않았다.


최종 정합 대조: 실제114제품 catalogue/6source/6gameplay/12비교 레코드의 현재 SHA와 각220/220이 맞았다. r42-start 원본 raw-byte 비교는 Git/작업트리 줄바꿈 차이로 실패했고, JSON 파싱 값으로 다시 대조해 r42-start/r42-vs-r41/compatibility-r42·기둥/레일 역사 자료의 내용 차이0을 확인했다. 검사·gameplay도구도 줄바꿈 정규화 후 내용 차이0이다. 임시 `horde/fhd-corner-inspection-4x.png`는 stage 점검 그림이 설치 복사에 포함된 참고물로 최종 전달 필수물은 아니다(삭제 없음).

총괄의 얼라 스터드 국소 보완 통보에 따라 현재 얼라57제품·원화3장·기술 결과를 `alliance/pre-stud-sha256.json`의 새 backup 경로에 보관했다. 새 원화 준비 전 생성/설치는 대기한다. 다음 범위는 실제 R43 sheet의 stud 셀만 교체된 입력→정상 stage→rivet3RGB만 변경/전체알파0/나머지54바이트동일→설치/관련 합성·해시 갱신이다. 호드·코드·다른 영역은 보존한다.


### R43 얼라이언스 최종 스터드 보완

총괄이 같은 원화의 stud 셀에만 새 은빛 돔 RGB를 패킹한 세 입력을 전달했다. 최종 원화는 F85d7720cddaf/Qf156aaf75979/U5b1c6fe53c12이며 위의 얼라8fc4/90e9/3e05는 스터드 전 이력이다. 보관 원화와 실제 대조해 전체 alpha차이0·셀 밖RGBA차이0·바뀐 source픽셀28058/26676/25436을 확인했다. 도구는 추가로 바꾸지 않았다. 정규 `devil_redraw.py --theme alliance`→최종 stage `alliance/stages/paint-3j2619uj`, `devil_redraw_verify.py --theme alliance --stage <STAGE>`→rc0·218/218. 실제57제품과 보관본 대조에서 rivet3장의 RGB만 F52/Q88/U208픽셀 변화, 전체 알파0·나머지54파일 바이트동일(`alliance/stud-finish-diff.json`).

같은 생성기 `--theme alliance --install <STAGE>`→rc0·218/218·실제220/220·비대상812차이0·다른manifest행보존true. 정상 `preview_devil_gameplay.py --theme alliance --capture <위R219>`→rc0, 정규 장면·모바일·해시 갱신. `python -X utf8 Collection/tools/hud_parts.py --check`→rc0·660문제0·shippedTrue. raw/명령 결과는 `alliance/stages/r43-stud-run-g0pm1wku/{build,stage-verify,install,gameplay,hud_parts}.log`다. RGB3장만 변한 후속이므로 앞서 통과한18/18·8/8과 기본Devil209/209를 반복하지 않았다. 최종 UHD 기둥 실제1x/3x·전체를 열어 금빛 평면 대신 은빛 돔, 위/아래 원형 리벳이 재료와 맞는지 확인했다. 검사 발췌는 해당 scratch에만 저장했다.

인계 직전 자체검수1회: 승인한 code1줄과 index 전문·본기록R43절, 실제114제품/6최종source/6gameplay/12대조 레코드의 현재SHA와 두220/220의 정합을 확인했다. `r43-vs-previous.json`의 얼라 source/PNG실차·해시를 최종 스터드판으로 갱신했고 다섯창/Onyx내부 차이는 계속0이다. delivery의702중108변경/문양6보존/지정밖0이 그대로임을 현재 제품에서 재확인했다. 호드 마감과 과거R41/R42자료는 보존했다. 기술 통과이며 미술 최종 승인·실게임 표시/필터링은 미검증으로, 같은 B의 직렬 검수를 기다린다. 커밋/스테이징/삭제/실게임 설치 없음.


## R44–R45 · 스터드 제거와 승인 데빌의 호드 배색

사용자 R44는 얼라이언스 스터드 제거, R45는 얼라 원화/구획 유지·호드는 그 형상의 색 배열만 변경이다. HEAD5e77 및 직전 미커밋R43은 사전 사본과 r44-r45-start.json으로 보존한다. R43의 기존 판정·receipt는 역사로 남기며 새 검증으로 복사하지 않는다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| devil_redraw materials/produce | 입력 소비·호출/피호출·동일규칙: 전문과stud/bbox/extend_post 검색 | 함께 고침. alliance만 stud bbox/scale 건너뛰고 required rivet 전RGBA0. Horde는 승인Devil과 같은 post/foot/위상·입력 위치 사용. Devil 기본은 보존. |
| devil_redraw_verify | 잠근시험·소비자·같은alpha규칙: 전문 | 함께 고침. alliance/rivet만 빈alpha 적극 단언, common-alpha에도 좁은예외·빈값단언. 실제8개 배치 제외 재조립과 전픽셀 동일 검사. |
| 새 Horde 색 처리 보조도구·승인 Devil 원화3/오크 제품 | 입력 생산자·참조/쌍둥이: d4bcae92 바이트 대조·실물/색표본 | 함께 고침=Horde 입력3장·재현 보조도구/측정. 확인만=승인 Devil/Orc는 읽기 전용. source좌표·alpha·질감/명암 위치 보존, 색차만 처리. |
| Alliance 새 원화3/guide/prompt-set | 입력 생산자·계약 | 확인만. master 소유. 기존 소스를 임시 R44 스터드 제거 확인에 쓰고 후속 원화는 통보 뒤 정규 gate. |
| 실제57×2제품/해당manifest행·기술결과/index/log | 생성 사본·등록·사용자 표면 | 함께 갱신. stage 실패는 미설치, 직전 사본/좁은 비대상812 비교 유지. historical JSON/기록은 보존. |
| Lua/geometry/preset·다른11테마·문양6·R43 raw receipts | 불려가는곳·이웃규칙·역사 | 확인만. 좌표/호출계약 그대로, 원형제외는 빈 TGA만. 실제게임 설치/관측·삭제/커밋/스테이징 없음. |

재개 입력: R44–R45 발주·Step94 첫절1–13 전문, 사용자 AGENTS, 현재 생성기1–462·검사기1–227·index1–44와 기존work_log1–137, 선행 두발주문1–81/1–165·관련정책 전문을 현재 세션에서 대조했다. 새 재작화는 총괄, Horde는 지정된 승인Devil 입력에 대한 색 처리만 작업 A가 담당한다.


### R44–R45 실제 실행과 최종 판정

R44는 기존R43 얼라에서 먼저 실행했다. materials/produce의 alliance 전용 분기가 stud bbox·scale를 건너뛰고 required rivet의 캔버스 전체 RGBA를0으로 내보낸다. 검증기의 고정 alpha 예외는 alliance/rivet만이며, 공통alpha에서도 이 예외의 RGBA0을 별도 단언한다. 원형 조건을 다른 테마에서 빼지 않았다. 실제8개 rivet 배치를 제외하고 다시 조립한 그림과 전픽셀이 같다는 검사를3해상도에 추가했다. `devil_redraw.py --theme alliance` 및 `--theme alliance --install .../alliance/stages/paint-fy2xx73p`→rc0·stage224/224·제품226/226. 전후57개 중 rivet3개만RGBA0으로 변하고54개는바이트동일, 직전 불투명 rivet은 새 빈값 조건을 통과하지 못한다(`alliance/r44-stud-removal-diff.json`). raw=`alliance/stages/r44-run-v0t111ip/{build,stage-verify,install}.log`. 이는 새 R45 원화 전 중간 제거 결과다.

호드의 재현 입력은 `tools/make_horde_devil_palette.py`로 만든다. 승인 Devil 원화 F7fa0c013/Qf31a8240/Uf36bf040은현재파일=d4bcae92 바이트 동일이다. 승인오크UHD deck_fill의 실제 표본은(73,5)RGB41/35/32,(2,8)56/48/44,(11,2)187/173/162, deck_joint 적갈은(11,194)76/32/26이다. 현재 오크와 d4bcae92의 해당 두 TGA가 바이트 동일함을 확인했고 재현은 해당 Git판 표본을 읽어 이후 오크 변경에 의존하지 않게 했다. 기존Y명암을 유지하고 표본 색차를 연속 보간하며 기존 면 위치에만 안쪽 적갈을 배정한다. alpha/좌표/질감 위치는 항등이다. 생성 F79493848f8f2/Q51f0091ffdf3/U5f5f9663e1fe는`artwork/faction-redraw/horde/*-paint.png`, 표본·원본/출력해시는`horde/palette-transfer.json`이다. source 명암오차 최대0.496/255는8bit 반올림이며 세 source alpha차이0이다.

호드 패킹은 approved Devil의 post/foot 길이 구성·joint단면위상·corner위상을 그대로 사용한다. `devil_redraw.py --theme horde`→최종stage `horde/stages/paint-b6bmgn2i`, `--theme horde --install <STAGE>`→rc0·stage224/224·제품226/226. raw=`horde/stages/r45-palette-run-bm4qoisf/{palette,build,stage-verify,install}.log`. 초기stage-verify221/221에는 뒤에 추가한 승인Devil대조3개가 아직 없으며 최종224/226과 구별한다. 새 normal gate는 소스3장 알파·해시와 native54제품을 실제 d4bcae92 Devil TGA에 대조한다. 호드의 상태띠162/255 예외를 정확히 제외하면 native알파차이0, 재질 명암위치 상관최소0.999849·최대Y오차2.017/255(`horde/approved-devil-shape.json`)다. 같은색처리도구를 고정표본으로 다시실행→rc0·출력3장바이트동일(`palette-frozen-repeat.log`).

총괄의 최종 얼라 원화는 F1aa2336afb8b/Qe2fdfa63f840/U79f5543d3815이며 실제3원화를 열어 확인했다. 원형 셀은 빈상태여도 bbox를호출하지않는다. `devil_redraw.py --theme alliance` 및 `--theme alliance --install .../alliance/stages/paint-cem9inb1`→rc0·224/224·실제226/226, raw=`alliance/stages/r45-run-wb_71pry/{build,install}.log`. 새stage 세해상도 좌우1x를 열어 독립 남색삼각면 대신두꺼운 은면 받침과 안쪽금선·낮은잎·스터드없음을 확인했다. 새어깨55×62/229×74/433×105·위/아래절삭0, 각4px접점[8,8,8,8]이다. 호드는승인Devil동일55×64·63/229×76/433×108, 기존상단미세마감0·0/1·1/4·3을 그대로따른다. 양테마 protected8영역×3해상도침범0·공식상자초과0·중복0이다.

`preview_devil_gameplay.py --theme <horde|alliance> --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp`→각rc0, F/Q/U·UHD양끝/우하단 갱신. 최종 전체를 실제열어 무스터드얼라·동일Devil재질의호드와 채팅/문양/상태띠를 확인했다. raw=`horde/stages/r45-final-uwxok1fh/{horde-gameplay,alliance-gameplay}.log`. 이는게임배경·예시내용 합성이며 실게임관측이아니다.

같은최종제품의 `python -X utf8 Collection/tools/hud_parts.py --check`→rc0 `part files=660 problems=0 shipped table compared=True`; `Collection/tests/composition/parts.py`→rc0 `lupa=2.8 cases=18 passed=18 failed=0`; `Collection/tests/composition/run.py`→rc0 `lupa=2.8 cases=8 passed=8 failed=0`. raw=`horde/stages/r45-final-uwxok1fh/{hud_parts,parts,run}.log`. 기본인자없는`devil_redraw.py --output <새root>` 및 `devil_redraw_verify.py --stage <새STAGE>`→rc0·212/212, 기존승인54TGA/34PNG바이트동일(`devil-compatibility-r45.json`), raw=`horde/stages/r45-default-vb06g6vr/{build,verify}.log`. 증가한3개는 공통검사의Alliance빈rivet조건이다. 승인Devil실물/기록은덮지않았다.

현재`delivery-check.json`은R44–R45/직전R43사본 기준702제품중108변경(각54)·지정밖0·문양6동일·다른manifest행보존true, 각정상설치812비대상차이0이다. 입력은 호드승인Devil색변환3장+얼라새독립작화3장이므로 신규6작화로표기하지않는다. `r45-vs-r43.json`은실제6조합의 source/PNG해시·실차와 다섯창/Onyx내부RGBA차이0을기록한다. 이전r43이름 JSON과raw판정은R43이력으로보존했다. 복원가능사본은r44-r45-start.json에있다. 현재그림·기록의버전을R45로표시하며 실게임표시/필터링과미술최종승인은후속이다.


R45 자체검수1회 완료. 승인한 변경 단위와 영향 지도, 두 도구의 기존 전문+현재diff, 새 색처리 도구 전문, 현재 index와 본 작업 기록을 직접 대조했다. 읽은 최종 범위: tools/devil_redraw.py 1–471, tools/devil_redraw_verify.py 1–283, tools/make_horde_devil_palette.py 1–113, faction-redraw/index.md 1–49. 실제226/226·660·18/18·8/8·기본212/212 및 현재 제품/입력/전후 JSON의 판정을 구별했다. 같은 B의 직렬 독립검수로 반환한다.


## R46 · 얼라이언스 한 물체 원배율 패킹

사용자가 R45 얼라 외관을 반려했다. 출발HEAD2f8ec068, 대상제품/기존도구는clean이며 총괄의 통제문서·타인기록5개 변경은보존했다. 얼라57제품·기술결과·두도구·공용manifest·일지는 `alliance/r46-start.json`의 새ignored 사본에보존, 전체702제품 시작해시를기록했다. 호드R45·기존 인계JSON과raw 판정은역사로유지한다.

| 곳 | 유형·실제 읽기/검색 | 영향도·처리 |
|---|---|---|
| native-layout/registration·새full-assembly3장 | 입력생산자·schema·같은좌표규칙 | 확인만(master). paint해시등록된preset만사용. 절대좌표를raw정수이동으로등록, 옛atlas/타해상도fallback없음. |
| devil_redraw.produce→alliance_native_pack | 호출/피호출·생성자·쌍둥이:기존471행전문 | 함께고침.Alliance만native분기, 기존renderer/preview/install과고정mask사용.Horde/DevilRGB출력보존. |
| native scanlines/cells·fixed16/crest/end/proposal | 생성사본·재료규칙 | 함께고침. 새원화정수crop1:1,양끝/전체기둥무배율.직선64/256반복·이음정리만허용.하단은surround-bottom/band-visible4/deck-top을한연속단면으로배분. |
| devil_redraw_verify | 소비자·잠근시험·출처표 | 함께고침.Alliance는빈fits우회대신실제native crop좌표/크기/소스해시/무리샘플검사.보호0·알파·무스터드·문양·trueLua gate유지. |
| gameplay·실제Lua/geometry/presets·hud_parts/tests | 읽는쪽·이웃규칙 | 확인/실행만.기존R219정규합성사용,게임코드/좌표수정없음. |
| Alliance정규결과/index/일지/R46receipt | 사용자표면·기술사본 | 함께갱신.R46얼라만현재판정,호드R45자료/전후JSON보존. |
| master원화/guide/provenance·다른12테마 | 범위/보호 | 확인만.어깨source도착전제품미생성.UHD우선scratch실물→master통지→세해상도stage/gate/install. |

재독:사용자AGENTS·R46발주전체/추가schema,Step94 R46절1–15,두발주1–81/1–165,생성기1–471·검사기1–283,index1–49·work_log1–173와지정영향65/실행46/범위83/정독57/Git보호81행원본전문(잘린정독40–49별도보완). native-layout 실제3preset의canvas/half-open box/rail_x640/post_x를데이터로확인했다. 새source는미도착,그림대신가짜입력으로완료하지않는다.


R46 준비 구현: 정규produce의Alliance분기만 `alliance_native_pack`으로 연결했다. source등록paint_sha256 없거나불일치면실패하며옛atlas대신사용하지않는다. native 경로는실제PIL resize호출을일시차단하고(소스패킹안에서만),각정수crop의좌표/원크기/출력크기/1:1RGBA해시를기록한다. 독립양끝·기둥전체·한연속가로단면등17개재질필수label과native규격을검사한다. 빈fits로uniform PASS시키지않는다. 새 `alliance_native_preview.py --preset uhd --capture <R219>`는1preset만새scratch에조립·합성한다. 기본/공식/제안·기존install/실제Lua는재사용한다. 가로단면은stock surround_edge64규격과같은위상으로64native셀을쓰며256band/deck에서4회반복한다. 한단면의b+4+b를기존draw순서에맞춰서나누고중앙1:1발췌도전체2b+4행을보이게했다.

현재실행은py_compile rc0까지이며미술입력이아직미등록이라실제source패킹/제품교체는하지않았다. 총괄이초기UHD단면42px·다음30px를최종으로쓰지말라고통보했고,두예비원본은제작입력으로읽지않았다. 무배율출처/접점·실물판정은합격한등록source도착뒤실행한다.

R46 복구·국소 영향 추가: 현재 AGENTS/발주·추가 메시지, 지정 영향65/실행46/범위83/정독57/Git81행 원본, 두발주1–81/1–165, Step94 R46절1–15, 생성기1–474·검사기1–289·preview1–149·native pack/preview 전문, index1–49·work_log1–끝을 다시 읽었다. 마스크·직선/모서리 등록을 만드는 쪽은 총괄이 확정한 JSON/실물로 확인만, 소비하는 NativeSource/pack/verify는 함께 고친다. F/Q 외곽 L마스크 min-alpha와 SHA를 검증하고 무배율 crop 증거에 반영한다. status는 raw의 실제 불투명 어두운 쇳결을 근거로 RGB 저대비만 정리해 cap·네 발/밑선에 함께 적용하며 전체 fixed alpha는 보존한다. side는 등록 x/y/24·26·32행, corner는 등록 b×b 정수 crop과 접점3px 이내 RGB 이음만 처리한다. 잠근 기존 alpha/접촉/보호/이음 gate와 실제 Lua 소비부는 변경하지 않는다. 이전 UHD smoke17재질·resize0 rc0는 예비 결과이며, 검은 발과 흔들린 side를 확인해 아직 제품에는 쓰지 않았다.

R46 예비 실제 실행: `alliance_native_preview.py --preset uhd --capture <R219>` rc0, `native-uhd-_5_1aha2`는18번째 status-metal 추가 전17재질이며 resize0. 총괄/작업A가 원배율에서 검은 발·side 표본의 굽은 금선·TL 절단을 확인해 제품 미적용. 등록 모서리/side와 상태 RGB 보완 후 같은 명령→`native-uhd-8aj0q2cv` rc0·18재질/resize0, 전체/왼쪽1x를 직접 열었다. 상태 전체/발은 실제 새 원화의 불투명 어두운 쇳결에 중심을 맞춰 RGB 명암만28범위로 줄이고 마지막 줄을 같은 실제 픽셀 RGB로 통일했다. 전체 fixed alpha는 보존하므로162 바탕/255 발의 배경 의존 차이는 남으며 최종receipt에서 검정/흰색 바탕 각각 실측한다. source의 낮은alpha 외부/검정RGB는 실제 불투명 쇳결 정수 셀로 대체하며 연산·원표본은sources에 기록한다.

정규 `devil_redraw.py --theme alliance` 첫stage `paint-_ha94yqv` 생성rc0·검사217/224 rc1(캡/기둥/모서리 RGB이음7항목), 다음 `paint-6rx6uzz9`223/224 rc1(FHD 기둥이음), `paint-8oqt44eq`223/224 rc1(FHD 아래corner). 모두 제품에 쓰지 않았다. 실제 원인은 FHD rail640..704 끝에 source의 다음 기둥/굽은 금선이 들어간 것(하단 같은행 명도폭215)이었다. 총괄이 같은 source의 안정 직선780..844를 rail_x에 등록했다. cap·기둥의 만나는3열과corner 만나는3행/열 안 RGB만 이웃native단면에 맞추고, 짧은side의실제모서리접점1픽셀도같은RGB로이었으며치수/alpha/gate는바꾸지않았다. 마지막예비 `paint-92tj_x8z`는224/224 rc0. F/Q 전체·UHD 전체/왼쪽1x를직접열어한연속은빛받침과금선·5고정창·스터드없음을확인. raw=`alliance/stages/r46-final-ib5y_kti/{build,stage-verify,stage-verify-join,build-sample,stage-verify-sample,build-corner,stage-verify-corner}.log`(중간두 build는도구출력으로확인). 총괄의잎마감최종수정전이므로제품교체대기.

기본호환은새격리root에서실제실행했다. `devil_redraw.py --output <새root/devil>` 및theme없는`devil_redraw_verify.py --stage <STAGE>`→rc0·212/212, 승인54TGA·34PNG바이트동일. 같은Horde격리호출 `--theme horde --output <새root/horde>`/verify→rc0·224/224, 기존57TGA·34PNG바이트동일. raw=`alliance/stages/r46-compat-19buka5q/{devil,horde}-{build,verify}.log`, 판정=`alliance/r46-{devil,horde}-compatibility.json`. 기존두테마정규출력/그림/기록은덮지않았다. 이후고친Alliance전용함수는두경로에서호출되지않는다.

### R46 최종 설치·실측

총괄의 최종 원화 F8273e141e9e9/Q031632cbe8f6/U4ae73baaac7d를 실제 열어 확인했다. 이는사용자미술승인전입력이며2f8ec068의옛제품을재인증한것이아니다. 최종FHD새source에서24행표본을64행반복자산으로만든뒤마지막이24주기의중간에끝나고있어기초검사repeat seam22.8/22.9가실패했다. 해당격리판은제품미적용. 원본좌표/배율그대로두고실제64행자산의양끝도같은소재로wrap마감해수정했다. source의외곽L마스크는F/Q만min-alpha로읽고SHA를검사하며,UHD는원래alpha를쓴다.

최종 명령 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme alliance`→rc0·stage=`alliance/stages/paint-1gicgmxv`. `devil_redraw_verify.py --theme alliance --stage <STAGE>`→rc0·224/224. `devil_redraw.py --theme alliance --install <STAGE>`→rc0·격리224/224·실제제품226/226 `actual_Lua_Apply=True game_observed=False`, `INSTALLED alliance Parts=51 Ornaments=6; other themes/Lua untouched; game_observed=False`. raw=`alliance/stages/r46-final-source-e2z_n_7m/{build,stage-verify,install}.log`. 사전제품복원본=`alliance/stages/before-install-xpcva5ok`, install-scope의812비대상파일변경0·다른manifest행보존true. 예외복원분기는이번정상설치에서작동하지않았다.

최종양끝은55×64/229×76/433×108원배율, 각6면source crop→support RGBA차이0, resize시도0·별도상하trim0.18개native재료의실제정수좌표/크기/RGBA해시·그림/등록/마스크SHA는sources에있다. 기둥몸통은새source와RGB차이0. 중앙단면은같은원화의연속16/20/28행을기존surround-bottom/band-visible4/deck-top에배분한다. 모든4px접촉은좌우매행8불투명픽셀, 외벽접촉높이는60/72/104이며양끝모두같다. actual alpha/보호8영역×3·공식상자/중복/타일/모서리/기둥이음gate를기준완화없이통과했다. 몸통완전투명비율98.3259%/97.1798%/97.2582%다.

`preview_devil_gameplay.py --theme alliance --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp`→rc0·정규3전체+UHD양끝/우하단1:1갱신. 새원화3장·최종UHD전체/양끝/우하단및앞선F/Q전체를직접열어은빛턱/가는금선이한단면으로이어짐,바깥잎마감/무스터드/문양을확인했다. 이는게임배경합성이며실게임관측아니다.

`python -X utf8 Collection/tools/hud_parts.py --check`→rc0 `part files=660 problems=0 shipped table compared=True`; `Collection/tests/composition/parts.py`→rc0 `lupa=2.8 cases=18 passed=18 failed=0`; `Collection/tests/composition/run.py`→rc0 `lupa=2.8 cases=8 passed=8 failed=0`. 같은최종raw폴더의gameplay/hud_parts/parts/run.log에출력을보존했다. 소비부final_runtime.py1–218/hud_parts.py1–269/Composition.lua1–604/parts.py1–886/run.py1–247도전문대조했다. 새도구alliance_native_pack.py1–끝·native_preview.py1–끝·native_receipt.py1–83, 변경된두정규도구/현재index·본R46일지와연계를자체검수1회로확인했다.

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/alliance_native_receipt.py`→rc0 `R46_NATIVE_RECEIPT products 702 changed 51 outside 0 native_presets 3 resampling_attempts 0`. 첫영수증은QHD캔버스32와유효폭20을혼동해post몸통대조가실패했고,원화/제품이아닌검사인덱스를유효폭기준으로고쳐최종실측했다(raw receipt.log/receipt-final.log). r46-native-delivery.json은R46전후만비교하는자료이며정규검사에과거제품영구잠금을넣지않는다. 문양3개·빈rivet3개와다른645제품은바이트동일. 기존R45전후JSON/Horde기술결과·승인Devil제품/기록·다른작업자의통제문서/입력/기록을덮지않았다.

상태띠/발RGB는같은원화불투명쇳결로낮은대비마감,바탕162·발255·끝255를보존했다. 그래서같은RGB라도배경에따른발명도차이는남는다. 실제양옆접점의RGB평균절대차는 fhd 검정mean/max 19.11/19.70, 흰색 73.89/74.37; qhd 검정mean/max 14.46/15.15, 흰색 78.54/78.99; uhd 검정mean/max 16.72/17.15, 흰색 76.28/76.73이다(0–255수치·마지막금속행제외). 이차이를alpha변경이나투명발로감추지않았다. 현재기술통과이며사용자미술승인·실게임필터링/가독성은미검증이다. 작업A는커밋/스테이징/push/helper/삭제/실게임설치없음. 다음은같은B직렬검수다.

R46 인계직전 정합: 생성기474행·검사기289행/새native pack350행·preview50행·receipt83행·현재index63행을 대조했다. catalogue57개 현재 SHA 모두일치, gameplay3개 파일의 현재SHA일치, index누락링크0. 실제r46receipt의702/변경51/범위밖0과226/226이현재제품에맞는다. 외곽mask/등록/그림은총괄소유입력을읽기만했으며직전실패판은ignored scratch에서보존했다. 전체R46자체검수1회결과미해소기술gate없음,고정alpha에따른발잔차·미술승인·실게임관측한계는위에별도기록했다.


## R47 · 바깥 채팅 금선과 상태 본문92

기준9cdd53c5. 기존소유도구·제품clean,총괄계획/Step/대장·타우렌기록과미추적과거자료는보존한다. 전체702제품·원화/등록·narrow비대상·manifest시작해시는alliance/r47-start.json,바꾸기전파일사본은그backup에있다. 기존R46receipt/과거판정은덮지않는다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| native pack caps/fill/joint·같은border/status규칙 | 실제원화/제품·pack전문과status/alpha/caps검색 | 함께고침. straight구간전체를fill등록단면·세계x위상으로잇고native곡선/세로금선은고정b안정수이동. status본문92/끝255, 상태 첫 행부터 기둥 겹침 RGBA 0. |
| devil_redraw_verify | 소비자·잠근시험·동일92규칙: 전문 | 함께고침. chat과statusrow분리,Alliance해당상태영역만frozen예외·합성92/끝255·금선전구간/곡선연결적극검사. 다른테마조건보존. |
| native 등록/각3원화·고정geometry/Composition/runtime | 입력생산자·호출/피호출·같은좌표 | 확인만. 자기해상도raw1:1,확대축소/새미술/원본수정없음. 필요한등록수치만허용. |
| 정상build/install/previews·현재sources/checks/index | 호출측·생성사본·쌍둥이·사용자표면 | 함께재생성. 57중허용부품만변경,설치전후812·다른행보존. gameplay는기존정규호출. |
| r46-native-delivery·과거finish-diff·master통제문서/모바일·다른12테마/Lua | 역사·이웃규칙·범위 | 영향없음/확인만. 과거receipt보존,현재R47별도측정. commit/stage/push/helper/삭제없음. |

읽기:대화AGENTS/현재R47발주·Step94 R47절1–15,지정정독57/영향65/실행46/Git보호81/분업102/검수139행원본전문(잘린검수76–105행별도보완),native pack350행·생성기474행·검사기289행·work_log221행과등록3preset을전문대조했다. 소비부/geometry는고정두께/실제한텍셀배치/status/채팅경계와대조한다. 원인은cap원본가로선의y가source_split기준인데fill하단은별도status_y등록을써1/2/2행어긋나고,UHDouter wall금선이12폭밖에있어chat평탄막으로덮인것이다. 기존3열봉합은전체직선높이불일치를해결하지못하므로교체한다.


### R47 실제 실행·최종 결과

가로 직선은 cap 끝3열 혼합 대신 top/floor의 등록한 전체단면·화면x위상을cap의직선전체에적용했다. 양쪽외벽은동일해상도native원화의왼쪽F49/Q48/U46,오른쪽F1482/Q1479/U1476에서각6/8/12열을무배율로옮겼다. 첫native모서리부분+3px접점혼합만으로는실제금선경로4곳이끊겨247/251이었다(`paint-lg24ws4j`). 총괄이같은쇳면과native금색/명암으로폭안작은1/4원마감을허용한뒤반경3/5/9px곡선으로두단면을연결했다. `paint-u1e5w8nz`248/251·`paint-kct7sflw`250/251은실패판으로미설치. 마지막QHD왼벽의source55열이기존8폭밖에있어y+13한행이끊겼으므로표본을48..56으로정수이동해해결했다. 금색임계치나경계/알파gate는낮추지않았다. 각원화/마스크/등록17파일은시작과동일하다.

초기시안에서deck_joint상하를평균단면으로덮은4줄은총괄이기존기둥곡선보존을지시해제거했다. 최종은상태첫행부터기둥겹침RGBA0이며,그위RGBA는9cdd53c5와세해상도전픽셀차이0이다. 바깥capRGB와status알파이외의다른부품을다시칠하지않았다. 상태재질RGB는fill/caps모두직전과같고본문알파만162→92,끝1행255를보존한다. source.status_finish의이전‘alpha unchanged’문구도RGB마감보존과최종본문92/기둥0계약으로구분했다.

최종 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme alliance`→rc0,STAGE=`alliance/stages/paint-b9s82j3c`. `devil_redraw_verify.py --theme alliance --stage <STAGE>`→rc0 `alliance redraw checks=257 passed=257 failed=0 actual_Lua_Apply=True game_observed=False`. 같은생성기 `--theme alliance --install <STAGE>`→rc0·격리257/257·실제259/259 `INSTALLED alliance Parts=51 Ornaments=6; other themes/Lua untouched; game_observed=False`. raw=`alliance/stages/r47-run-cg1c8zdz/{verify-full-path,install}.log`. 정상설치사본=`alliance/stages/before-install-71n85kw0`. 이번정상설치에서는예외복원분기가작동하지않았다. 작업트리제품반영직후총괄에게통보했다.

새검사는A92의chat/status행을분리하고Alliance의정확한부품·유효폭·상태행만frozen예외로검사한다. common-alpha에서도Alliance deck_fill/deck_joint를그룹예외로두되전체알파를해당상태행만바꾼기준과별도엄격대조한다(나머지영역skip없음). 실제status본문은F40320/Q58880/U103680픽셀모두92,맨끝전체행255이며왼쪽글자영역도92다. joint의상태구간은RGBA전부0이다. 새기준은직전162바탕/255발12부품을모두거부함을전후측정으로확인했다.

각cap직선전체의밝기peak와R−B색차peak행이fill등록표본과오차0이며,바깥세로금선은F168/168·Q192/192·U256/256행양쪽모두보인다. 각모서리와cap+12폭의안쪽3번째열위→벽→아래경로를실제제품의R−B>30/R>60/A255·8이웃으로추적해6/6연결이다. QHD은빛하이라이트만으로통과하지않는다. 새벽/모서리6재질을필수출처검사에추가해현재24개nativecrop좌표/크기/RGBA해시와resize시도0을검사한다. 최종일반 `devil_redraw_verify.py --theme alliance`→rc0·259/259(raw verify-native-final.log).

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme alliance --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp`→rc0,3해상도gameplay전체/UHD양끝/우하단1:1갱신. UHD중성전체및F/Q/U게임배경전체를직접열어바깥금선계단/단절과네발의짙은사각형이없어지고기둥원래곡선/채팅/문양이유지됨을확인했다. 게임갈무리나클라이언트관측은아니다. `Collection/tools/hud_parts.py --check`→rc0 `part files=660 problems=0 shipped table compared=True`; `Collection/tests/composition/parts.py`→rc0 `lupa=2.8 cases=18 passed=18 failed=0`; `Collection/tests/composition/run.py`→rc0 `lupa=2.8 cases=8 passed=8 failed=0`. 모두python -X utf8로실행했고raw는같은scratch의gameplay/hud_parts/parts/run.log다. Devil/Horde격리호환은총괄담당으로정해중복실행하지않았고총괄의결과를작업A자체실행으로세지않는다.

`alliance/r47-frame-status-diff.json`: 실제702제품중deck_fill/caps/joint각3해상도12개만변경,허용영역밖0·나머지690제품동일·812비대상파일동일·manifest값동일. 상태RGB/채팅원색·문양·중간기둥의상태위RGBA·원화/등록17파일·R46역사receipt는보존했다. 총괄소유r47-chat-status.json·모바일비교/통제문서와다른테마/게임/Lua는수정하지않았다. R47전후자료는정규검사를과거버전에영구고정하는gate로쓰지않는다.

자체검수1회:수정전native pack350행/생성기474행/검사기289행·현재diff전체·일지전체221행·index63행,지정정책전문과Step R47절/등록3preset을대조했다. 고정geometry JSON은9313과전값동일,실제소비부final_runtime.py1–218행전문및같은문맥의Composition.lua1–604/parts.py1–886/run.py1–247계약을대조했다. 최종pack439행·verify409행의변경단위/호출·필수출처·정확한mask예외·색차8이웃gate와현재index/본R47기록을확인했다. 실제57제품catalogue현재해시모두일치,입력17파일/역사R46receipt불변,index누락링크0이다. 기술gate미해소0,미술승인·실게임필터링/가독성은미검증. 같은B직렬검수로넘긴다. commit/stage/push/helper/삭제/실게임설치없음.


## R48 · 얼라이언스 상태띠 전체 불투명

사용자 정정에 따라 기준 `cb17659d`의 얼라이언스 상태 본문을 92에서 255로 바꾼다. 상태 첫 행부터 마지막 금속선까지 같은 RGB를 보존하며, 채팅은 (11,20,34,92), 기둥의 상태 겹침은 RGBA 0을 유지한다. 변경 전 소유 경로는 clean이고, 타인의 계획·기록·비교 도구 및 미추적 파일은 보존한다. 도구와 기술 문서의 사전 사본은 `alliance/stages/r48-run-vm70bpi8/`, 제품 복원본은 정상 설치기가 별도로 만든다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| alliance_native_pack.py | 생산자·동일 값: 전문 및 status/alpha 검색 | 함께 고침. fill·양 cap 9장의 유효 상태 영역 알파만 255, RGB 연산과 joint 0은 유지한다. |
| devil_redraw_verify.py | 소비자·잠근 시험·호출/피호출: 전문 및 기대값 검색 | 함께 고침. 해당 상태 행의 고정 알파와 common-alpha 기대값을 255로 바꾸고 기존 Devil의 실제 불투명 검사도 Alliance에 적용한다. 채팅 92 검사는 분리 유지한다. |
| native 원화·등록·9313 마스크 | 입력 생산자·이웃 계약 | 확인만. 그림·정수 좌표·금선·기하·문장·여백은 변경하지 않는다. |
| 정상 build/install/preview와 sources/checks/index | 호출측·생성 사본·쌍둥이·발표 값 | 함께 재생성. 실제 Lua 제품과 기술 그림의 상태 값이 같도록 정상 경로로 갱신한다. |
| R47 진단·receipt·명시된 비교 그림 및 다른 테마 | 역사·경계 | 영향 없음. 과거 자료를 고치지 않고, 기준 Git와 실제 제품의 차이를 별도 실행 출력으로 확인한다. 새 중복 영수증은 만들지 않는다. |

재개 읽기: 대화 AGENTS·R48 발주 전문, Step94 R48절 1–14, 지정 영향 65·실행 검증 46·정독 57·Git 보호 81·분업 102행 정책 전문. native pack 1–439, verify 1–409, 생성기 1–474, gameplay 1–149, 기존 일지 1–255 및 index 1–73을 읽었다. 출력에서 잘린 일지 185–234와 정독 정책은 별도로 보완했다. 기존 정상 설치·렌더 호출은 유지하고 현재 57개 산출 중 9개 알파만 달라지는지 실제로 대조한다.

### R48 실행 결과와 자체검수

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme alliance` → rc0, 새 stage `alliance/stages/paint-69ppb7ib`. 같은 도구 `--theme alliance --install References/codex-appearance/29-theme-decoration/faction-redraw/alliance/stages/paint-69ppb7ib` → rc0, 격리 `checks=257 passed=257 failed=0`, 실제 `checks=259 passed=259 failed=0 actual_Lua_Apply=True game_observed=False`. 제품 적용 직후 총괄에게 알렸다. 실제57개 산출 해시가 catalogue와 일치하며 정상 설치기의 예외 복원은 작동하지 않았다. 사전 제품 사본은 `alliance/stages/before-install-9sgxahr6`다.

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme alliance --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp` → rc0, `complete gameplay-background simulations: fhd-gameplay-sample.png, qhd-gameplay-sample.png, uhd-gameplay-sample.png`. 3종 및 UHD 양끝·우하단 원배율, 정규 gameplay-preview.json 갱신 직후 총괄에게 경로를 알렸다. 이는 제품의 Lua 배치와 예시 내용을 합성한 그림이며 실게임 관측이 아니다.

필수 명령 `python -X utf8 Collection/tools/hud_parts.py --check` → rc0 `part files=660 problems=0 shipped table compared=True`; `python -X utf8 Collection/tests/composition/parts.py` → rc0 `lupa=2.8 cases=18 passed=18 failed=0`; `python -X utf8 Collection/tests/composition/run.py` → rc0 `lupa=2.8 cases=8 passed=8 failed=0`. 원 출력은 `alliance/stages/r48-run-vm70bpi8/{build,install,gameplay,hud_parts,parts,run}.log`에 있다.

실제 전후 대조 명령 `python -X utf8 References/codex-appearance/29-theme-decoration/faction-redraw/alliance/stages/r48-run-vm70bpi8/scope.py` → rc0: `R48_DIFF products 702 changed 9 unchanged 693 RGB_diff 0 outside_alpha_diff 0 legacy_rejected 9 protected 812 protected_changed 0`. 기준 Git의 기존9장은 새 불투명 조건을 거부함도 확인했다. FHD/QHD/UHD 상태 직사각형은 각각42240/61440/107520픽셀 모두255이며 검정·흰 배경 차이0이다. 마지막 금속선은 이미255여서 실제 변경은 본문 알파92→255뿐이다. 채팅9곳 원색92·joint 상태 RGBA0·금선6경로·모서리·문양 검사는 정상 gate로 확인했다. 첫 보조 대조는 역사 Composition까지 포함한855개를702개와 잘못 비교해 멈췄고, 실제 Parts/Ornaments로 범위를 바로잡았다. 수정 명령의 utf8-sig 인코딩명도 utf-8-sig로 고쳤다. 기록 쓰기의 절대·상대 경로 혼합 오류는 경로 표기만 고쳐 다시 기록했다. 제품 오류나 추가 수정은 없었다. 최종 원 출력은 같은 scratch의 scope-final.log다.

자체검수1회: 두 도구의 최종 diff와 호출 분기, 현재 index·본 R48 기록 및 sources/checks의 현재 값을 대조했다. 생성기는 상태 알파와 설명 값만 바꾸며 RGB 연산은 그대로다. 검사기는 Alliance의 정확한 상태 행만255로 기대하고 joint0·채팅92와 나머지 고정 마스크를 유지한다. FHD/QHD 전체와 UHD 우하단1:1을 직접 열어 상태띠가 배경 없이 채워지고 금선·반투명 채팅·문양이 보존됨을 확인했다. R47 진단·영수증과 명시된 비교 그림, R46 receipt는 수정하지 않았다. 현재 미해소 기술 gate는 없다. 다른 테마·게임/Lua·원화·상위 문서·총괄 비교 파일 수정, 커밋·스테이징·push·helper·삭제는 하지 않았다. 다음은 같은 B의 직렬 검수다.


## R49 · 상태띠에 같은 은빛 금속 재질

기준 `d95df57b`. 사용자 지적에 따라 상태띠만 바로 위 프레임과 같은 닳은 은빛 면·가로결로 바꾼다. 알파255, 채팅92, 금선·문장·기둥의 상태 RGBA0은 고정한다. 시작 때 소유 경로는 clean이며 다른 사람의 통제문서와 미추적 자료는 보존한다. 원화 세 장과 Claude477 원화, 총괄의 baseline.png를 직접 열어 금속색·하단 챔퍼의 가로 마모를 확인했다. 기존 어두운8행 중앙값/64반복/대비28 압축은 상태띠에서 교체한다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| native pack 상태 재질·flat | 생산자·동일값·피호출: 전문/현재 diff 및 period/status/flat 검색 | 함께 고침. 각자 새 원화의 은빛256열 원배율 표면을 상태 전용 주기로 쓴다. 위 ribbon의 기존 shadow RGB는 상태 재질과 분리해 보존한다. |
| verifier 및 native 출처 기록 | 소비자·잠근 시험: 전문과 상태/반복/alpha 사용처 | 함께 고침. 256열 상태 출처·이음·실제 합성 전폭255·대비40을 검사한다. 과거 판 영구 잠금은 넣지 않는다. |
| 새 R46 그림·등록·고정mask | 입력 생산자·쌍둥이·이웃 계약 | 확인만. 원화·배율·좌표·알파·금선·부품 이름 그대로, 같은 해상도의 실제 쇳결만 쓴다. |
| 정상 build/install/gameplay·sources/checks·index | 호출측·파생 사본·사용자 표면 | 함께 갱신. 기존 진입점과 제품 실제 Lua 배치로 재생성한다. |
| R46–R48 receipt/비교·master 문서와 비교도구·다른 제품 | 역사·보호 경계 | 확인만. 9개 상태 RGB 밖은 기준판과 동일, 알파는 전부 동일하게 대조한다. 새 종합 영수증과 상태 카드는 총괄 소유다. |

읽기: R49 발주·추가 실물 지적과 Step94 R49절1–14, master R49절1–4·세부 R49절1–4·대장R49행57, 두 발주문1–81/1–165를 읽었다(발주29의 잘린75–102행 별도 보완). 앞서 같은 세션에서 전문 읽은 지정 정책65/46/57/81/102행, native pack439·verify407·정규 생성474·gameplay149행, 기존 일지와 현재 index 전문을 이번 변경 목록과 다시 대조했다. 상태와 rail의 별도 주기·cap 위상·band shadow 소비를 확인했다.

### R49 실제 실행·최종 결과

첫 stage `paint-ezq1kyqc`는260/260·실제262/262로 정상 적용했지만, 총괄이 글자 뒤의 밝은 면에서 대비가 낮음을 실측했다. 외관과 기술 통과를 구별하고 같은 A가 보완했다. 최종은 native 중간면에서 Y≈82인 실제 RGB 표본 F(116,678)=85/81/79, Q(317,707)=92/79/72, U(104,795)=86/81/77을 고른다. 원본의 색차·256열 가로 마모는 남기고 글자 행은 그늘진 은면, 여유 모서리는 은빛 반사로 마감한다. 전체 밝기배율이나 어두운8행 타일은 쓰지 않는다. 최하단 행은 실제 은판 F676/Q706/U791행을 무배율로 가져오며 256열 이음만 마감했다. 금색 새 줄은 만들지 않았다.

소스 사각형은 F[100,674,356,690], Q[100,705,356,727], U[100,784,356,811]다. 가로256열은 고유한 실제 원화 픽셀이고, 높이 부족6/2/1행은 native 가운데 행만 정수 반복한다. 위·아래 끝은 한 번이며 최종 reflection 행과 native_row_indices가 실제 처리와 같도록 정리했다. 모든 패킹 resize 시도0, 필수 native 출처는23개다. rail 주기64는 다른 부품에서 계속 쓰므로 보존하고 상태는 별도256주기·화면 x 위상으로 fill/cap 전체를 맞춘다. 불필요해진 cap phase 한 줄은 제거했다. 기존 band shadow RGB F53/53/52·Q37/38/37·U48/46/44를 분리 보존했으며 실제 위 band 제품 바이트 차이0이다.

최종 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme alliance` → rc0, stage `alliance/stages/paint-fn1u_7wv`. 같은 도구 `--theme alliance --install References/codex-appearance/29-theme-decoration/faction-redraw/alliance/stages/paint-fn1u_7wv` → rc0, 격리 `checks=260 passed=260 failed=0`·실제 `checks=262 passed=262 failed=0 actual_Lua_Apply=True game_observed=False`, `INSTALLED alliance Parts=51 Ornaments=6; other themes/Lua untouched; game_observed=False`. 마지막 재생성은 scanline 출처의 최하단 인덱스 표시만 바로잡았고 보완판과 실제57TGA는 동일하다. 정상 설치 사전 사본은 `alliance/stages/before-install-n49ulhr1`이다.

일반 장면 명령 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme alliance --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp` → rc0. F/Q/U gameplay-sample과 UHD 양끝·우하단1:1, gameplay-preview.json을 갱신하고 제품/견본 반영 때 총괄에게 즉시 알렸다. 첫 디버그 status-inspect.png가 stage 복사에 따라 정규 폴더로 들어갔으므로, 총괄 지시에 따라 이번 실행의 한 장만 own scratch `status-inspect-from-regular.png`로 옮겼다. 다음 stage에는 디버그 PNG를 넣지 않았다. 과거 자료 정리·삭제는 없었다.

필수 명령 `python -X utf8 Collection/tools/hud_parts.py --check` → rc0 `part files=660 problems=0 shipped table compared=True`; `python -X utf8 Collection/tests/composition/parts.py` → rc0 `lupa=2.8 cases=18 passed=18 failed=0`; `python -X utf8 Collection/tests/composition/run.py` → rc0 `lupa=2.8 cases=8 passed=8 failed=0`. 원 출력은 `alliance/stages/r49-run-qa1wzlxj/{build-final,install-final,gameplay-final,hud_parts,parts,run}.log`다. 가독성 보완판의 제품은 이 시험 때와 최종 설치 때 동일하다.

보조 대조 `python -X utf8 References/codex-appearance/29-theme-decoration/faction-redraw/alliance/stages/r49-run-qa1wzlxj/scope.py` → rc0 `R49_DIFF products702 changed9 other693_same alpha_diff0 status_outside_RGBA_diff0 black_white_diff0 protected812_changed0 history_preserved`. 원 출력 scope.log. 기존 R46–R48 receipt/비교 자료를 재작성하지 않았고 신규 r49-status-material.json·모바일 카드·상위 문서는 총괄 소유로 건드리지 않았다.

최종 본문 명도 폭 F34.028/Q32.056/U33.376≤40. 실제 예시 글자 #E1D9CB의 glyph 픽셀 대비 최소4.827/5.075/4.985, 하위5%4.972/5.220/5.111, 중앙값5.564/5.559/5.579다. 검사에는 최소4.5 조건을 포함했다. 상태 가로 마모 RMS4.416/3.327/4.313, 64열 이동 차이4.329/3.707/5.352로 옛64열 반복과 다르다. 실제 cap/타일/부분 끝 이음 최대1.152/1.292/1.190≤허용10.121/10.222/9.881. 채팅9곳·기둥 상태0·상태 전폭255·금선6경로와 나머지 고정 검사는 유지했다.

자체검수1회: 소유 두 도구의 최종 diff·호출/반환·native 출처와 실제23개 재료를 대조하고 현재 index/본 R49 기록·catalogue57해시·sources/checks의 실제 상태를 확인했다. FHD 전체·UHD 우하단1:1 및 글자 아래 원배율을 직접 열어 금속 마모와 반사·읽히는 글자, 채팅/금선/문양 보존을 확인했다. 같은 그림의 기하·알파와 다른 테마/게임/Lua는 고치지 않았다. 남은 기술 gate 실패는 없으며 미술 확정과 실게임 글꼴/필터링·가독성은 미검증이다. 커밋·스테이징·push·helper·삭제·외부 설치 없음. 같은 B의 직렬 검수로 넘긴다.

 
## 2026-12-02 Horde longitudinal composition correction · implementation unit
 
Scope: Horde only; same shared worktree, no git writes, cleanup, index/theme-done edits, other-theme product edits, or game installation. Root owns independent review and final acceptance. Existing local outputs and modified inputs are preserved in a fresh OS scratch before editing. Scratch: C:\Users\lksz1\AppData\Local\Temp\rf27-redraw-3a228ffee628\horde-implementation-7ce0937597b3d7be618d1408086e9cf7.
 
Read input ranges: supplied active AGENTS and this unit brief/messages in full; appearance-30-theme-redraw-spec.md 1–290; appearance-30-review-round1.md 1–82; horde-r3-wrong/NOTE.md 1–5 and both rejected images; faction-redraw/work_log.md 1–315; change-control SKILL.md 1–23, file-reading SKILL.md 1–20, project-scaffold SKILL.md 1–81; original policies impact 1–65, scope 1–83, runtime 1–46, full-file-read 1–57, workspace-git-safety 1–81, code-comment policy in full; banned_lexicon.json in full. Truncated combined policy output was re-read separately. Source/packing reads: horde_redraw.py 1–6, horde_redraw_verify.py 1–8, split_weapon_redraw.py 1–239, native_redraw.py 1–462 (369–462 read separately), native_paint.py 1–301, native_redraw_verify.py 1–559, weapon_cutouts.py in full, status_strip_check.py in full, final_runtime.py 1–218, hud_parts.py 1–269, preview_devil_gameplay.py 1–149, Composition.lua 1–604, composition/parts.py 1–886, composition/run.py 1–247. Existing scratch sitecustomize.py read in full before using its inherited-ACL temp allocator. Data reads: weapon registration all Doomhammer fields and SHA256 values; all three Horde round2 cell sidecars; registered round1/round2 source sheets visually opened for all presets; upper/lower source halves opened. Machine search: split_weapon, round2-sources, load_weapon, longitudinal, section-6, art regression across local tools and composition tests.
 
| Place | Type / locating method | Impact | Reason |
|---|---|---|---|
| split_weapon_redraw.pack_split_preset + horde_redraw entrypoint | callers / callees; full source and theme/split search | change together | Route Horde through a dedicated crop/scale/placement packer; keep Alliance path unchanged. |
| Codex/weapons/registration.json Doomhammer split_axis; upper/lower files | same rule / input producer; full registration + weapon_cutouts source + source pixels | change registration only; confirm pixels | Default Horde must select exact upper/lower crops, with lower rotated 180 degrees. Whole and four stored halves stay intact. |
| Horde round1/round2 paintings and cell sidecars | input producers / preset-specific source | confirm only | Reuse actual same-preset painted cloth/knots and rail pixels, remove broad socket by masks/crops; no generated weapon, repaint, flip, or recolor. |
| Horde end TGA, band caps, joins, manifest Horde entry | generated copies / native packing and placement consumers | regenerate together | End must retain complete visible source head; outer FHD handle alone may viewport-clip. Keep frozen ribbon/metal alpha and §4 geometry. |
| horde_redraw_verify + native_redraw_verify.run(additional_checks) | locked tests / consumers; full source | extend Horde wrapper only | Measure exact transformed source pixels through packed ends/joins, frame/cut-face distance, banner/head separation, actual visible crop, plus every existing §7 measurement. |
| final_runtime, Composition.lua, hud_parts, composition tests, geometry | readers / callees / same numeric contract | confirm and execute only | Native integer placement and fixed bounds remain; run actual Lua Apply and prescribed §6 tests. |
| Alliance/Devil/Orc/Tauren and other themes; shared manifest other keys | twin/neighbor outputs, full source branch inspection + before hashes | confirm only | No non-Horde product writes. Existing historical records unchanged. |
| Horde sources/checks/status/placement/diff/previews + this log | generated evidence / user surface | regenerate/append | Attribute only actual commands and measured rows; root owns final index and acceptance. |
 
Physical constraint measured before edit: target scale 30/40/60 over max half height 124 yields complete source sizes 130x30, 173x40, 260x60; FHD span is only 55px. Outer handle viewport cropping is required. Original inner tip is a pointed wedge with only 1–2 opaque pixels in its furthest columns; do not flatten/crop the head to manufacture a rectangular contact. Source weapon-tip and painted rail contacts will be reported separately.
