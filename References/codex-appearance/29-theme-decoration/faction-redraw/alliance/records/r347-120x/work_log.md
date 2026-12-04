# R347 검수 12:0x 수정 작업 기록

작업 A. 최초 발주는 분석만이며, 이후 master의 명시 구현 GO를 받았다. 소유 범위는 alliance surround 24장, raised_step 3장, alliance_redraw_verify.py의 필요한 수정, alliance 견본·검사·이번 records다. 다른 Lua·Collection/tools·tests·다른 테마·troll·기존 기록은 수정하지 않는다. 커밋·스테이징·푸시·삭제하지 않는다. theme-done은 독립 검수 뒤 master가 기록한다.

## 원문 읽기

- 채팅의 활성 AGENTS와 작업 발주·추가 메시지 전문. 타깃 경로에 추가 AGENTS 없음(검색 결과 Chattynator/AGENTS.md·Dominos/AGENTS.md만, 두 경로는 대상 밖).
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/SKILL.md:1–23`.
- 같은 스킬 `references/policies/feedback_change_impact_analysis.md:1–65`, `feedback_code_ownership_scope.md:1–83`, `feedback_code_comment_discipline.md:1–41`, `feedback_post_edit_runtime_verification.md:1–46`.
- `skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md:1–57`, `skill_LKS_original_project-scaffold/references/policies/feedback_workspace_git_safety.md:1–81`(앞의 공통 루트는 위 C:/Users/lksz1/.agents/skills). 초기 합쳐 읽기 출력 절단 후 ownership·comment·runtime·full-file을 분리 재독했다.
- 외부 `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-30-review-round1.md:407–430`(발주가 정한 절).
- `References/codex-appearance/29-theme-decoration/Codex/plans/2026-11-28-capital-hud-redraw-phase34.2-세부계획.md:1–113`(처음1–90, 반환 전91–113 추가 정독. 지시한 현재 Step95는3–14를 다시 읽었다. 마지막 실행의 Get-Content 실제 행 수는113).
- `faction-redraw/alliance/records/r347/review.md:1–29`(이하 상대경로 기준 References/codex-appearance/29-theme-decoration).
- `tools/alliance_redraw_verify.py:1–343`, `tools/shipped_ornament_samples.py:1–290`, `tools/alliance_redraw.py:1–17`, `tools/alliance_band.py:1–538`(1–270/271–538), `tools/ornament_page_checks.py:1–138`, `tools/native_redraw_verify.py:1–735`(1–295/296–530/531–735).
- 저장소 루트 기준 `work/alliance-r347/register.py:1–145`, `source_probe.py:1–85`, `record_acceptance.py:1–151`, `audit_delivery.py:1–197`, `worker/build_candidate.py:1–478`(1–220/221–478), `worker/work_log.md:1–132`, `worker/source_evidence.md:1–123`.
- canonical master `References/codex-appearance/22/racial-masters/alliance-whole.png`와 현재 `uhd-raised-step-1x.png`를 실제 열어 보았다. 이미지 글자 추출 작업은 아님.

## 수정 전 판단·영향 지도

변경 목록: HEAD 금 RGBA 복원·HEAD 밖 금 잔재 제거; raised 금속의 작은 칸 기준 평균 및 금 안쪽 남색 고리; UHD top 32px 평활 진폭과 TL 1px; 새 R347 판정과 실제 출하 견본. 이전 구현은 worker/build_candidate.py:148–210/213–275/349–366에서 gold도 원화 RGB로 다시 그리며 tangent에서 덮는다. step 259–261의 넓은 밝은행 회피가 어두운 금속 평균과 연결된다. 기존 acceptance.py:107–140은 실패를 폐기된 검사로 별도 처리했으므로 이번에는 재사용하지 않는다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| alliance Parts/{fhd,qhd,uhd}/surround_*.tga 24장, Ornaments/*/raised_step.tga 3장 | 대상·같은 값/규칙 | brief407–430 전문, 현재·HEAD 전체 RGBA 분석, 기존 generator 전문 | 함께 고침 | HEAD gold는 색·자리 그대로, metal만 master. navy 고리 외 alpha exact |
| tools/alliance_redraw_verify.py | 읽는/파싱하는 쪽·잠근 기존 검사 | 1–343 전문, `145/R343/R344/raised_step/gold` 관련 도구·Collection/tools·composition tests 전수 기계 검색(목록은 새 run/search-files.txt) | 함께 고침 | 5개 이전 material 판정군을 R347 master/HEAD/white-row 판정으로 대체, period/cap/shoulder 그대로 |
| tools/shipped_ornament_samples.py native_layout→registered_layers→scene→render | 호출측/소비처 | 1–290 전문. native_layout27–94 실제 Lua Apply, scene182–224, render227–290 | 코드 확인만, 생성 견본 함께 고침 | 코드 변경 없이 실제 출하 TGA로 FHD/QHD/UHD 생성 |
| tools/native_redraw_verify.py verify_preset/run/main, ornament_page_checks.py audit | 코드 호출측·피호출측·잠근 검사 | 각 전문. additional_checks가 verify_alliance→verify_pewter 호출, Checks.add는 bool과 observed/specification 저장 | 확인만 | 기존 코드와 인터페이스 유지, 전체 검사기 실제 실행 |
| canonical master·HEAD fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859·work/alliance-r347/before | 입력 생산측 | master 전체 RGBA·HEAD git show·기존 generator1–478 읽기 | 확인만 | master가 RGB 유일 원천, HEAD가 gold RGBA/형상 원천, before는 이전 metal/gold 분리 참고 |
| faction-pilot/inputs/alliance/alliance-whole.png | 쌍둥이 원천 사본 | 기존 SOURCE 포인터 확인·canonical과 decoded 비교 예정 | 확인만 | 신규 추출은 canonical만 사용 |
| Composition.lua·Collection/tools·Collection/tests/composition | 상위 소비흐름·잠근 시험 | 실제 native_layout가 기존 Lua Apply/test runtime을 호출. 파일 검색. 수정 없음 | 확인만 | brief 금지 범위. 전체 실제 verifier가 같은 기존 실행 흐름 사용. 추가 tests/변이시험 안 씀 |
| work/alliance-r347/register.py·record_acceptance.py | 이전 등록/출력 생산측 | 각각 전문 | 확인만 | BEFORE/PUBLIC 하드코딩으로 이번 상태와 맞지 않음. 실행 안 함 |
| faction-redraw/alliance/records/r347 | 과거 기록 | review1–29 및 데이터 필요 key | 영향 없음(기록) | 당시 결과 보존 |
| 다른 테마·troll·공유 도구 | 범위 밖 | master가 보호파일 SHA256 2235개와 index baseline 확보했다고 전달 | 영향 없음 | A가 수정 안 함. 최종 보호 해시 대조는 master |

① 뜻 그대로 치환이 아니므로 한 줄 치환 예외는 적용하지 않는다. 검사기 코드의 독립 연계·뜻·적대 검수는 B가 담당한다. 작업 A의 자체 게이트는 전체 실제 실행과 brief 수치/화소 대조이며 별도 코너 케이스 검수를 추가하지 않는다.

## 초기 실측과 실행 환경

- `git rev-parse --is-inside-work-tree` → `true`. `git rev-parse HEAD` → `fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859`.
- inline `python -B -X utf8 -`로 HEAD gold support/actual native_layout/현재 RGBA를 측정했다. 판정 줄: `fhd GOLD_HEAD support 9969 changed 9946`; `qhd ... support 12111 changed 11717`; `uhd ... support 16545 changed 16261`.
- `TOP_CURRENT circular32_minmax 73.35212165178572 92.467 amplitude 9.557439174107138`.
- raised 금속 밝기: FHD `99.976`, QHD `101.635`, UHD `92.791`. 최초 geometry aux의 로컬 사각형은 FHD `[10,10,408,58]`, QHD `[12,12,474,68]`, UHD `[18,18,672,98]`이고 이 사각형의 기존 알파 양수 화소는 모두 0이었다.
- master (450,40)–(780,62), 끝점 제외, 전체 RGB 밝기 `107.15581859504132`; 금색을 제외하는 R−B<35 마스크의 밝기는 `109.90414086635325`다. brief의 110.1과 같다고 보고하지 않는다. 실제 원천 평균과 명시한 110.1±8을 함께 확인한다.
- 위 초기 숫자는 읽기 전용 inline 실행 결과이며 원 출력은 도구 실행 기록에만 있다. 별도 원 출력 파일을 저장했다고 주장하지 않는다.
- `tempfile.mkdtemp(prefix='r347-120x-analysis-')` → `C:/Users/lksz1/AppData/Local/Temp/r347-120x-analysis-2g5jype1`; 즉시 `probe.txt` 쓰기 → `PermissionError(13,'Permission denied')`. 삭제하지 않았다. master의 명시 허용을 받아 새 대체 실행 폴더 `work/alliance-r347-120x/run-a3e58b959f/`를 만들었다. before/는 그대로 보존했다.

## 구현·실행 결과

이 절의 명령은 모두 저장소 루트에서 실행했다. 공통 환경은 `$env:PYTHONDONTWRITEBYTECODE='1'`; Python 명령에는 `-B -X utf8`을 썼다. 아래 원 출력 파일은 `work/alliance-r347-120x/run-a3e58b959f/`의 스크래치다. 재검수 판정 근거는 이 기록의 명령과 판정 줄이다.

| 실제 실행 명령 | 판정 줄 · 해석 | 원 출력 |
|---|---|---|
| `python -B -X utf8 work/alliance-r347-120x/run-a3e58b959f/repair.py candidate-01` | rc=0; `HEAD_GOLD pages 27 different 0`; geometry aux 기준의 고리는 추가 알파 0이라 실제 주황 틈이 남았다. 최종 후보로 쓰지 않음 | candidate-01.log |
| 같은 명령 `candidate-02` | rc=0; 실제 pane_backing_aux 기준으로 변경. 추가 알파 FHD2396/QHD3792/UHD8998, 세 해상도 금속 밝기112.205865/113.963599/106.737985 | candidate-02.log |
| 같은 명령 `candidate-03` | rc=0; `HEAD_GOLD pages 27 different 0`; candidate-02의 고리를 유지하고 UHD TL의 밝은 한 열만 인접 원화 금속으로 교체 | candidate-03.log |
| `python -B -X utf8 work/alliance-r347-120x/run-a3e58b959f/install.py` | rc=0; `INSTALLED_TGA 27`; `SHIPPED_NATIVE_SAMPLES 32 candidate_exact 32` | install.log |
| `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py --output work/alliance-r347-120x/run-a3e58b959f/checks-01.json` | rc=1; `TypeError: Object of type bool is not JSON serializable`. 측정값 안의 NumPy bool 직렬화 오류로 보고서 저장 실패. 성공으로 세지 않음 | checks-01.log |
| 같은 검사기 `--output work/alliance-r347-120x/run-a3e58b959f/checks-02.json` | rc=0; `alliance redraw checks=604 passed=604 failed=0 actual_Lua_Apply=True game_observed=False`; `RESULT PASS`; 실패 ID 없음. 직렬화 타입 수정 뒤 실제 전체 실행 | checks-02.log |
| `python -B -X utf8 work/alliance-r347-120x/run-a3e58b959f/source_only_probe.py` | `SOURCE_ONLY candidates 1580 same_material_best_half_range 9.12863 crop [1306,100,1818,118] mean 84.542`; `SOURCE_ONLY best_any_half_range 4.310898 mean 63.442 target_half_range 4`. 고정 직사각형·세로 축소·64px 끝 혼합 후보에서 목표 미달 | source-only-probe.log |
| `python -B -X utf8 work/alliance-r347-120x/run-a3e58b959f/finalize.py` | rc=0; `FINAL CHECKS 604/604 FAILED_IDS=[] RESULT PASS`; 기존 변경 파일60개, TGA27개, 생성 견본32개. 검사 결과 등록·이번 비교 그림과 최종 수치 저장 | finalize.log |

### 금·금속과 윗변의 실제 변경

- HEAD는 로컬 `fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859`로 고정했다. 외부 worktree의 HEAD `9bfcf682…`는 UHD bottom 캔버스가16×64라 현재28px 두께와 다르다. 외부 형상을 가져오지 않았다. 로컬 HEAD bottom25행 평균RGB `[68.1,61.0,55.8]`, 26행 `[61.0,37.8,9.5]`의 원래 어두운 색을 그대로 복원했다. 기존 R347이 이 두 행을 더 밝은 금색으로 다시 그렸던 것과 구별한다. master가 이 기준을 명시 확인했다.
- HEAD 금 지지 마스크의 전체 RGBA 차이 0. 금 밖 새 gold core(R−B≥35, R≥G≥B) 0. 금속에서 발견된 따뜻한 금색 잔여만 같은 원화의 금속 화소로 대체했다. 다른 정상 금속은 유지했다.
- raised 금속 밝기 FHD112.205865, QHD113.963599, UHD106.737985. source y47.5–51.5 전체를 어두운 행으로 우회하던 이전 코드를 쓰지 않고 원래 작은 칸을 읽되 200을 넘는 흰 행이 생기지 않도록 밝은 source 화소만 원화49행으로 우회했다. 실제 적용 기준은 source RGB 평균195 초과다. 명시110.1±8 및 원천 비금색 RGB 평균±8 모두 검사기 통과.
- UHD top의 원화 픽셀 추출·기존64px 이음 혼합은 유지했다. source-only 후보의 실패를 보고한 뒤 master가 마지막 절 item4의 국소 저주파 밝기 보정을 명시 허용했다. 열마다 source 행을 뒤틀지 않았다. 금과 알파를 고정하고, 32px 원형 평활 프로필에서 계산한 RGB 공통 열 보정만 금속에 적용했다. 보정량 범위 `−18.784304250616774 … +10.777790732935813`. 전체512열 보정량과 평균 변화는 measurements.json의 `top_low_frequency_correction`에 있다. 이것을 원화 화소 무수정이라고 보고하지 않는다.
- 최종 top32px 평활 밝기 최소83.83623660714287, 최대84.79884040178572, 반진폭0.4813018973214298. 512 반복의 양 끝 RGBA 차이0.
- UHD TL의 x22, y0–11의 밝은 한 열을 인접 x23의 같은 원화 금속으로 옮겼다. 금과 알파는 그대로다. 검사기에서 해당 금속 구간의 x22/x23 RGB 차이0을 확인했다. 새 패턴·잡음·빛 줄기는 만들지 않았다.

### 고리의 정확한 예외 범위와 소비 흐름

- geometry aux와 실제 배경 사각형이 달랐다. 실제 pane_backing_aux 합집합은 FHD `[266,754,652,790]`, QHD `[482,1064,928,1104]`, UHD `[772,1648,1402,1704]`. UHD의 geometry aux `[760,1636,1414,1716]`에서 안쪽으로12px 들어가 있었다. 최종 구현은 실제 배경 사각형을 사용한다. candidate-01의 넓은 geometry aux 기준으로 되돌리지 않는다.
- 허용 고리 = HEAD 금선의 안쪽 ∩ 실제 pane_backing_aux 사각형 바깥 ∩ raised_step의 실제 그리는 범위. 원화 작은 칸 안쪽 (450–779,75–94)의 남색 RGB를 쓴다. 고리에서 추가 알파는 FHD2396/QHD3792/UHD8998이다. 실제 배경 사각형 내부 RGBA는 원래대로 비어 있다. 바깥 알파 테두리·금 지지 마스크는 바뀌지 않는다.
- 고리 전체가 지정한 원화 남색 RGB와 같고 알파255이므로 그 고리에 남은 게임 배경의 주황 화소는 세 해상도 모두0이다. 세 해상도 고리 RGB 전수 대조와 실제 견본 합성을 검사기에서 함께 확인했다.
- 기존 `fhd-protected-aux`, `qhd-protected-aux`, `uhd-protected-aux`의 보호 판정은 넓은 geometry aux 전체의 알파0을 요구했다. 새 명시 예외는 허용된 alliance 검사기 안에서만 적용했다. 이 ID를 없애거나 항상 통과시키지 않았다. 금선 안쪽 고리 마스크의 남색 RGB/알파255, 실제 backing 내부 원래 RGBA, geometry aux 안에서 고리 밖의 알파 양수0, 다른 모든 등록 ornament의 aux 겹침0을 함께 요구한다. `all-pages-protected`에는 실제 backing 사각형을 넘기고, 별도의 R347-alpha-padding이 고리 밖 HEAD 알파를 고정한다. 공통 native 검사기·Lua·Collection/tools·tests는 수정하지 않았다.

### 최종 판정과 이어받을 상태

- 실제 전체 검사 604/604. 흰 금속 행 비율30% 이상0, HEAD 금 차이0, 고리 밖 알파/투명 여백 차이0. 어깨 밝기 차이 FHD 왼쪽2.322530/오른쪽0.405410, QHD3.423017/5.069558, UHD2.688675/0.399263으로 ±6 이내.
- 변경 파일 정확한 목록과 SHA256은 `measurements.json`의 `changed_files`·`output_sha256`에 있다. 기존 변경60개: 제품 TGA27개, 실제 다시 생성한 견본/metadata 중 달라진31개, checks.json, 검사기. 생성한32개 중 한 파일은 기존과 동일하다. 이번 records의 신규 파일은 work_log.md·measurements.json·original-vs-shipped-uhd-1x.png·changed-regions-uhd-1x.png다.
- 현재 출하 견본과 staged candidate-03의32개 출력이 바이트까지 같았다. 최종 전체 검사기의 saved-runtime-sample과 각 crop 판정도 통과했다. `original-vs-shipped-uhd-1x.png`와 `changed-regions-uhd-1x.png`를 실제 열어 보았다. 솟은 단 안쪽의 주황 띠가 없고, 아래 모서리는 원래 L자 금선으로 돌아왔으며, 밝은 TL 세로 한 열은 사라진 것으로 보인다. 원화의 따뜻한 금속 결이 유지된다는 것은 작업 A의 시각 판단이며 독립 검수 결과를 대신하지 않는다.
- 새 검사기의 `head_reference`15–39, `raised_geometry`42–63, `verify_pewter`66–164, 기존 호출 흐름167–310을 수정 뒤 실제 파일에서 전문 읽었다. 검사기 전체 읽기 범위1–310. source-only 후보의 자세한1580개 결과는 scratch/source-only-probe.json에만 있다. 기존 R347 footprint 기록은 원본 master SHA256에 결합된 평균 기준으로 확인만 했으며 과거 records는 수정하지 않았다.
- 복원 백업: master 소유 `work/alliance-r347-120x/before/`. 선택 후보: `work/alliance-r347-120x/run-a3e58b959f/candidate-03/`. 재현 실행기: 같은 폴더의 repair.py, 등록기 install.py, source-only 검사 source_only_probe.py, 결과 기록기 finalize.py. 실제 최종 원 출력 checks-02.log, 구조화 결과 checks-02.json. 기존 register.py/record_acceptance.py는 실행하지 않았다.
- 반환 전 실제 `repair.py:1–140`을 전문 읽었다. 최종 top 금속 전체 RGB 평균 변화는 `[+0.0200964630,+0.0201969453,+0.0443127010]`이다. 흰 행 최대 비율은 FHD0.105263158/QHD0.129629630/UHD0.127536232로30% 미만이다.
- repair.py는 실행 당시 출하 파일을 입력으로 읽는 증분 수정 실행기다. 그 실행 당시 입력은 master의 before/에 보존되어 있다. 이미 등록된 현재 출하 파일을 그대로 입력 삼아 다시 실행하면 같은 초기 상태의 재생성이 아니므로, 그대로 재실행하지 않는다. 선택 candidate-03과 출하32개 출력의 실제 바이트 일치 기록을 검수 입력으로 쓴다.
- 남은 결정 대기 없음. 실기 게임 관찰 미실시. 독립 B 검수·최종 보호파일2255개 및 git index 확인·theme-done 한 줄은 master 몫이다. 작업 A는 반환 뒤 멈추며 같은 세션으로 검수 수정을 이어받는다.
