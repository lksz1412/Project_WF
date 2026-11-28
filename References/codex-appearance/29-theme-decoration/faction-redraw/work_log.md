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
