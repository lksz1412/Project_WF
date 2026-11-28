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
