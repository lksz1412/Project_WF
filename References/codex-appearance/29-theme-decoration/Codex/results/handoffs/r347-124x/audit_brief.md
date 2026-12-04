# Step96 독립 검수 발주

검수 B `/root/r347_124x_audit` = bada-b-auditor, 설정 gpt-6.1-sol high, 실제 usage 미관측. 읽기 전용. 편집·파일쓰기·스폰·commit/stage/push 금지. A 반환 뒤 같은 B에 순차 발주하며 타인의 변경을 되돌리지 않는다. 범위 밖 작업·새 표준·메모리·허위 attribution 금지. 작업 중 정리 삭제 금지. 이미 실행한 검사는 다시 돌리지 않고 원 출력과 현재 파일을 대조한다. 셸은 Python bytecode 생성을 막는다.

사용자 원문은 외부 `appearance-30-review-round1.md` 마지막 절432–436이며, `brief.md`의 두 국소 수정만 대상이다. Composition.lua·Collection/tools·tests·다른 테마·troll·commit은 금지다.

## 검수 순서

1. 코드③/P3 수정 연계 Round1 + 제품②/P4 국소 검수1회(적대 항목1·연계 확인 포함).
2. 같은 B에게 Round2 뜻·사양 관점 재발주.
3. 같은 B에게 Round3 적대 관점 재발주. 세 관점을 마친 뒤 master가 발견 원문을 재현·확인하여 같은 A에게 묶어 발주한다.

반증 중심. 빈 통과 금지. 첫 줄 등급별 수, 발견마다 파일:줄·원문 인용·깨지는 동작·연결부·이번/기존 구별. 중대=실행 불가/큰 뜻 반전, 중간=구체적으로 누가 어떤 상황에서 무엇을 잘못하게 되는지 제시, 경미=그 밖 실질 다듬기. 단순 표기·조사 지적은 결함으로 세지 않는다. 창마다 실제 읽은 행 범위와 반증 시도·지도 밖 연결을 보고한다. 반환 뒤 대기하며 이후 같은 세션을 쓴다.

필수 정책은 설치 skills 루트 `skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md`, `skill_LKS_original_review-chunking/SKILL.md` 및 그 `references/policies/feedback_chunked_review.md`, `feedback_review_chunk_discipline.md` 전문이다. 입력은 전문, 큰 파일은 약500줄 창, 출력 절단은 더 작게 다시 읽는다. 처음 전독 뒤 후속 라운드는 관점에 필요한 자리와 미변경 구간의 기계 대조다. compaction이면 같은 세션이 입력을 다시 읽는다.

## 이미 정한 것

`TRIAGE_phase34.2.md`의 목록을 전달했다. fill은 FHD400/QHD464/UHD2 총866개이며 master 남색 공식·alpha255다. mask 밖·기존 불투명·금선·backing RGBA 변화0을 요구한다. 공용 audit는 원래 geometry aux를 쓰고 exact 원화 남색 고리만 예외다. raw count·604개 check ID/순서·다른 보호 label은 유지한다. aux의 실제 stance hit 영역 조건부 겹침과 visible texture·실게임 미검증을 구별한다. 실제 요소0을 새 gate로 강제하지 않는다.

## 입력 파일

이하 BASE = `References/codex-appearance/29-theme-decoration`, RUN = `work/alliance-r347-124x/run-3307c83b01`, BEFORE = `work/alliance-r347-124x/before`다.

- BASE/tools/alliance_redraw_verify.py 현재와 BEFORE의 같은 파일, native_redraw_verify.py, ornament_page_checks.py, shipped_ornament_samples.py.
- Round1 지도 밖 연결 확인 후 BASE/tools/native_redraw.py를 추가했다. native verifier의 complete_layer와 shipped의 art 소비를 확인하며 같은 Round1에 포함한다.
- References/codex-appearance/28-devil-structure/tools/final_runtime.py, Collection/AddOns/DevilForever_Appearance/Composition.lua.
- RUN/repair.py, finalize.py. 원화 References/codex-appearance/22/racial-masters/alliance-whole.png와 고정 HEAD fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859의 금 화소.
- 현재 raised_step 세 장과 BEFORE의 같은 세 장. BASE/faction-redraw/alliance의 세 해상도 gameplay-sample/native-paint/raised-step-1x PNG9개, sample-sources.json, checks.json.
- BASE/faction-redraw/alliance/records/r347-124x/measurements.json, scope.json, gap-before-after-{1,4}x PNG6개. baseline.json 및 geometry.json/ornaments.json의 관련 key. JSON은 필요한 데이터 항목을 정밀 확인한다.
- aux 계약: Collection/AddOns/!DevilForever_Core/Presets/{fhd,qhd,uhd}.lua, DevilForever_Skin_Dominos/Skin.lua, Dominos/bars/stanceBar.lua, Dominos/core/buttonBar.lua. Dominos/AGENTS.md도 먼저 읽는다. 읽기만 허용한다.

작업 기록은 **BASE/faction-redraw/alliance/records/r347-124x/work_log.md:67–76 실행 출력 절만** 넘겼다. 나머지 작업 로그와 과거 검수 보고 전체는 판단 입력이 아니다. 원 출력 RUN/{repair.log,verify.log,verify-fixed.log,finalize.log}. 첫 KeyError 실패는 보존됐으며 지역변수 충돌 고침 뒤604/604 통과했다. 기록이 없거나 현재 실물과 어긋날 때만 재실행한다. 새 변이 시험은 넣지 않는다.

영향 지도는 `brief.md`의 전 행을 전달했고, actual source 생산·소비·쌍둥이·잠근 시험·호출 양방향을 대조하도록 했다. 사용자 source/master/geometry/HEAD/공용 도구·Composition·aux 코드 확인만, 변경은 제품3·검사기1·소비 견본/metadata/checks뿐이다. 다른 테마·troll·과거 결과는 영향 없음/보존이다.
