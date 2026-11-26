# Phase 32.2 작업 A 기록

## Step 83 · Devil 고정 부품과 반투명 바탕

### 변경 목록과 영향 지도

신규 생성 대상은 `tools/paint.py`, 설치용 Devil 부품 48개, `artwork/` 렌더·검증 자료다. 확정 배치의 좌표와 기존 텍스처를 입력으로 대조한다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Composition.lua의 PART_SIZES, SHAPES, GetPartsPlan | 같은 규격·수치, 입력 생산자·소비자 | 전문 정독과 parts 호출 | 확인만 | 16부품의 유효 크기·캔버스·반복 방향과 배치의 원본 |
| geometry.json, preview.py | 입력 생산자·호출 대상 | JSON 지정 키와 preview 전문 대조 | 확인만 | 동결한 물리 좌표와 Lua 합성 harness |
| hud_parts.py | TGA 파서·규격 시험 | 전문 정독 | 확인만 | TGA 저장·규격·타일 이음 검사 재사용 |
| paint.py → TGA → 합성 PNG | 부르는 쪽·불려 가는 쪽 | 신규 데이터 흐름 | 함께 작성 | 원배율 제작과 실제 부품 합성 |
| paint.py 규격 검증 | 잠근 시험 | 기존 동형 시험 없음, 원본 규격 검사 호출 | 함께 작성 | 지정 알파·두께·채팅 내부 픽셀 검증 |
| Themes/devil/Parts 3개 폴더 | 신규 산출 | 경로 미존재 확인 | 함께 작성 | 완성 묶음 16×3 |
| 기존 Devil 통그림, 다른 작업 사본 | 쌍둥이 사본·미감 원천 | 경로와 현재 가지 확인 | 확인만 | 형상·재질 참고, 지정 범위 밖 |
| artwork/index.md | 사용법·파일 목록 | 신규 표면 문서 | 함께 작성 | 완성도·실제 게임 미검증 조건 설명 |
| 지난 기록·마스터 계획·요청 대장 | 기록 | 발주 경계 확인 | 영향 없음 | master 소유 |

### 읽은 범위

- 발주문·상속 사용자 지시의 서브 몫 전문.
- Phase 32.2 세부계획 1–13, 기준 index.md 1–54, appearance-27-hud-parts.md 1–88, appearance-28-devil-structure.md 1–129.
- Composition.lua 1–262, 263–518. preview.py 1–280, 281–543. hud_parts.py 1–269.
- racial-appearance/index.md 1–25 및 faction-and-devil.png 미감 확인.
- geometry.json의 schema, source_commit, presets 3개, 각 panel, joints, part_sizes, composition_placements, Onyx 바깥선과 alpha bbox.
- 발주한 정독·영향 지도·소유권·주석·실행·단위 루프·git-safety·흐름 보호 정책 전문. 시각 설계 SKILL.md·core_principles.md·accessibility.md·verification.md 전문. 잘린 중간 정책은 개별 출력으로 재독.

### 제작 기준

- Devil은 검회색의 가는 금속 테두리와 은은한 마모, 검은 홈을 사용한다. 채팅 내부는 RGB(12,15,18), alpha 92의 균일한 필터다.
- 가로 변 6·8·12픽셀, 세로 공유 막대 14·18·26픽셀. 모서리·캡·나사를 각 유효 크기에서 직접 그려 늘어나지 않게 한다.
- 렌더에서는 실제 저장한 TGA를 현재 합성기 반환 위치에 자르고 붙인다. 현재 런타임의 Onyx 3픽셀 여백은 다음 Step 85 대상이다.

### 자연 단위 점검

| 단위 | 구성·정합 | 실행 판정 |
|---|---|---|
| 규격 입력·원배율 패킹 | `hud_parts.load_parts`와 TGA writer를 재사용하고 출력 캔버스의 유효 영역을 준수 | 48개 형식·크기·밖 알파·반복 이음 문제 0 |
| 금속 변·캡·나사 | 일정 두께의 반사 명암과 반복 브러시, 고정 캡·원형 나사 구성 | 9개 채팅 내부 필터, 12개 칸막이 폭, 나사 축 알파 3개 일치 |
| 런타임 배치 합성 | 기존 parts harness의 실제 Lua 배치를 읽어 TGA 자르기·붙이기 | 세 해상도 전 배치가 텍셀/픽셀 1 대 1 |
| 밝고 어두운 모형 | 같은 알파 그림을 두 바탕에 각각 합성, 하단 원배율 표시 | 전체 6개·RGBA 3개·하단 6개 생성, PNG 해시 15/15 재현 |

### 실행 근거

- 명령 `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/paint.py --theme devil`.
- 종료 0. 판정 `PASS parts=48 format_errors=0 chat_interiors=9 shared_borders=12 no_stretch=3 round_rivets=3`.
- 판정 `render theme=devil presets=3 TGA=48 native_PNG=6 overlay_PNG=3 bottom_PNG=6`.
- 별도 해시·치수 확인 종료 0. `PASS receipts=48 hashes=48 baseline=unchanged full_PNG_dimensions=9`.
- Windows tempfile로 만든 새 폴더에 `--output <새 폴더>` 재실행. 종료 0, `same-PNG-SHA256=15/15`.
- 원 출력 스크래치 `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{084ff80c-bd9a-4674-b9bb-f0a786c741bf}/Temp/df-step83-jup_fha_/run.txt`.
- `git diff --exit-code -- Collection/AddOns/DevilForever_Appearance/Composition.lua Collection/AddOns/!DevilForever_Core/Presets References/codex-appearance/28-devil-structure/geometry.json References/codex-appearance/28-devil-structure/tools/preview.py` 종료 0.
- 새 `paint.py` 1–191, 192–362를 재독하고 호출·반환 흐름을 확인했다. FHD 밝은 바탕 하단, QHD 어두운 바탕 하단, UHD 밝은 바탕 하단을 직접 열어 형태·원형·반투명을 확인했다.

### 반환 상태

Step 83의 Devil 부품과 모형까지 완료했다. 제품 부품 등록과 Onyx 맞댐 코드, 종족·진영 문장의 실제 위치는 후속 범위다. 게임에서 native 버튼 치수·필터링·글꼴을 관측하지 않았다. 독립 검수 및 Step 84 후속 발주를 기다린다.

## Step 84 · 호드와 11개 테마

### 변경 목록과 영향 지도

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| paint.py 팔레트·고정 캡·문장 패킹·합성·검증 | 동일 규격, 부르는 쪽·불려 가는 쪽 | 기존 1–362 전문과 승인 후속 발주 대조 | 함께 고침 | 테마별 재질·형태 및 선택 문장 지원 |
| 12개 Themes/*/Parts 폴더 | 생성 자료·소비자 | 파일 경로 미존재 확인, 실제 부품 규격 | 함께 작성 | 필수 576개·선택 36개 |
| Crests.lua 및 Themes/Crests 11개 원본 | 입력 생산자·같은 값·쌍둥이 | 원문 1–17과 원본 alpha bbox·hash 계산 | 확인만 | 기존 승인 문장을 정비례로 재패킹, skyborne 양 진영 공용 |
| 기존 Devil TGA·PNG | 같은 생성기의 기존 입력 | Step 83 해시와 새 분기 대조 | 확인만 | 기존 스타일 유지, 최종 집계에 포함 |
| geometry.json·preview.py·Composition.lua | 좌표 생산자·호출 대상 | 이미 읽은 전문, baseline 해시 대조 | 확인만 | 확정 구조와 실제 Lua 배치 사용 |
| 검사 validate 및 hud_parts.check | 잠근 검사 | 기존 규격·픽셀 검사 전문 | 함께 고침 | 선택 문장의 목표 위치와 alpha에 맞춰 바탕·문장을 나누어 검사 |
| artwork/index.md·report·대표 시트 | 사용자 표면·호출자 | 기존 1–19 전문과 파일 목록 | 함께 고침 | 13개 테마와 문장 위치·두께 증거 |
| 실제 runtime 등록 표·개인 게임 폴더 | 후속 연계 | 발주 범위 | 확인만 | Step 85 담당 |
| 기존 결과 이력·요청 대장 | 기록 | 발주 범위 | 영향 없음 | master 소유 |

### 단위 계획

호드 묶음의 세 해상도를 먼저 생성한다. 고정 구조와 실제 TGA를 대조한 뒤 남은 종족을 자연 단위로 각각 생성·검사한다. 선택 문장은 현재 코드의 중앙 배치 대신 `x=chat3.outer.right-crestSize, y=chat3.outer.bottom-crestSize`인 목표 모형으로 미리보기에서만 옮긴다. 그림 파일은 원본 문장 알파 경계를 자르고 균일 비율로 맞춘 뒤 우측·하단에 붙인다.

### 추가 정독·복구 읽기

Step 84 발주문·상속 사용자 AGENTS 서브 몫 전문을 다시 확인했다. 활성 경로의 AGENTS.md는 두 곳 모두 존재하지 않아 사용자 발화 원문을 적용했다. 아래 스킬 경로의 뿌리는 `C:/Users/lksz1/.agents/skills`다. 묶음 출력이 잘린 정책은 개별 출력으로 다시 전독했다.

- `skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md` 1–57.
- `skill_LKS_original_change-control/references/policies/feedback_change_impact_analysis.md` 1–65.
- `skill_LKS_original_change-control/references/policies/feedback_code_ownership_scope.md` 1–83.
- `skill_LKS_original_change-control/references/policies/feedback_code_comment_discipline.md` 1–41.
- `skill_LKS_original_change-control/references/policies/feedback_post_edit_runtime_verification.md` 1–46.
- `skill_LKS_original_plan-execution/references/policies/feedback_unit_loop.md` 1–73.
- `skill_LKS_original_project-scaffold/references/policies/feedback_workspace_git_safety.md` 1–81.
- `skill_LKS_original_communication-decisions/references/policies/feedback_flow_interruption.md` 1–66.
- `skill_LKS_original_visual-design/SKILL.md` 1–97.
- `skill_LKS_original_visual-design/core_principles.md` 1–143.
- `skill_LKS_original_visual-design/accessibility.md` 1–115.
- `skill_LKS_original_visual-design/verification.md` 1–50.
- 계획 1–13, 기준 index 1–54, appearance-27 1–88, appearance-28 1–129, racial index 1–25, Crests.lua 1–17.
- Composition.lua 1–262·263–518, hud_parts.py 1–269, preview.py 1–280·281–543, work_log 기존 1–78.
- 새 paint.py 1–320·321–643 전독. artwork/index.md 41행 전체 및 geometry의 schema/source_commit, 세 preset의 screen/border/joints/panels/part_sizes/surface_bounds 재대조.

### 제작·자체검수 단위

| 단위 | 구성·정합 확인 | 실행 판정 |
|---|---|---|
| Horde 선행 | 고정 캡의 절삭 형태·적갈색 가죽과 승인 문장, 세 해상도 실제 저장 TGA 합성 | 중심 850→877, 1202→1239, 1859→1909. 변 6/8/12·공유 14/18/26 |
| Alliance·Human·Dwarf | 금빛 강철과 남색 날개·석조 성벽과 푸른 천·청동 각진 받침, 각 테마별 별도 고정 캡 | 각 51개 형식·타일 이음·필터·원배율 통과 |
| Gnome·Nightelf·Orc | 황동 톱니와 보라 도관·잎과 보라 목재·두드린 철과 붉은 생가죽, 고정 영역의 별도 모티프 | 각 51개 형식·타일 이음·필터·원배율 통과 |
| Tauren·Troll·Undead | 상아색 뿔과 목재·청록 밧줄과 목각·부식 석재와 낮은 아치 | 각 51개 형식·타일 이음·필터·원배율 통과 |
| Skyborne 2종 | 은빛 바람 곡면과 연청색 / 청동 목재 돛과 바람 홈, 원본 문장은 기존 공용 | 각 51개 형식·타일 이음·필터·원배율 통과 |
| 문장 36개 | 승인 원본 11종의 alpha bbox crop→정비례 fit→alpha 55→유효 영역 우측·하단 packing | 36/36 모서리 접촉·alpha 상한, 채팅3 합성 alpha 범위 92–127 |
| 공통 구조 39조합 | 117개 채팅 내부 전 픽셀·156개 공유선 중앙행·39개 나사 축·모든 Lua 배치의 texel/pixel 대조 | 모든 테마의 공통 alpha mask 15종 일치, 고정 cap alpha mask 13종 서로 다름 |
| 대표 모형과 실측 자료 | 대표 13종 시트·UHD 고정 부품 1:1 시트·Horde 이전/이후, 전체 밝음·어두움 합성 | PNG 198개, 새 임시 폴더 재생성 SHA-256 198/198 일치 |

기본 바탕은 각 테마 안의 세 채팅창 모두 동일 RGB/alpha 92다. 문장 외에는 안쪽에 잡음·무늬·명암을 넣지 않았다. 문장 alpha는 최대 55이며 배경 기여가 남는다. 문장 위치는 현재 중앙 배치를 쓰지 않고 발주한 우측·하단 목표 모형만 적용했다. `PARTS_SHIPPED`와 실제 런타임은 건드리지 않았다. Devil TGA 48개는 Step 83과 동일하고 전체 화면 PNG 6개의 설명 문구만 전체 도구와 맞춰 갱신됐다.

### 실제 실행·판정

- 선행 명령: `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/paint.py --theme horde` · 종료 0.
- 판정: `PASS parts=99 format_errors=0 chat_interiors=9 shared_borders=12 no_stretch=3 round_rivets=3`.
- Horde 판정: `horde fhd old_centre=850.0 new_centre=877 border=6 shared=14`; QHD `1202.0→1239 border=8 shared=18`; UHD `1859.0→1909 border=12 shared=26`.
- 전체 명령: `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/paint.py --all` · 종료 0. 테마마다 실제 TGA를 저장한 직후 다시 읽고 `hud_parts.check(..., compare_shipped=False)`와 픽셀 게이트를 실행했다.
- 최종 형식 판정: `PASS parts=660 format_errors=0 chat_interiors=9 shared_borders=12 no_stretch=3 round_rivets=3`(각 테마 픽셀 검사는 별도로 모두 실행).
- 전체 목록 판정: `PASS catalogue themes=13 combinations=39 required=624 optional=36 hashes=660 common_masks=15 cap_silhouettes=13`.
- 재현 명령: Windows `tempfile.mkdtemp(prefix='df-step84-')`로 만든 새 폴더에 동일 도구의 `--all --output <scratch>/reproduced`를 subprocess로 실행 · 종료 0.
- 재현 판정: `PASS regenerated_PNG=198 same_SHA256=198`.
- 치수·보존 판정: `reports=13 combinations=39 crest_alpha=[(92, 127)]`, `PASS actual_TGA=660 native_PNG_dimensions=117`, `PASS fixed_geometry_runtime_presets_original_crests=unchanged`.
- 보존 명령: `git diff --exit-code -- Collection/AddOns/DevilForever_Appearance/Composition.lua Collection/AddOns/!DevilForever_Core/Presets References/codex-appearance/28-devil-structure/geometry.json References/codex-appearance/28-devil-structure/tools/preview.py Collection/AddOns/DevilForever_Appearance/Themes/Crests` · 종료 0.
- 원 출력: `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{439b68c0-1381-4806-bfd0-c32030e77ce5}/Temp/df-step84-vtvn6vr5/run.txt`; 재현 판정은 같은 폴더 `repro_verdict.txt`.
- 직접 육안 확인: Horde FHD 밝음 하단, QHD 밝음 하단, UHD 어두움 하단, `horde_before_after.png`, `theme_contact_sheet.png`, `theme_details_1x.png`. 텍스트 OCR 작업이 아니라 배치·형태·가시성 확인이다.

### 반환 파일과 후속 상태

- 제작 도구 `References/codex-appearance/28-devil-structure/tools/paint.py`.
- `Collection/AddOns/DevilForever_Appearance/Themes/*/Parts/{fhd,qhd,uhd}`의 필수 624개·선택 36개. Step 84 신규분은 612개다.
- `artwork/`의 PNG 198개, 테마별 report 13개·Horde seam report·catalogue report, 전체 색인.
- 승인 문장 원본은 보존했고 도구 보고서에 경로·원본 hash·crop bbox·균일 배율·실제 패킹 크기를 기록했다. 새 cap·재질·나사는 Codex 구현이다.
- Step 84 아트·규격·모형까지 반환. 별도 결정 대기는 없다. 후속 Step 85는 제품 부품 등록, 문장 실제 우측하단 배치, Onyx 0픽셀 맞댐이다. 현재 모형에는 실제 합성기 3픽셀 틈이 남아 있음을 전체 PNG 설명·색인에 명시했다. 실제 게임의 필터링·버튼·글꼴 관측은 미검증이다.
