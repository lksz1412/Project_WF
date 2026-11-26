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
