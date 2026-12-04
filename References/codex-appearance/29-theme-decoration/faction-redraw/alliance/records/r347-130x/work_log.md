# R347 검수 13:0x 작업 기록

작업 A. 지정 마지막 절438–446행의 후속 국소 수정만 수행한다. master가 Step97/R52 실행 승인·시작 해시·수정 전 사본을 준비했다. 소유 범위는 raised_step3장, References의 alliance_redraw_verify.py와 theme-extensions.json, 실제 바뀐 alliance 소비 견본·metadata·checks 및 이번 records다. 다른 작업자가 있고 기존 변경은 보존한다. Lua·Collection/tools·tests·다른 테마·troll·theme-done·과거 기록은 수정하지 않는다. 커밋·스테이징·푸시·삭제 없음.

## 원문 읽기

- 활성 AGENTS·발주·master 추가 메시지 전문. 지정 외부 brief `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-30-review-round1.md:438–446`만 직접 읽었다.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md:1–57`, 같은 skills 루트 `skill_LKS_original_change-control/SKILL.md:1–23` 및 `references/policies/feedback_change_impact_analysis.md:1–65`, `feedback_code_ownership_scope.md:1–83`, `feedback_code_comment_discipline.md:1–41`, `feedback_post_edit_runtime_verification.md:1–46`; `skill_LKS_original_project-scaffold/references/policies/feedback_workspace_git_safety.md:1–81`; `skill_LKS_original_plan-execution/references/policies/feedback_unit_loop.md` 전문. unit_loop의 묶음 출력 중간 절단은20–51행 재독으로 보완했다.
- repo 기준 `Collection/AddOns/DevilForever_Appearance/Composition.lua:1–864`(1–430/431–864), `Collection/tools/hud_parts.py:1–286`, `Collection/tests/composition/parts.py:1–948`(1–320/321–640/641–948), `References/codex-appearance/28-devil-structure/tools/final_runtime.py:1–218`.
- 이하 `References/codex-appearance/29-theme-decoration/` 기준 `tools/shipped_ornament_samples.py:1–290`, `tools/ornament_page_checks.py:1–138`, `tools/native_redraw_verify.py:1–735`(1–370/371–735), `tools/alliance_band.py:1–538`(1–190/191–538), `tools/alliance_redraw_verify.py:1–325`(처음 묶음 출력 절단 뒤188–218행 추가 재독).
- `work/alliance-r347-120x/run-a3e58b959f/repair.py:1–140`를 입력 생산 경로 확인용으로 읽었으며 재실행·수정하지 않았다. `tools/native_redraw.py:1–462`를 읽었으며 첫 출력 절단 구간은286–350행 별도 재독으로 보완했다.
- 수정 후 `tools/alliance_redraw_verify.py:1–345`(1–180/181–345)를 전문 재독했다. 새 scratch `work/alliance-r347-130x/run-c739990aee/repair.py:1–56`·`finalize.py:1–39`도 작성/실행 내용 전체를 대조했다. 이번 work_log는 반환 전1–86행 전문 재독했다.
- 데이터는 Python으로 필요한 keys를 추출한다: geometry.presets의 aux/border/bars/panels/surface_bounds; ornaments.themes.alliance의 해당3해상도; theme-extensions 전체 keys; checks의 check ID와 input hashes; sample-sources의 crops; HEAD3장 및 현재3장 전체 RGBA 배열.

## 수정 전 영향 지도

변경 목록: HEAD alpha0에서 추가된 불투명 남색 고리만 HEAD RGBA로 되돌림; backingInset aux0 사본 추가; 실제 전체 aux BACKGROUND0 배치·내부 원본 타일·복원된 고리 검사; 고리 보호 예외 제거; 실제 소비 견본 재합성과 바깥 누출 기록. 뜻 그대로인 치환이 아니므로 ① 한 줄 예외는 적용하지 않는다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| alliance Ornaments/{fhd,qhd,uhd}/raised_step.tga | 대상·같은 규칙·수치 | brief438–446, HEAD/current 전체RGBA | 함께 고침 | HEAD alpha0 추가2796/4256/9000개만 복원 |
| tools/alliance_redraw_verify.py raised_geometry/verify_pewter/verify_alliance | 읽는·파싱하는 쪽·잠근 검사·같은 용어 | 전문, raised_geometry/R347_ring_exception/raised-navy-ring/pane_backing_aux/backingInset 전수 검색 | 함께 고침 | 빈 opening 통과 방지, 전체 aux 기대값, 낡은 보호 예외 제거 |
| faction-redraw/alliance/theme-extensions.json ↔ Composition.lua THEME_EXTENSIONS | 쌍둥이 사본·입력 생산측 | JSON keys와 Lua1–864, native_layout의 비교 계약 | JSON만 함께 고침, Lua 확인만 | 이미 반영된 backingInset={aux:0}과 정확히 일치시킴 |
| tools/native_redraw_verify.py main/run/verify_preset/decorations/Checks.add | 호출측·피호출측·잠근 시험 |1–735 전문 | 확인만 | callback·보고·종료코드 계약 유지, 실제 전체 verifier가 실행함 |
| tools/ornament_page_checks.py audit/runtime_entries | 피호출측·잠근 시험·입력 생산측 |1–138 전문 | 확인만 | 원래 geometry aux·모든 full_button 사각형과 raw overlap0을 예외 없이 유지 |
| tools/shipped_ornament_samples.py native_layout/registered_layers/scene/render | 소비·생성 사본·호출체인 |1–290 전문 | 코드 확인만, 달라지는 생성물 함께 고침 | 실제 Lua Apply·UV·draw order를 소비하며 파일을 생성 |
| native_redraw.complete_layer 및 28 final_runtime | 상위 소비·호출체인·입력 생산측 | 연결 전문과 complete_layer 본문 | 확인만 | base→lower→ring→upper 순서, actual Lua stand-in과 source hash |
| Collection/tests/composition/parts.py 및 Collection/tools/hud_parts.py | 잠근 시험·피호출측·입력 생산측 |948행/286행 전문 | 확인만 | onyx_session·visible_parts·read_tga·tga_bytes 사용. 금지 수정, 무관 suite 반복 없음 |
| alliance_band.py raised_step/backing/ship_parts | 입력 생산측·이웃 설계 |1–538 전문 | 확인만 | 원래 aux alpha0·남색 타일241과 원래 경계 구별. generator 재실행 안 함 |
| geometry.json·ornaments.json·OrnamentsData.lua | 같은 값·사본·입력 생산측 | Python key 추출, 실제 Lua table Apply·manifest 대응 | 확인만 | 고정 좌표·canvas·layer·등록값 보존 |
| HEAD fa8ee389…·22/racial-masters/alliance-whole.png·faction-pilot 사본 | 금선/alpha/RGB 입력 생산측·쌍둥이 원천 | git show 전체RGBA, 원본 hash·필요 source 좌표 | 확인만 | 숨은RGBA 복원 기준·canonical navy 유지 |
| alliance gameplay/native-paint/raised-step 및 영향받는 PNG·sample-sources/checks | 소비 견본·생성 사본·metadata | render 산출과 시작바이트 비교 | 함께 고침(실제 달라지는 것만) | 갱신한 출하TGA·실제Lua 배치를 그대로 반영 |
| records/r347·r347-120x·r347-124x 및 이전 실행기 | 기록·이웃 결정 | 지정 이전 repair 읽기·source hash 조회 | 영향 없음(기록) | 당시 결과 보존, 이번 기록만 새 작성 |
| 다른테마·troll·Lua·Collection/tools·tests·theme-done | 범위 밖 | master baseline6381개와 수정경로 제한 | 영향 없음(수정 없음) | 허용 밖 수정 금지, 최종 scope는 master |
| 덱·README | 사용자 표면 | 이번 범위·위 식별자 검색 | 없음 | 변경 기능의 별도 덱·README 없음 |

## 복원 범위 결정

HEAD alpha0→현재255 추가 고리는 FHD2796/QHD4256/UHD9000이다. HEAD alpha252/253→현재255인 navy 경계는 별도로89/131/739개이며 금선과 겹침0·aux 내부 겹침0이다. 대표는 FHD(658,753) HEAD[5,5,6,253]→현재[13,22,36,255], QHD(936,1061)[1,2,3,253]→[21,32,51,255], UHD(782,1635)[26,21,14,253]→[14,23,39,255]다. 경계 bbox(끝 제외)는 각각[259,753,660,788),[473,1061,939,1099),[758,1635,1419,1696)이다.

master가 같은 배열로 직접 확인한 뒤 추가 alpha0 고리만 HEAD RGBA로 복원하는 최소 범위를 확정했다. 원래 nonzero 경계는 aux 밖 기존 R347 경계로 보존한다. 검사에서도 이를 aux 고리 예외로 남기지 않고 HEADnonzero·금선 아님·aux 밖의 기존 canonical navy exactRGB/alpha255로만 고정한다. 전후 금속·금선 및 이 경계 차이0을 확인한다. 숨은 RGB는 투명 복원 자리에서 HEAD RGBA 전체로 복원하므로 기존 padding 검사도 예외 없이 적용할 수 있다.

## 자연 단위 ledger

| 단위 | 입력·판단 | 구현 | 실행·판정 |
|---|---|---|---|
| 투명 고리 복원 | 위 정확 mask·master 결정 | 추가16052개 HEAD RGBA 복원, 그 밖·금·fringe 보존 | staged repair PASS, 실제 출하 전체 verifier PASS |
| 전체 aux 바탕·검사 | 실제 Lua aux0·원래 보호사각형 | JSON aux0, raw 보호 예외 제거, 전체 native tile·내부RGBA 고정 | 실제607/607, 기존604 ID/순서 유지+3개 엄격 검사 |
| 소비 견본·누출 측정 | 출하TGA·actual Lua Apply | 새 scratch에서32개 생성,11개 달라진 견본/metadata 등록, 비교6장 | 안쪽 alpha0구멍0·원배경RGB그대로인 화소0·바깥노출0 |

## 실행 출력

명령 환경은 repo 루트·`python -B -X utf8`다. 새 scratch는 `work/alliance-r347-130x/run-<uuid>` 아래이며 원출력은 그 경로에만 남긴다. 아래는 실행 뒤 실제 명령·rc·판정 줄을 기록한다.

| 실행 | 반환 코드·판정 줄 | 원 출력 |
|---|---|---|
| 읽기 전용 inline `python -B -X utf8 -`의 `final_runtime.runtime('alliance',preset)` probe | rc1 `StopIteration`: 그 helper는 OrnamentsData를 로드하지 않아 step이 없었음. 성공으로 세지 않음. 실제 registry를 읽고 same Apply를 실행하는 probe로 정정, 제품 변화 없음 | 해당 도구 반환(파일 저장 주장 없음) |
| registry를 로드한 읽기 전용 inline `python -B -X utf8 -` probe | rc0; `CANDIDATE_AUX_ACTIVE 0 HEAD_AUX_ACTIVE 0 CURRENT 2796`·QHD4256/UHD9000; 위 경계 bbox/대표RGBA와 aux overlap0 관측 | 해당 도구 반환(파일 저장 주장 없음) |
| `python -B -X utf8 work/alliance-r347-130x/run-c739990aee/repair.py` | rc0; `CLEARED fhd 2796 outside_rgba0 gold_rgba0 transparent_HEAD_rgba0 aux_overlap0 fringe_rgba0`, QHD4256/UHD9000도 동일 보존값0; `STAGED_SAMPLES 32 CLEARED_TOTAL 16052 RESULT PASS` | repair.log·repair-measurements.json |
| inline `python -B -X utf8 -`로 staged3장·실제 달라진32개 중11개 견본/metadata 설치 | rc0; `INSTALLED 14 FILES`(3TGA+11생성물). 쓰기 전 시작 사본과 현재 바이트 동일 assert | 도구 반환·measurements.changed_existing_owned_files |
| `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py --output work/alliance-r347-130x/run-c739990aee/checks.json` | rc0; `alliance redraw checks=607 passed=607 failed=0 actual_Lua_Apply=True game_observed=False`; `RESULT PASS` | verify.log·checks.json |
| `python -B -X utf8 work/alliance-r347-130x/run-c739990aee/finalize.py` | rc0; `CHECKS607/607 failed0 original604IDs_preserved True added3`; `OUTPUT_HASHES 17 COMPARISONS 6 INPUT_HASHES 90`; `SCOPE_CHANGED 20 WORKER_OWNED 17 MASTER 3 UNEXPECTED 0`; `FINALIZE RESULT PASS` | finalize.log |

전체 verifier를 한 번 실행했으며 이미 통과한 과거 시험·앞단 suite·변이 시험을 추가하거나 반복하지 않았다. 최종화는 파일 동일성·검사ID·해시·범위 대조이며 전체 verifier 재실행이 아니다.

## 실측·호출체인·제한

- 투명 복원: FHD2796/QHD4256/UHD9000, 합계16052개. 시작 상태와 비교하여 이 mask 밖 RGBA·금 RGBA·보존 nonzero fringe RGBA 차이 모두0. HEAD alpha0 영역 전체의 숨은RGBA 차이도0이다. 금속 재작화·새 색·새 alpha 보정 없음.
- 실제 aux 바탕은 FHD `[260,748,658,796]`, QHD `[474,1056,936,1112]`, UHD `[760,1636,1414,1716]` 전체다. clipped native256 타일이 각각2/2/3개로 정확히 한 번 덮고 CompositionFrame/BACKGROUND0이다. source native tile과 aux 내부 모든RGBA 차이0. 설정 JSON은 실제 Lua declaration과 native_layout이 엄격 비교하며 그 SHA256을 checks의 입력 해시에 추가했다.
- 고리 검사는 고정 HEAD 금선으로 만든 비공집합 opening 전체15920/19866/39240개를 확인한다. 실제 backing을 뺀 빈 mask를 통과시키지 않는다. native `protected-aux`와 audit `all-pages-protected`의 passed/observed/specification을 덮어쓰던 예외 코드는 제거했다. 원래 geometry 보호 사각형·모든 full_button·page의 raw overlap은 세 해상도 모두0이다.
- `R347-raised-navy-ring` ID는 삭제하지 않고 투명 복원 검사로 바꿨다. 유일하게 남는 기존 nonzero 경계는 고정 HEAD nonzero·nongold·aux 밖·canonical navy RGB exact·alpha255라는 닫힌 조건으로 확인한다. 그 밖 HEAD alpha와 모든 alpha0 RGBA는 그대로 엄격 비교한다. 예전 고리 전체나 aux 침범의 예외가 아니다.
- 안쪽 opening의 합성 alpha는 세 해상도 모두 최소=최대241이다. alpha0 구멍0, 원본 게임 배경 RGB와 그대로 같은 화소0이지만 모든 opening 화소는 alpha<255다. 기존 남색 backing의 alpha241을 바꾸지 않았으므로 배경은14/255 기여한다. 따라서 완전 불투명·배경 기여0·실제 게임 관측이라고 보고하지 않는다.
- 바깥 누출은 fixed gold-derived step interior 밖이며 aux 바탕이 놓이는 영역에서 foreground alpha<255인 화소와 alpha0인 화소를 따로 측정했다. 세 해상도 모두0, bbox 없음·행 목록 없음이다. 특히 UHD `[760,1696,1414,1716)`도 partial0/uncovered0이며, FHD `[260,788,658,796)`·QHD `[474,1099,936,1112)`도0이다. 바깥 누출0은 이번 실측 결과이지 강제한 새로운 판정 기준이 아니다.
- 출하 TGA와 실제 Lua Apply로 만든32개 소비 산출 중11개만 바뀌었다(10PNG+sample-sources). TGA3·verifier1·JSON1·소비 산출11·checks1 = 기존 파일17개 변경. 정확 경로·SHA256 및90개 실행 입력 해시는 measurements.json에 있다. 비교PNG6개는 같은 crop의 이전 저장 견본과 현재 Lua 합성이고1x/nearest4x로 구별했다. 3개4x 비교를 실제 열어 시각 확인했다.
- 호출체인: `alliance_redraw_verify.__main__→native.main→native.run→verify_preset→decorations` 및 `verify_alliance→audit/runtime_entries→scene→registered_layers→native_layout→parts.onyx_session→Composition:Apply`; `verify_pewter→head_reference/raised_geometry`; 마지막 `status_command`. 추가 배경 검사는 기존 `captured_game→art.capture`의 등록 hash 확인·동일 WALL fit을 소비한다. 함수 인자·반환(레이어/plan tuple), native report/Checks.add/exit0·1 계약은 유지했다. mask·tuple·좌표는 실제3해상도 실행으로 확인했다.
- 시작 baseline6381개 중 현재 달라진 기존20개는 작업 A17개와 master 계획·대장3개뿐이다. 그 밖6361개는 시작 해시와 같다. 현재 scope는 작업 A 반환 전 관측이며 master의 최종 범위/HEAD/index 확인을 대신하지 않는다.

## 반환·검수 입력

작업 A의 지정 게이트는 완료했다. 같은 별도 B가 제품②1회(적대 항목 포함)·검사기 코드③ 연계/뜻/적대3라운드로 검수할 차례다. B는 이미 통과한 verifier를 반복하지 않고 이 실행 출력과 현재 input/output hash로 판정한다.

대상은 현재 verifier345행·theme-extensions.json·현재 raised_step3장·master before/의 같은3장·이번 measurements·비교PNG6개와 해당3해상도 gameplay/native-paint/raised-step 견본·sample-sources/checks다. 연계 파일은 위 영향 지도의 「확인만」 코드·고정 geometry/ornaments/registry/HEAD·원본 master이며, 작업 기록은 이 「실행 출력」 절만 받는다. 새 repair/finalize 실행기는 scratch의 같은 파일이다. baseline/before는 master 소유 입력이다. script의 입력 시작 해시 assert 때문에 repair.py를 현재 출하 위에 다시 실행하지 않는다.

## 결정 대기

없음. 실게임 관측은 수행하지 않는다. 반환 후 같은 작업 A가 검수 결과를 받아 이어간다.
