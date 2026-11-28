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
