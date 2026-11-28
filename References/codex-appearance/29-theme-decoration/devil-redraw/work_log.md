# 데빌 새 회화 부품 작업

2026-11-28 · 작업 A. 출발 HEAD `0b1e6030a60914bcfd7c2873685ad3c1230bcdfd`. 제품은 새 원화의 격리 생성·검사 뒤에만 교체한다. 미술 승인·게임 확인은 미완이며 기술 검사와 구분한다. 커밋·스테이지·삭제는 하지 않는다.

## 변경과 영향 지도

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| tools/devil_redraw*.py, devil-redraw/ | 새 패킹·검사·실행 진입점 | 함께 작성. RGB 입력은 해당 해상도 새 paint 하나뿐. |
| Themes/devil/Parts, Ornaments | 실제 Lua 소비 TGA, 필수 16×3와 end 2×3 | 함께 교체. Git 9313a13a는 알파만 읽는다. |
| ornaments.json devil 행 | 장식 소비자·같은 좌표/크기 | 함께 갱신. 나머지 행의 구조 비교, 보존. |
| artwork/devil-redraw/* | 입력 생산자: master가 별도 작화·가이드 생성 | 확인만. 해상도별 독립 해시·셀·실루엣 확인. |
| geometry.json, Composition.lua, final_runtime.py, hud_parts.py, composition/{parts,run}.py | 호출·피호출, 출력 파싱, 잠근 시험, 같은 치수 | 확인만. 실제 Apply→TGA 재독→합성→정규 시험. |
| 이전 devil-native-fit 및 구원화/목업 | 이웃 결정·역사 기록·쌍둥이 경로 검색 | 보존. 코드 계약 참고만, RGB 입력 금지. 새 산출 경로 분리. |
| 다른 12테마·Lua·프리셋·원천 | 범위 경계 | 확인만. 실행 전후 SHA-256 대조. 타우렌 기존 수정은 출발 상태로 취급. |

검색 범위는 29/tools·제품 Composition·composition 시험이며 `devil`, `Ornaments`, `band_cap`, `ribbon`, `status`, `surround`의 소비 경로를 대조했다. 기존 기록을 현행 규칙에 맞춰 고치지 않는다. 새 코드의 호출자는 자체 CLI와 배경 선택 render_scene API, 피호출자는 Pillow·numpy·hud_parts와 실제 final_runtime.runtime이다.

## 읽은 근거

- 사용자 AGENTS 본문 전체 및 이번 발주·추가 메시지 전체.
- 지정 원본 정책 change_impact_analysis 1–65, post_edit_runtime_verification 1–46, code_ownership_scope 1–83, full_file_read_required 1–57. 긴 합본 출력에서 잘린 ownership은 별도 전문을 다시 읽었다.
- 현재 마스터 플랜 1–끝(1–110/111–끝), Phase34.2 세부계획 1–끝. 두 발주문 reference-paths 1–81 및 appearance29 1–165(출력 구간 결합).
- Composition.lua 1–604(1–310/311–604), hud_parts.py 1–269, final_runtime.py 1–218, composition/parts.py 1–886(1–300/301–600/601–886), composition/run.py 1–247. 실제 알려진 파일 목록을 만드는 build.py 1–391도 읽었다.
- devil_native_fit.py 1–186은 코드 계약 참고만. 그 master()/frozen RGB 경로는 새 도구에서 사용하지 않는다.
- 새 fhd/qhd/uhd paint 3장을 각각 직접 열어 양쪽 방향과 독립 비율·하단 재질 셀 확인. FHD 세로형, QHD/UHD 낮은 곡선형. 잔여 저알파 배경은 기술 매트로 제거한다.

## 실행 범위와 판정

출발 시점: 새 도구 작성 전. 기본 부품 / 공식 end 모형 / 추가 연결 제안까지의 완성 모형을 분리한다. QHD 15px·UHD 113px는 공식 end 밖 연결 제안이며 게임 코드가 그린다고 표시하지 않는다. 배경·게임 밀도 합성은 master 담당, 작업 A는 중성 밝고 어두운 배경과 실제 버튼 합성 담당.

## 격리 생성과 교체 전 검사

`python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py` → rc=0, 최신 격리 경로 `stages/paint-58basj96`. `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py --stage References/codex-appearance/29-theme-decoration/devil-redraw/stages/paint-58basj96` → rc=0, `checks=172 passed=172 failed=0 actual_Lua_Apply=True game_observed=False`.

첫 격리 실행의 재질 셀 비등비 resize를 master가 지적했다. 제품 교체 전에 해당 경로를 제거했다. 현재 rail/status는 두께 기준 등비 축소→중앙 native 64px crop→반복 끝 재질 혼합, post는 폭 기준 등비 축소→양 끝면 보존→자체 몸통 반복, stud는 정사각 중앙 crop→등비 축소다. `sources.json/materials/fits`에 축척·실제 크기·반올림 오차를 기록하며 3해상도 모두 오차 ≤0.5px를 검사했다. 지원체는 등비 축소 후 상단 가장자리 최대4px만 마감한다. 옛 그림 RGB는 입력에 없다.

첫 검사 실패는 기록으로 보존한다: 초기 지오메트리 alpha150 대신 실제 강한 실루엣 alpha220으로 bbox 선택, alpha0 RGB를 0으로 정리, cap 고정 영역은 발주문대로 맨 아래 금속줄(자유 cap의 이전 ribbon alpha255를 고정으로 오인하지 않음), 둥근 모서리의 마지막 AA 한 픽셀 대신 4px 간격을 통과하는 연결된 alpha≥150 덩어리를 측정하도록 수정. aux 검사에서는 실제 기존 surround와 겹치는 하단2/4px만 별도로 제외하며 새 지원체의 aux/outer 침범은 0px로 계속 검사한다. 이전 격리판은 교체하지 않고 남겼다.

원배율 자체 확인: 최신 FHD 전체 및 UHD 양끝·전체를 열었다. 어깨가 화면 양끝에서 시작해 실제 단축바 바깥면에 맞닿고 채팅 윗틀로 연결된다. 빈 pet 상자를 새로 그리지 않는다. 제품 교체를 진행한다.

## 제품 교체와 최종 실행

- `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --install References/codex-appearance/29-theme-decoration/devil-redraw/stages/paint-58basj96` → rc=0. 단계 검사179/179, 실제 제품 검사181/181, `INSTALLED Devil Parts=48 Ornaments=6; other themes/Lua untouched; game_observed=False`.
- `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py` → rc=0, `Devil redraw checks=181 passed=181 failed=0 actual_Lua_Apply=True game_observed=False`. 마지막 수정은 모서리 이음의 주변 차이를 실제 맞닿은 가로/세로 변에서 각각 재는 검사뿐이며 부품 RGB·알파는 바뀌지 않았다.
- `python -X utf8 Collection/tools/hud_parts.py --check` → rc=0, `part files=660 problems=0 shipped table compared=True`.
- `python -X utf8 Collection/tests/composition/parts.py` → rc=0, `lupa=2.8 cases=18 passed=18 failed=0`.
- `python -X utf8 Collection/tests/composition/run.py` → rc=0, `lupa=2.8 cases=8 passed=8 failed=0`.

정규 세 시험 원 출력은 OS scratch `devil-redraw-tests-rr8k0xns/{hud_parts,parts,run}.log`에 두었다. 위 판정 줄을 영구 근거로 남긴다. 자체 검사 상세는 `checks.json`이며 과거 테스트 출력을 새 실행으로 사용하지 않았다. 제품 해시 54개는 생성물과 동일하고 다른 테마·Lua·프리셋 812개 차이는 0, 공용 manifest의 나머지4개 테마 행도 같다.

교체 사본은 ignored `stages/before-install-ljrm3l_g`에 보존했다. 설치 도중 예외가 나면 같은 전용 가지의 기존54장·공용 manifest를 이 사본으로 복원하고 실패를 반환하도록 했다. 정상 교체 경로는 실제 실행했으며 예외 복원 분기는 이번에 실행되지 않았다. `/stages/`만 새 `.gitignore`로 제외했다. 삭제·스테이지·커밋·게임 설치 없음.

최종 새 코드 전문 확인: devil_redraw.py 1–364(1–190/191–363 뒤 모바일 라벨 1줄 추가 확인), devil_redraw_verify.py 1–183(1–95/96–179 뒤 국소 변경+호출 구동 확인). `rg -l 'Ornaments|band_cap|ribbon|surround'`를 29/tools·composition 시험·Composition.lua에 실행해 연결 경로를 다시 확인했다. 부모 소유 `make_devil_paint_guides.py`, `preview_devil_gameplay.py`, 공용 index·현재 계획·원화 파일과 타우렌 기존 수정은 편집하지 않았다.

최신 원배율 자체 확인은 FHD 어두운 전체, QHD 양끝, UHD 어두운 전체·양끝·밝은 전체다. 삼각 배경 없이 실제 버튼과 새 금속이 보인다. 기본/공식/연결 제안의 상태 구분을 index에 적었다. 사용자 미술 승인·게임 관측은 미완이며 다음은 같은 검수 B의 독립 검토다.

마지막 모바일 표기만 FHD `공식 end`, QHD·UHD `제안 포함`으로 구분해 실제 `devil_redraw.previews(APPEARANCE,HERE)`를 다시 실행했다(rc=0, 세 PREVIEW 경로 출력). 부품·source·manifest·고정 알파·검사 대상 픽셀은 바뀌지 않았다. 원배율 설명이 320px 모바일 카드 폭 안에 들어가도록 짧게 표시했다.

## R33 · 채팅 바탕 국소 수정

2026-11-28 · 출발 HEAD `88d47a8298b1db481a82f605c3bd9d521517ca21`. 제품·소유 도구는 clean이며 master의 계획/대장, 타우렌 작업기록 및 기존 미추적물은 보존한다. 기존9개 바닥 TGA의 alpha92 픽셀은 FHD RGB(32,32,32), QHD(33,33,33), UHD(34,33,33)였으며 9313a13a 알파 차이는 모두0이다. 사용자는 채팅창에 옅게 색이 깔리는 반투명 바탕을 요청했다. 같은 장면을 비교한 총괄이 정확한 쇳빛 #625E5B=(98,94,91)를 골랐고, 오크와 같은 불투명도 92/255를 적용했다.

| 연결된 곳 | 유형·찾는 방법 | 영향도·처리 |
|---|---|---|
| produce()의 deck_fill/deck_cap RGB | 같은 값·규칙: flat/alpha92/바닥 검색, 생성 함수 전문 | 함께 고침. 기존 status에서 추출하는 flat과 band ribbon은 유지하고 바닥 alpha92에만 별도 지정색. |
| devil_redraw_verify.py | 파싱·잠근 검사·호출자: TGA 재독→actual_layer→검사 전문 | 함께 고침. 지정색 검사·88d47a82 대비54개 제품의 제한된9개만 변경되는 회귀 검사를 추가. |
| 새 paint·frozen_alpha·geometry·actual Lua | 입력 생산자/피호출자: 기존 계약과 현재 실제 출력 대조 | 확인만. 새 이미지·마스크·좌표·시그니처 변경 없음. |
| 기본/공식/완성 PNG, sources·해시·checks, 작업 index | 생성 사본·소비 표면 | 함께 재생성. master 소유 gameplay/비교 PNG는 손대지 않음. |
| 다른45개 Devil 제품, 다른12종, Lua/프리셋, 공용 manifest | 경계·이웃 규칙·쌍둥이 | 확인만. 바이트/픽셀 대조. 다른 색 지정 사본은 없음(도구2개·작업 index에서 flat/92/625E5B 검색). |
| 기존 work_log 이력·상위 index·master 계획/대장 | 기록/참조 | 과거 이력 보존, 현재 절만 추가. 상위 index와 계획/대장은 읽기만. |

새 작업 읽기: 이번 발주 전체; 현재 마스터·세부계획 각1–20(R33 지시 부분 지정 읽기), appearance29 1–165(1–68/69–165), 현재 도구 devil_redraw.py 1–364(1–195/196–364)·verify.py 1–182, 이 work_log 1–58과 작업 index 1–43, 상위 index 전체(오크 #1A0F0B·alpha92 포함). 지정 영향 정책1–65·실행검증1–46·전문정독1–57·git safety 전문을 읽었다. 잘린 합본 출력의 실행검증·git safety는 따로 전문을 다시 열었다. 원본9313 알파와 실제9개 TGA를 직접 재독했다.

R33 정규 실행: `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py` → rc=0, 새 격리 `stages/paint-7occ1l81`; 같은 도구 `--install References/codex-appearance/29-theme-decoration/devil-redraw/stages/paint-7occ1l81` → rc=0, 실제 제품 검사201/201 후 설치 완료. 설치 직후 master에게 canonical 경로와 상태를 알렸다. RGB 변경은9개 TGA의 기존alpha92 총256464픽셀뿐이다. 다른45개 Devil 제품·전체54개 alpha·허용 mask 밖 RGB 차이는0이며 다른12테마·Lua·프리셋 hash 차이0이다. ribbon의 기존 flat 추출과 상태띠·테두리·기둥·코너·장식·배치·원화는 유지했다. 실제 세 채팅의 전체 픽셀 수는 창당 FHD 76500 / QHD 125216 / UHD 260120이며 모두 RGBA(98,94,91,92)다. UHD 중성 어두운 전체를 직접 열어 바탕이 옅게 깔리고 기존 금속과 좌표가 유지되는 모습 확인했다.

master 후속에 따라 과거판을 영구 고정하는2개 비교는 일반 verify에서 제거하고 `chat-tint-diff.json`에 기준 전체리비전과 측정값을 보존했다. 작업 당시 전후 검사 진입은 위 설치 명령이었으며, 당시 검사 코드·판정과 Git 기준을 이 이력으로 남긴다. 기존9개 색은 신규 타깃 검사에 모두 실패함을 확인했고, 현재9개 지정색+실제9개 채팅창 검사18개는 일반 검증에 유지한다. 코드의 새 if·변수 선언은 줄을 분리해 표시했다. 이 후속은 검사/표시 변경뿐이라 그림은 다시 생성하지 않았다.

최종 실행: `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py` → rc=0, `Devil redraw checks=199 passed=199 failed=0 actual_Lua_Apply=True game_observed=False`; `python -X utf8 Collection/tools/hud_parts.py --check` → rc=0, `part files=660 problems=0 shipped table compared=True`. 원 출력은 새 OS scratch `devil-r33-final-r7i29q3l/{verify,hud_parts}.log`. 무관한18/8 시험은 반복하지 않았다. master 소유 gameplay·비교 PNG·상위 index·계획/대장과 타우렌 파일 미편집. 삭제·stage·commit·push·게임 변경 없음. 다음은 동일 B의 국소 재검이다.

## R34 · 원본 검정 계열 채팅 바탕

출발 HEAD `951b9c4c376236be74473ea026dd0dcf7276d4a9`. 사용자는 원본처럼 검정 계열 반투명 바탕을 요청했고, 총괄이 원래 채팅 면에서 RGB(17,19,20)를 골랐다. 작업 A는 그 값만 상수에 반영하며 9313a13a의 alpha92를 유지한다. 직접 읽은 477eb062의 FHD/QHD/UHD 각 Composition deck에서 중심 (231,256)·(690,256)의33×33 표본 전체는 (17,19,20,200), (1812,256)은 (18,18,20,208)로 확인했다. 옛 RGB 이미지를 재료로 이식하지 않는다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| CHAT_BACKGROUND→produce() | 같은 값·호출·피호출: 도구 전문+CHAT_BACKGROUND/flat/alpha92 검색 | 함께 고침. 상수만(17,19,20), 기존 ribbon flat과 다른 분기 유지. |
| 정규 verify→실제 Lua layer→부품 재독 | 소비자·잠근 시험: 검사 전문 | 확인만. 상수를 읽는 지정색9개·실제 채팅9개 검사가 새 값과 옛 색 거부를 확인함. 검사 코드 변경 없음. |
| 새 paint·geometry·Git9313 마스크 | 입력 생산자·이웃 규칙 | 확인만. 원화·형상·알파·좌표 불변. |
| 실제9개 TGA·기술 PNG·sources/해시/checks·작업 index | 생성 사본·표면 | 재생성. 전용가지 제품만, master gameplay/비교그림은 제외. |
| R33 JSON/비교 PNG·다른45개 Devil 제품·다른테마·Lua/프리셋/등록 | 과거 기록·경계·쌍둥이 | 보존·실측. R34 전후 대조는 chat-black-diff.json에만 남기며 과거판을 일반 검사에 고정하지 않음. |

새 작업 읽기: 발주 전체, 현재 두 계획의 R34 윗부분 각1–18, appearance29 1–165(1–68/69–165), devil_redraw.py 1–368(1–195/196–368), verify.py 1–193(1–90/91–193), 자신의 index·work_log 전문. 지정 영향·실행검증·전문정독·git 안전·범위 정책은 같은 세션에서 읽은 원본을 계속 적용했고 범위 원본1–83을 다시 읽었다. 477 원본 표본9개 및 R33 보존 파일 두 개의 SHA를 직접 확인했다. master의 수정 문서·타우렌 기존 수정과 미추적물은 보존한다.

정규 실행 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py` → rc=0, 새 `stages/paint-413_ncns`; 동일 도구 `--install References/codex-appearance/29-theme-decoration/devil-redraw/stages/paint-413_ncns` → rc=0, 격리197/197·실제 제품199/199, `INSTALLED Devil Parts=48 Ornaments=6; other themes/Lua untouched; game_observed=False`. 원 출력 scratch는 `devil-r34-build-v38sr70r/{build,install}.log`다. 제품 반영 직후 master에게 최신 경로를 알렸다.

한 번의 R34 전후 증거 `chat-black-diff.json`: 951b9c4c와 실제54개 제품 비교→변경9개/불변45개, 모든 alpha 차이0, 기존alpha92 밖 RGB 차이0. 세 채팅 전체 RGBA(17,19,20,92), 이전 회색은 지정색 검사9개 모두 실패, 9313 고정 알파 일치. R33 JSON·비교 PNG는 작업 전 실제 SHA와 바이트가 같다. 공용 등록은 교체 전 사본과 바이트 동일, Git 내용도 줄바꿈 정규화 뒤 동일하다. 다른테마·Lua·프리셋 812개 차이0은 실제 일반 검사에서 확인했다. 과거판 전체 비교는 일반 검사 코드에 넣지 않았다.

증거 기록의 첫 시도는 text Git blob의 LF와 작업파일 CRLF를 바이트 비교해 AssertionError가 났다. 제품 픽셀 검사는 통과했고 JSON은 이 시점에 쓰지 않았다. 원인을 직접 hash·줄바꿈으로 확인한 뒤 R33 보존은 작업 전 실파일 SHA, 등록은 실제 교체 전 사본 바이트로 재대조하고 Git 텍스트 비교만 줄바꿈을 정규화했다. TGA는 원바이트·원픽셀 기준을 유지했다. 재실행 rc=0, `R34 compared=54 changed=9 unchanged=45 alpha_diff=0 RGB_outside_A92=0 legacy_rejected=9 actual_chats=9 original_samples=9 R33_preserved=2`.

최종 `python -X utf8 Collection/tools/hud_parts.py --check` → rc=0, `part files=660 problems=0 shipped table compared=True`. 증거·검사 원 출력은 새 scratch `devil-r34-evidence-b2yeixab/{evidence,hud_parts}.log`. UHD 어두운 전체를 직접 열어 검정 반투명 바닥과 기존 금속/구획 보존을 확인했다. 자체검수1회 완료, 현재 일반199/199·실제제품 해시54개 일치. 코드 수정은 CHAT_BACKGROUND 상수1개뿐이고 검사 코드는 그대로다. master의 gameplay·비교·계획·대장·상위index, 타우렌·다른테마·원화·설치게임 변경 없음. 무관 시험 반복·삭제·stage·commit·push·helper 없음. 다음은 같은 B의 국소 검수다.

## R35 · 미확정 상태띠 불투명 시험 이력

출발 HEAD `3805adf0476e39163fd93afe1f9ea8a4a92ef688`. 총괄의 미확정 R35 시험으로 기존9개 deck_fill/deck_cap_left/right의 유효 폭과 정확한 상태띠 줄만 alpha255로 만들었다. 데빌255는 사용자의 확정 선택이 아니며 R36에서 기본 제품을 R34로 복원한다. 채팅 #111314/92, 전체 RGB와 마지막1px 금속선, padding, joint 등은 유지했던 시험이다. 실제 승인 오크 aca43980·타우렌2c1e73df의18개 해당 TGA 상태 부분이 모두255이고 당시 현 제품과 바이트 같음을 직접 확인했다. 데빌9개는162/255였으며 직전3805와 같았다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| produce()의 frozen alpha→RGB 배정 | 같은 값·호출/피호출: 전체 코드+status/alpha 검색 | 함께 고침. 3개 부품의 [status_y:height,0:width]만255, RGB 생성 경로 보존. |
| verify 고정알파·13테마 공통알파·실제 Lua layer | 소비자·잠근 시험: 전체 코드 정독 | 함께 고침. 기대 mask의 정확한 상태 사각형만255. 공통 alpha는 deck_fill에만 devil 예외, 나머지 검사는 유지. 실제 상태 전폭255 검사 추가. |
| 9313 마스크·geometry·새 paint·기존 material | 입력 생산자·이웃 규칙 | 확인만. 원본·RGB·배치·계약 변경 없음. |
| 9개 TGA/기술 PNG·메타·작업 index | 생성 사본·연결 표면 | 정규 build/install로 재생성. gameplay와 사용자 비교 PNG는 master 소유. |
| 다른45개 Devil·오크/타우렌·Lua/프리셋/등록·R33/R34 근거 | 경계·기록·쌍둥이 | 보존·실측. 직전54개와 전후 RGB0·범위 밖 alpha0, R33/R34 파일 hash 유지. 과거판 비교는 이번 status-fill-diff.json 이력만. |

읽기: R35 발주·추가 메시지 전체, 현재 두 계획 각1–22(R35 윗부분 지정), devil_redraw.py1–368(1–195/196–368), verify.py1–193, 현재 작업 index·work_log 전문. 발주문 appearance29 1–165와 영향/범위/git 안전/실행검증 원본은 앞서 전문을 읽은 동일 세션의 내용을 계속 적용한다. 타우렌 work_log115–162의 취소 후 authoritative status-only 항목, 승인 Git 코드 Orc frame_parts73–150·Tauren frame_parts145–231을 직접 읽고 각 승인 TGA 상태 줄18개를 대조했다. 다른 작업자의 문서·미추적물은 보존한다.

정규 생성 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py` → rc=0, 새 `stages/paint-v8a9wvef`; 동일 도구 `--install References/codex-appearance/29-theme-decoration/devil-redraw/stages/paint-v8a9wvef` → rc=0, 격리209/209·실제제품211/211, `INSTALLED Devil Parts=48 Ornaments=6; other themes/Lua untouched; game_observed=False`. 원 출력 scratch `devil-r35-build-09n7ref_/{build,install}.log`. 제품 반영 직후 master에게 알렸다.

전후 검사1회 `status-fill-diff.json` → rc=0, `R35 compared=54 changed=9 unchanged=45 RGB_diff=0 alpha_outside_status=0 joints_identical=3 legacy_rejected=9 full_status_alpha=255 presets=3 chat_rgba=17,19,20,92 R33_R34_preserved=4`. 알파 변경은 정확한9개 상태 영역의28320픽셀뿐이며 패딩·맨 아래1px RGBA·전체54개 RGB는 같다. 이전162 부품9개는 새 불투명 검사에서 모두 검출된다. 각 부품은 9313 원본 마스크의 정확한 상태 사각형만255로 바꾼 기대값과 전체 알파가 같다. 실제 Lua 상태 직사각형은 FHD 42240 / QHD 61440 / UHD 107520픽셀 모두255이며, 검정/흰 배경 합성 RGB 차이도0이다. 공동 기둥3개 바이트 동일, R34 세 채팅 전체 #111314/92 유지, R33/R34 JSON·비교PNG4개 실파일 SHA 동일.

최종 `python -X utf8 Collection/tools/hud_parts.py --check` → rc=0, `part files=660 problems=0 shipped table compared=True`. 전후/부품 원 출력 scratch `devil-r35-check-tu3p7gjw/{pixels,hud_parts}.log`. 도구 변경 diff와 새 기대값·공통알파 조건을 읽고 UHD 어두운 전체에서 끝까지 채운 상태띠·기존 금속/채팅 보존을 직접 확인했다. 자체검수1회, 생성/설치/검사 실패 없음. 일반 검증은 deck_fill만 devil 공통알파 예외로 두며 모든 개별 고정알파 검사를 그대로 실행한다. master의 `uhd-status-finish-1x.png`, `uhd-gameplay-sample.png`는 읽기 링크만 추가했고 제작/수정하지 않았다. 과거판 고정 비교는 이번 증거에만 있으며 정규 검사에는 넣지 않았다. 다른 테마·Lua/geometry·등록·실게임·과거 기록 변경·삭제·stage·commit·push·helper 없음. 동일 B의 국소 검수로 반환한다.

## R36 · 미확정 시험의 활성 제품 복원

R35 진입 당시 실제 git status에는 소유 제품·도구·정규 기술 출력 변경이 없었고, 해당9개 TGA는3805adf0와 바이트 같음을 그때 확인했다. 현재 HEAD도 `3805adf0476e39163fd93afe1f9ea8a4a92ef688`다. R35는 데빌255의 사용자 승인으로 보지 않는다. 현재 복원 기준은 R34: 채팅 #111314/92, 기존 흑철 상태띠162와 맨 아래1px255다.

복원 전 현재 제품54개·도구2개·정규 기술 출력43개(총99개), 작업 index/work_log 및 R35 측정 사본을 `stages/r36-before-restore-j13xmzb2`에 저장했다. 이 안의 `restore-manifest.json`은 복원 전 SHA·기준 Git SHA·정확한 대상 목록을 담는다. 기존 `stages/paint-v8a9wvef`와 `status-fill-diff.json`, master의 R35 비교 PNG는 그대로 보존한다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| 제품54·도구2·정규 출력43 | 같은 값/호출/소비자/생성 사본: R35 diff와 명시 whitelist 대조 | R35 차이가 있는37개만 복원(제품9·도구2·기술26). 입력 생산자인 원화·마스크·geometry는 읽기만. |
| index/work_log·R35 stage·측정 | 현재 표면·이력·복원점 | index/work_log를 과거판으로 되돌리지 않고 R35 미확정·R36 현재 기준을 기록. 시험 자료 보존. |
| master gameplay·비교 PNG·문서·다른테마/Lua | 범위·이웃·호출측·잠근 시험 | 변경하지 않음. master가 게임 배경만 후속 갱신. 실제 복원 뒤 기존 검증 경로와54개 제품/도구/기술출력 대조. |

첫 보관 명령은 Devil 폴더 전체 TGA를 세어 역사 Composition까지 포함한 개수가54가 아니어서 쓰기 전에 중지했다. 제품 범위를 Parts/Ornaments로 좁혀 재실행해99개 사본과37개 복원 대상을 확보했다. 삭제·git reset/checkout·stage·commit 없이 명시 파일에 Git3805 내용만 쓰며, 현재 SHA가 사본과 다르면 복원을 진행하지 않는다.

복원 실행 rc=0, `RESTORED targets=37 products=9 tools=2 technical=26; R35 snapshot and comparison evidence preserved`. R35 사본99개의 저장 SHA를 현재와 먼저 대조하고, 그 중 기준과 다른37개만 명시 경로로 복원했다. index/work_log는 복원 대상에서 빼고 이력과 현재 기준을 고쳤다. 텍스트는 기존 CRLF 여부를 유지했고 바이너리는 Git 원바이트로 복원했다.

복원된 정규 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py` → rc=0, `Devil redraw checks=199 passed=199 failed=0 actual_Lua_Apply=True game_observed=False`. 이어 기준판 실제 대조 → `RESTORE R34 product_bytes=54/54 tools_bytes=2/2 technical=43/43 mismatches=0 status=162+bottom255 chat=17,19,20,92 preserved_R35=True`. 기술 PNG34개는 원바이트, JSON9개는 LF/CRLF만 정규화해 내용 동일이며 실제 제품54개와 두 도구는 Git 원바이트 동일하다. 실제 부품 검사660개 문제0, 세 해상도 fill/caps 상태 몸통162·마지막1px255, 실제 Lua 세 채팅 전체 #111314/92를 다시 확인했다.

판정과 정확한37개 목록은 위 stage의 `restoration-verdict.json`, 원 출력은 새 OS scratch `devil-r36-verify-ptx4u42d/{verify,restore}.log`다. R35 기존 stage·status-fill-diff.json·신규 비교 PNG와 R33/R34 근거를 해시로 보존 확인했다. master gameplay·gameplay-preview.json·계획·상위index·타우렌 등은 복원/수정하지 않았다. 읽은 범위는 R36 발주 전체, 현재 index 전문과 work_log의 R35/R36 부분, R35 자기 수정 diff·기준3805의 실제99개 파일이다. 현재는 복원만 완료했으며 별도 상태띠 선택을 진행하지 않는다. 삭제·git reset/checkout·stage·commit·push 없음.

## R39 · 명시 결정에 따른 데빌 상태띠 불투명 적용

출발 HEAD `2133601d36828aaa85eb8d25d119798582327aa2`, 소유 제품·두 도구·정규 출력은 clean이다. 사용자 원문 “하단 상태띠 불투명으로 바꾸라니까 반영안해?”의 대상은 데빌이다. 이번 R39는 명시 결정이며 R35 미확정 시험·R36 복원과 구분한다. 기존 어두운 RGB와 마지막1px, 채팅 #111314/92는 유지하고3부품×3해상도 상태띠만255로 한다.

| 곳 | 유형·찾은 방법 | 영향도·처리 |
|---|---|---|
| 보존 R35 두 도구↔현재 두 도구 | 같은 규칙·쌍둥이·호출/피호출: 전문과 실제 diff 대조 | 함께 고침. 차이는 정확한 상태 mask255·관련 검사·deck_fill 공통알파 예외뿐이고 R39 범위와 일치. 다른 분기 유지. |
| 기존 paint·frozen_alpha·geometry | 입력 생산자·이웃 규칙 | 확인만. 새 그림·원화 수정·RGB 이식·배치 변경 없음. |
| build→stage 검사→install→actual_layer | 소비·정상 호출·잠근 시험 | 기존 진입점으로 실제 실행. 제품54개 재독,9개 alpha만 변경되는 전후 대조. |
| 제품9개·기술 출력·현재 index | 생성 사본·전달 표면 | 함께 갱신. 제안/공식/기본 구분 유지, 명시 R39 현재값 표시. |
| R35·R36 보관·다른45개/12테마·Lua/프리셋·master 문서/PNG | 이력·경계 | 보존·비교. 과거211 통과를 새 실행으로 세지 않으며 master 파일은 수정하지 않음. |

읽기: R39 발주 전체, 현재 두 도구1–368/1–193, work_log1–끝(1–80/81–끝), 현재 index 전문, R36 보관 도구의 실제 diff 전부. 큰 합본의 잘린 render_scene/previews245–307을 별도로 다시 읽었다. 실행검증 원본1–46을 다시 읽고, 같은 세션에서 전문을 읽은 영향·정독·git 안전·범위 원본과 기존 발주문을 계속 적용한다. R35 코드를 통째로 덮어쓰지 않고 대조한 국소 변경만 적용한다. HEAD213의 clean 상태가 이번 복원점이며 정상 설치는 별도 before-install 사본도 만든다.

실행 `python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py` → rc=0, 새 `stages/paint-6v6u3j_c`; 동일 도구 `--install References/codex-appearance/29-theme-decoration/devil-redraw/stages/paint-6v6u3j_c` → rc=0, 격리209/209·실제제품211/211, `INSTALLED Devil Parts=48 Ornaments=6; other themes/Lua untouched; game_observed=False`. raw scratch `devil-r39-build-nieybabu/{build,install}.log`. 제품 반영 시점 master에 즉시 알렸다. 이전 실행 숫자를 새 판정으로 복사하지 않았다.

전후 측정 `status-r39-diff.json` → rc=0, `R39 compared=54 changed=9 unchanged=45 RGB_diff=0 alpha_outside_status=0 alpha_changed=28320 full_status=255 presets=3 chats=9 legacy_rejected=9 R35_reproduced=54`. 직전2133601d와 실제54개 TGA를 비교해9개 상태 알파만 바뀌고 전체 RGB/마지막1px RGBA와 나머지45개는 같다. 실제 Lua 상태 전체는 FHD42240/QHD61440/UHD107520픽셀 모두255, 검정·흰 배경 합성 차이0, 세 채팅×3프리셋 전부(17,19,20,92)다. 실제 새 생성 TGA54개는 보존 R35 stage와 바이트 동일, 두 도구도 검토한 보관 R35 변경과 동일하므로 기존 원화로 재현된다. R35측정·R36 대안/보관은 손대지 않고 새로운 R39 근거를 분리했다.

`python -X utf8 Collection/tools/hud_parts.py --check` → rc=0, `part files=660 problems=0 shipped table compared=True`; 전후·부품 raw scratch `devil-r39-check-f3idt08_/{pixels,hud_parts}.log`. R39 변경 diff와 UHD 어두운 정규 전체를 확인해 자체검수1회 완료. 새 PNG는 기본/공식/완성 중성 합성으로 구분하고 실제 게임 관측으로 쓰지 않는다. 실제 변경 제품9개·도구2개·기술 출력26개(21PNG+5JSON)와 작업 index/work_log·R39전후JSON을 넘긴다. 생성·설치·검사 실패 없음. master의 gameplay*.png/json·uhd-status-finish-1x.png·계획/대장/상위index, 타우렌/다른테마/Lua/geometry/실게임 경로 미변경. commit/push/helper/삭제/타인 staging 없음. 다음은 같은 B의 국소 검수다.
