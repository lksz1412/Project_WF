# R347 검수 12:4x 작업 기록

작업 A. 최초 발주에 따라 읽기·진단만 했고, master의 Step96 R51 실행 메시지 뒤 구현한다. 소유 범위는 alliance raised_step 3장, alliance_redraw_verify.py, 이들 소비 견본·metadata, 이번 records다. 커밋·스테이징·푸시·삭제하지 않는다. Composition.lua·Collection/tools·tests·다른 테마·troll·과거 기록·theme-done은 수정하지 않는다. master가 계획·대장·독립 검수·최종 보호 대조를 맡는다.

## 원문 읽기

- 채팅의 활성 AGENTS·발주·실행 메시지 전문. repo 루트 AGENTS.md 없음. Collection/References의 AGENTS 검색 결과는 Dominos/AGENTS.md와 범위 밖 Chattynator/AGENTS.md뿐이다. 추가 연결을 읽으며 `Collection/AddOns/Dominos/AGENTS.md:1–24`를 읽었다. Dominos 안의 산출물은 수정하지 않는다.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md:1–57`.
- 같은 skills 루트 `skill_LKS_original_change-control/SKILL.md:1–23`, `references/policies/feedback_change_impact_analysis.md:1–65`, `feedback_code_ownership_scope.md:1–83`, `feedback_code_comment_discipline.md:1–41`, `feedback_post_edit_runtime_verification.md:1–46`. 최초 묶음 출력 절단 뒤 impact·ownership·comment·runtime을 분리 전문 재독했다.
- 같은 skills 루트 `skill_LKS_original_project-scaffold/references/policies/feedback_workspace_git_safety.md:1–81`.
- 지정된 외부 brief `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-30-review-round1.md:432–436` 마지막 절만 읽었다.
- 이하 `References/codex-appearance/29-theme-decoration` 기준: `tools/alliance_redraw_verify.py:1–310`, `tools/native_redraw_verify.py:1–735`(1–250/251–500/501–735), `tools/ornament_page_checks.py:1–138`, `tools/shipped_ornament_samples.py:1–290`, `tools/alliance_band.py:1–538`(1–270/271–538).
- `faction-redraw/alliance/records/r347-120x/work_log.md:1–87`, repo 기준 `work/alliance-r347-120x/run-a3e58b959f/repair.py:1–140`, `install.py:1–30`.
- repo 기준 `References/codex-appearance/28-devil-structure/tools/final_runtime.py:1–218`, `Collection/AddOns/DevilForever_Appearance/Composition.lua:1–853`(1–290/291–575/576–853), `Collection/tests/composition/parts.py:1–920`(1–230/231–450/451–920, 절단된696–790 추가 재독).
- `Collection/AddOns/DevilForever_Skin_Dominos/Skin.lua:1–176`, `Collection/AddOns/Dominos/bars/stanceBar.lua:1–228`, `Collection/AddOns/Dominos/core/buttonBar.lua:1–369`.
- aux 연결 확인에서 fhd preset의 embedded Dominos geometry fragment `Collection/AddOns/!DevilForever_Core/Presets/fhd.lua:299–435`를 읽었다. 세 preset의 class/possess/totem 데이터 선언은 Python으로 key·줄·원문을 추출했다. Registry의 데이터 항목 `appearance.aux`·`dominos.stance` 연결은499–540·1579–1597을 조회했다. 이 파일들을 전문 읽었다고 보고하지 않는다.
- 수정 뒤 실제 `tools/alliance_redraw_verify.py:1–325`(1–165/166–325), 이번 `work/alliance-r347-124x/run-3307c83b01/repair.py:1–114`, `finalize.py:1–104`를 전문 읽었다. 이번 work_log를 반환 전 전문 읽는다. 측정JSON은 필요한 keys와 수치를 Python으로 추출한다.
- 데이터는 Python으로 필요한 키를 확인했다. `geometry.json`: schema·fixture·onyx·sources·presets keys, 각 aux/bars/full_button/surface_bounds. `ornaments.json`: themes/alliance/*/raised_step entries. 현재 세 TGA와 고정 HEAD 세 TGA의 RGBA 전체 배열. 원본 master `References/codex-appearance/22/racial-masters/alliance-whole.png`를 실제 열어 보았다.

## 수정 전 영향 지도

변경 목록: geometry aux 맨위 2행에 남은 alpha0만 원본 남색 RGB와 alpha255로 채움; 공용 audit의 aux를 원래 geometry 사각형으로 복원; 그 사각형에서 남색 고리만 material exact 조건에 결합해 예외 처리; 실제 소비 견본·검사 출력 갱신. 뜻 그대로인 치환이 아니므로 ① 한 줄 치환 예외는 적용하지 않는다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| alliance Ornaments/{fhd,qhd,uhd}/raised_step.tga | 대상·같은 값/규칙 | brief432–436, 실제 alpha 전체 배열·HEAD gold support·native placement | 함께 고침 | FHD400/QHD464/UHD2, 총866화소만 변경 |
| tools/alliance_redraw_verify.py raised_geometry/verify_pewter/verify_alliance | 읽는·파싱하는 쪽·같은 규칙·기존 검사 | 전문 및 raised_geometry/verify_pewter/verify_alliance/raised_step/R347_ring_exception/all-pages-protected를 References/tools·Collection/tools·tests에서 전수 검색 | 함께 고침 | mask에 맨위2행을 명시 추가, cfg_g aux 원복, 공용 raw count 보존 후 고리만 예외 |
| tools/native_redraw_verify.py main→run→verify_preset→decorations, Checks.add | 호출측·피호출측·잠근 검사 | 1–735 전문. native.main이 verify_alliance callback 호출. Checks.add는 bool/observed/specification을 row로 저장 | 확인만 | 시그니처·반환·오류 처리 유지. 최종 실제 전체 verifier 1회 실행 |
| tools/ornament_page_checks.py audit/runtime_entries | 피호출측·잠근 검사·입력 생산측 | 1–138 전문. Lua table→각 page alpha overlap·flat blocks | 확인만 | 원래 geometry aux로 공용 audit 실행. 코드·보호 사각형·다른 label은 변경하지 않음 |
| tools/shipped_ornament_samples.py native_layout→registered_layers→scene→render | 소비처·호출측·생성 사본 | 1–290 전문. 실제 Composition:Apply 결과·UV crop→scene→PNG/hash/crops | 코드 확인만, 실제 달라지는 생성 견본/metadata 함께 고침 | 코드·placement 그대로. 생성물은 도구로 새 실행 폴더에 만들고 달라진 파일만 등록 |
| geometry.json·ornaments.json·theme-extensions.json·OrnamentsData.lua·Composition.lua | 입력 생산측·같은 값/규칙 | 데이터 필요한 keys·Lua Apply 실제 export, Composition1–853 | 확인만 | 원래 aux·현재 backing·draw size·layer 계약 보존, Lua 수정 금지 |
| alliance_band.py raised_step·기존 repair.py | 입력 생산측·이웃 설계 | 전문. 기존 raised_step이 geometry aux를 alpha0으로 비움; repair의 gold interior mask가 첫2행 일부를 제외 | 확인만 | 기존 generator 재실행은 다른 금속도 건드리므로 금지. 이번 fill 실행기는866화소만 수정 |
| canonical master·faction-pilot 원본 사본·HEAD fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859 | RGB/금선 입력 생산측·쌍둥이 원본 | master 전체 배열·실제 view, source pointer·decoded RGBA 비교, HEAD git show | 확인만 | 남색 좌표 (450+x%330,75+y%20), 금 RGBA 기준은 고정 HEAD |
| alliance root gameplay/native-paint/raised-step 등 PNG·sample-sources.json·checks.json | 소비 견본·생성 사본·metadata | render 출력 목록과 기존 바이트 비교 예정 | 함께 고침(실제 달라진 것만) | 변경 화소가 반영되는 기존 견본과 해시/검사 결과 정합 |
| Collection/tests/composition/parts.py·final_runtime.py | 상위 호출체인·잠근 시험 | 전문. onyx_session→Composition Apply→visible_parts | 확인만 | 기존 호출을 실제 verifier가 사용. 독립적인 과거 시험·전체 composition suite 반복 안 함 |
| aux class/possess/pet/totem preset data·Skin.lua·Dominos stanceBar/buttonBar | aux 소비 계약·지도 밖 연결 확인 | 실제 source 위치·native full_button36개와 별개로 계약 추적 | 확인만 | auxiliary 위젯은 action1..3 fixture에 없음. actual overlap0을 backing만 보고 단정하지 않음 |
| records/r347 및 r347-120x·이전 run scripts | 과거 기록·쌍둥이 과거 사본 | 120x work_log·repair·install 전문, 현재 관련 검색 | 영향 없음(기록) | 당시 원본 보존. 이번 기록만 신규 작성 |
| 다른 테마·troll·Collection/tools·tests·Composition.lua·theme-done | 범위 밖 | master baseline 및 A가 수정 경로를 제한 | 영향 없음(수정 없음) | 이번 승인 범위 밖. 보호파일 최종 대조는 master |

## 자연 단위 ledger

| 단위 | 입력·판단 | 구현 | 실행·판정 |
|---|---|---|---|
| 투명 틈866화소 | 실제 RGBA 배열과 HEAD gold·backing 겹침0 확인 | 현재 alpha0인866개만 원본 남색/alpha255 | repair rc0, 마스크 밖·금·기존opaque·backing RGBA 차이0 |
| aux 공용 보호·고리 예외 | raw count·모든 label 유지, 고리 material exact 결합 | cfg_g aux 원복, 공용 raw pages 유지·별도 고리 예외 근거 | 첫 verifier 변수충돌 rc1 후 이름만 고침; 재실행604/604 |
| 소비 견본·metadata·측정 | 실제 출하 Lua Apply 합성, 달라진 파일만 |32개 생성 중10개만 등록, checks 갱신, 전후1x/4x6장 | 세 해상도 band_background_pixels0/rgb_differences0, finalize rc0 |

## 초기 실측과 실행 환경

- `git rev-parse --is-inside-work-tree` → `true`; `git rev-parse HEAD` → `fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859`.
- 읽기 전용 inline `python -B -X utf8 -`의 실제 판정: `fhd gap_count400 gold_overlap0 backing_overlap0`; `qhd gap_count464 gold_overlap0 backing_overlap0`; `uhd gap_count2 gold_overlap0 backing_overlap0`. 원 출력은 해당 도구 결과이며 파일 저장했다고 주장하지 않는다.
- FHD 화면 y748 x260..657(398개), y749 x260..261(2개). QHD y1056 x474..935(462개), y1057 x474..475(2개). UHD y1636 및1637에서 각각 x760(1개). 양끝 포함 표기다.
- 최소 변경 mask = geometry aux의 맨위2행 ∩ 현재 alpha0 ∩ ~HEAD gold. 세 해상도 모두 기존 금·opaque metal·실제 backing과 겹침0. 기존 고리와 같은 master navy 공식을 쓴다.
- master baseline `work/alliance-r347-124x/baseline.json`, 수정 전 사본 `before/` 보존 메시지를 받았다. A는 기존 수정들을 되돌리지 않는다.
- `tempfile.mkdtemp(prefix='run-',dir='work/alliance-r347-124x')`는 `run-yrv6m75j`를 만들었으나 내부 probe.txt 쓰기는 PermissionError13. 삭제하지 않았다. master에게 보고 후 같은 승인 경계 안에서 `Path.mkdir(uuid)`로 대체했다. 쓰기 성공 실행 폴더는 `work/alliance-r347-124x/run-3307c83b01/`이다.

## 실제 aux 요소 확인

geometry의 action bar1..3 full_button36개만으로 실제 aux 위젯 겹침0을 보고하지 않는다. master는 원문 밖의 추가 가정이었던 actual aux 요소0 gate를 제거하고, 원문대로 겹침 여부·코드계약·게임 미관측을 기록하도록 명시했다.

- 실제 `pane_backing_aux`는 `Composition.lua:347–354`의 paneInner(aux,border),484–493의 tileArea에서 만들어진다. aux 원본 사각형에서 border만큼 안쪽이다. 고리와 이 실제 backing의 겹침은0이다. 이0을 actual 위젯0으로 바꾸어 보고하지 않는다.
- class(stance)의 preset TOPLEFT 원점은 FHD(260,748), QHD(474,1056), UHD(760,1636), padW/H0다. 세 preset 각각341행의 class 선언은 measurements.json/presets/*/aux_consumption/preset_entries/class에 실제 원문·줄과 함께 저장했다. `Skin.lua:50–72`는 scale만 보정하고 backing 안으로 inset 이동을 하지 않는다.
- `stanceBar.lua:66–97`의 class bar는 `GetNumShapeshiftForms()`로 버튼 수가 달라진다. `buttonBar.lua:199–212`에서 native 크기와 hit insets를 읽고230–282에서 첫 버튼을 `(padW-leftInset,padH-topInset)`에 배치한다. 따라서 첫 full widget은 `[auxLeft-leftInset,auxTop-topInset,auxLeft+nativeWidth-leftInset,auxTop+nativeHeight-topInset]`, hit rect는 aux 원점에서 시작한다. native hit width/height가 양수인 stance 버튼이 존재하면, 고리로 채워진 aux 맨위2행과 hit rect가 기하학적으로 겹친다(조건부 yes). 실제 native 크기·insets·form 수는 미관측이라 그 겹침 화소 수를 만들지 않고 null로 기록했다.
- full widget/hit rect는 icon 또는 texture의 visible alpha 범위와 다르다. icon·texture 가시 화소 겹침 및 게임 속 실관찰은 미검증이다. 현재 exported action full_button36개와 고리의 실측 겹침은 세 해상도 모두0이며, 이것은 aux class 검사가 아니다.
- 근거 원문을 보존한 스크래치 = `work/alliance-r347-124x/run-3307c83b01/aux-source-evidence.txt`. 이 파일은 새 관측이 아니라 위 원본 파일의 지정 줄과 line number를 모은 것이다. 원본 경로·줄이 판정 근거이며, 스크래치가 없더라도 추적 가능하다.

## 실행 출력

공통 명령 환경은 repo 루트·`$env:PYTHONDONTWRITEBYTECODE='1'`·`python -B -X utf8`이다. 원 출력은 `work/alliance-r347-124x/run-3307c83b01/`에만 저장한다.

| 실행 | 반환 코드·판정 줄 | 원 출력 |
|---|---|---|
| `python -B -X utf8 work/alliance-r347-124x/run-3307c83b01/repair.py` | rc0; `FILLED fhd pixels400 outside_rgba_diff0 gold_rgba_diff0 opaque_rgba_diff0 band_nonopaque0`; QHD464/UHD2도 같은 보존값0. `SAMPLE` 세 해상도 `band_background_pixels0 rgb_differences0`; `SAMPLES generated32 changed10`; `PIXEL_FILL total866 RESULT PASS` | repair.log·fill-measurements.json |
| `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py --output work/alliance-r347-124x/run-3307c83b01/checks.json` | rc1; `KeyError: 'mean_channel_error'` at verify_pewter. 신규 보호 row의 지역변수 pages가 기존 금속 측정 pages를 덮었음. 성공으로 세지 않음. page_hits로 국소 수정 후 해당 수정 확인을 위해 실제 verifier를 다시 실행한다 | verify.log |
| 같은 검사기 `--output work/alliance-r347-124x/run-3307c83b01/checks-fixed.json` | rc0; `alliance redraw checks=604 passed=604 failed=0 actual_Lua_Apply=True game_observed=False`; `RESULT PASS`. 실패고침 확인을 위한 재실행이다. fill·견본생성은 반복하지 않았다 | verify-fixed.log·checks-fixed.json |
| `python -B -X utf8 work/alliance-r347-124x/run-3307c83b01/finalize.py` | rc0; `CHECKS604/604 failed0 ids_unchangedTrue`; `OWNED_EXISTING15 COMPARISONS6`; `OTHER_CHANGED_EXISTING`은 master 소유 plan2개·대장1개뿐; `FINALIZE RESULT PASS` | finalize.log |

## 픽셀·보호 수치와 산출물

- 마스크 밖 RGBA·금 RGBA·기존 alpha양수 화소 RGBA·actual backing RGBA 차이는 세 해상도 모두0. 금속을 다시 그리지 않았다. 기존 고리 RGB도 바꾸지 않았고, 추가866개만 동일한 master 좌표 공식으로 채웠다. FHD/QHD/UHD 지정 맨위2행의 불투명하지 않은 화소0·최종 gameplay sample과 upper layer의 RGB 차이0이므로 해당 자리에서 게임 배경이 비치는 화소0이다.
- 원래 geometry aux 공용 사각형은 FHD `[260,748,658,796]`, QHD `[474,1056,936,1112]`, UHD `[760,1636,1414,1716]`다. 공용 audit를 이 사각형으로 실행했고 raw pages dict의 count를 바꾸지 않았다. native protected-aux의 raw overlap 및 source coverage도 보존했다.
- 공용 `all-pages-protected`의 raised_step/aux raw count = FHD2796/QHD4256/UHD9000. 기대 고리 교집합 count도 각각 같은 수다. 남색 RGB exact·alpha255·backing 원본 RGBA exact를 전부 요구하고, geometry aux 안에서 고리 밖 alpha양수0 및 나머지 모든 page/보호label/full_button count0을 요구한다. exception 근거를 observed에 따로 기록했다. 다른 check ID604개·순서 그대로다.
- 수정 기존 파일15개: raised_step3개, verifier1개, alliance gameplay-sample3개·native-paint3개·raised-step-1x3개·sample-sources.json1개, checks.json1개. 정확한15경로와 SHA256은 measurements.json/changed_existing_owned_files·output_sha256에 있다. 생성32개 중 바이트가 같은22개는 덮어쓰지 않았다.
- 새 기록은 work_log.md·measurements.json·`{fhd,qhd,uhd}-gap-before-after-{1,4}x.png`6장이다. 비교는 master before/에 보존된 실제 이전 gameplay sample과 현재 실제 출하 gameplay sample의 동일 화면 crop, 각각 같은1배/4배다. 4배는 nearest 확대다. 세4배 비교를 실제 열어 보았다. 추가 그림의 crop/입력해시도 measurements.json/comparisons에 있다.
- master baseline6360개에서 달라진 기존18개 = A15개 + master 계획2개/대장1개. 그 밖6342개는 finalizer 실측 해시 동일. 기존 보호 파일·다른 테마·troll·Lua·Collection/tools·tests·theme-done의 이번 추가 변경은0이다. 최종 index/보호 대조는 master 몫이다.

## 반환·독립 검수 입력

검수는 같은 B가 이어받는다. 작업 A는 실행·명시 수치 게이트만 수행했으며 코너 케이스·적대 검수는 하지 않았다. 남은 사용자 결정 없음. 실기 게임 관찰 미실시. 커밋·스테이징·푸시·삭제 없음.

필수 입력: 지정 brief432–436; 이번 work_log·measurements와6개 비교PNG; 현재 raised_step3개와 master before/의 같은3개; 현재 verifier1–325와 before/의 같은파일; native_redraw_verify1–735·ornament_page_checks1–138·shipped_ornament_samples1–290; geometry/ornaments 데이터의 해당keys; alliance checks.json·sample-sources.json·세 gameplay/native-paint/raised-step-1x9개; 원본 master·HEAD 금기준; 이전120x work_log1–87·repair1–140·install1–30. 실제 aux 계약의 입력은 위 명시 원본 줄과 aux-source-evidence.txt, 그리고 이번 repair1–114·finalize1–104다. baseline.json·before/는 master 소유 원상 대조 입력이다.

호출체인: `alliance_redraw_verify.__main__→native.main→native.run→verify_preset→decorations`, 이어서 additional_checks=`verify_alliance→audit→runtime_entries`, `scene→registered_layers→native_layout→parts.onyx_session→Composition:Apply`, `verify_pewter→raised_geometry/head_reference`, 마지막 status_command. 반환은 native.run의 report dict, native.main은 failed 존재 여부를0/1로 바꾼다. 생성은 repair→shipped.render→scene으로 같은 실제 Lua Apply를 소비한다. native_layout의 배치 누락·추가·크기 오류는 ValueError이며 이번 실행에서 발생하지 않았다.

다시 시작할 때 repair.py를 현재 출하 위에서 재실행하지 않는다. baseline 입력 해시 assert가 있으며 이미 채운 현재 상태는 최초 입력과 다르다. 수정이 필요하면 master before/·이번 measurements·현재 실제 파일을 직접 열어 같은 세션이 이어받는다. 선택 실행 결과는 checks-fixed.json/verify-fixed.log이며 최초 실패 verify.log도 보존한다.
