# Step101 정량 검증 기록

소유: 이 폴더의 새 측정 스크립트·metrics.json·checks.json·work_log.md와 원본 복사 18장. 기존 35.2 출력과 설치본은 읽기 전용. Step102 미착수.

## 생성 전 영향 지도
| 연결 | 판정 | 처리 |
|---|---|---|
| 98/base의 미수정 6종 × 3 → 결과 hud.png | 함께 생성 | Copy-Item, 기존 경로가 있으면 중단; 바이트 해시 대조 |
| measure.py → 실제 39 PNG → metrics.json/checks.json | 함께 생성 | 읽기·측정만, 이미지 저장·재합성 없음 |
| 98/geometry.json과 convert-base.ps1 | 확인만 | 좌표·크기 입력과 생성자 전문 확인 |
| 99/100 exporter·work_log·100/before4장 | 확인만 | 승인 변경 범위와 선행 실행 근거; exporter 재실행 없음 |
| 98/protected.json → 원본 파일 | 확인만 | 모든 기록의 파일을 읽기 전용 SHA256 대조 |
| 같은 값·소비자·쌍둥이·잠근 시험 | 확인만 | rg geometry.json/metrics.json/measure: 기존 측정 소비자 없음, 두 exporter만 geometry 사용; 기존 계약 변경 없음 |
| 코드 호출·반환·빈 값 | 함께 확인 | main→measure→read/contrast/mask, 전체 39경로 실제 실행; 출력은 수치와 예외이며 FAIL을 이미지 수정으로 우회하지 않음 |
| 치환 한 줄 | 해당 없음 | 신규 파일만 생성 |

단위: 원본 복사 → 측정 함수와 변경 범위 → 39행 집계·원본 해시. 각 단위 본문을 읽고 입력과 출력을 대조한다. 게이트는 전체39개를 실제로 읽는 프로그램 실행과 JSON 행 수 확인. 기존 제작의 PNG 재저장·분할재조립 검사는 99/100 기록을 인용하고 재실행하지 않는다.

알려진 비교 주의: master가 보고한 alliance/UHD before 대비 허용 프레임 밖 RGB 반올림 차이는 측정하여 별도 예외로 남긴다. 알파와 원본 파일 해시 보존과 구분한다. 실제 게임은 미검증.

첫 실행: python Codex/results/handoffs/theme-fidelity-35/101/measure.py --run-directory D:/Projects/Project_WF/_local_only/hud101-g2e07zvx. FAIL: C: 외부 원천과 D: 작업경로 사이 os.path.relpath가 불가. 원 출력은 해당 scratch/run.txt. 이미지 변경 없음. 수정 전 영향: relative()와 JSON source_roots만 함께 고침, 이미지 입력·측정식·복사본은 확인만. 외부 원천은 external/visualizations/ 아래 상대경로로 적고 checks.json에 앵커를 기록한다.

측정 실행 완료(원 출력 hud101-ttrv5v1g/run.txt): MEASURED rows=39 protected=772 missing=0 mismatched=0. 초기 진단은 가로띠 전체 불투명을 추가 조건으로 두어12조합을 예외로 표시했으나 원 계획 요구가 아니다. 실제 가로띠는 기존 반투명 픽셀이 있고 알파 최솟값71~247, 구멍은0. 상태띠는 별도이며39개 모두255다. aux의 얼라 원본 두꺼운 가로띠8/13/20행은3184/6006/13080픽셀, source와RGBA차이0이다. 수정 전 영향: boundary 판정은 alpha0인 틈 검사로 바로잡고 비불투명 수치는 진단으로 보존; aux는 원본 프레임 마스크와 신규 침범을 구분. measure→metrics/checks만 함께 갱신, 이미지 입력과18복사본은 확인만. 부모의 추가 메시지와 실제 수치 대조를 근거로 한 분류 정정이다.

## 최종 실행과 판정
명령: python Codex/results/handoffs/theme-fidelity-35/101/measure.py --run-directory D:/Projects/Project_WF/_local_only/hud101-p9bv5b52
원 출력: D:/Projects/Project_WF/_local_only/hud101-p9bv5b52/run.txt. Python 파일 읽기·측정만 사용했다. 프로그램 종료코드0은 측정 완료를 뜻하며 모든 게이트 통과를 뜻하지 않는다.
판정: MEASURED rows=39 protected=772 missing=0 mismatched=0 exceptions=1.
판정: PASS 39 native RGBA PNG dimensions; 39 Dominos openings nonzero alpha pixels=0; 39 status alpha min=255 and white contrast p95>=4.5.
판정: PASS 18 untouched copies SHA256 identical to 98/base. 원본 보호 목록772개 SHA256 변경0, 누락0.
판정: PASS panel boundary rectangles zero-alpha holes=0; actual border rectangles are geometry.json coordinates, no relocation or input writes.
판정: PASS aux new ornament pixels=0; action/map unexpected alpha pixels=0. 일반 행동·맵 배경 alpha92, 얼라0은 허용된 배경이다. 원본과 대조 가능한37개는 행동·맵 RGBA차이0; 트롤 저해상도2개는 전용 재질 조립이며 alpha92 및 100 실행기록과 호출범위로 구분했다.
판정: PASS alliance three chat interiors alpha176 on every resolution. 각 채팅칸 alpha histogram과 회색128/192/255 위 수치 대비는 metrics.json 각 행 chat에 기록.
판정: EXCEPTION alliance/uhd vs 100/before outside 2px Dominos rim: RGB changed pixels=23122, max channel delta=4/255, alpha changed pixels=0. all_gates_pass=false를 유지했다. 다른 세 종 UHD는 before 대비 RGBA차이0.
기준 source(원본 레이어/98 base)에 대한 지정 변경영역 밖 RGBA차이는 대조 가능한37개 모두0이다. 위 alliance 예외는 100/before와의 대조이므로 서로 다른 비교 기준을 섞지 않는다.
얼라 aux 기존 프레임: FHD y52..59의8행3184픽셀, QHD y57..69의13행6006픽셀, UHD y80..99의20행13080픽셀이며 원본과RGBA차이0. 다른 테마의 QHD/UHD 일반 가로띠가 aux에 들어온2/4행도 기존 디자인이다.
가로띠 전체 불투명 여부는 추가 진단이며 게이트에서 제외했다. 기존 가로띠 일부 alpha71~247은 그대로 보존됐다. 맨 밑 상태띠alpha255 요구와 구분했다.

| 테마 | 상태 대비 FHD/QHD/UHD | 채팅 회색128 대비 범위 | 회색192 | 회색255 |
|---|---|---|---|---|
| devil | 14.743/15.134/14.367 | 7.054–7.054 | 3.871–3.871 | 2.330–2.330 |
| human | 6.516/7.105/5.231 | 6.803–6.803 | 3.751–3.751 | 2.269–2.269 |
| gnome | 4.593/5.058/5.662 | 7.053–7.053 | 3.871–3.871 | 2.330–2.330 |
| nightelf | 10.135/10.950/7.938 | 6.543–6.543 | 3.625–3.625 | 2.204–2.204 |
| skyborne | 6.403/12.423/11.304 | 5.824–6.953 | 3.544–3.823 | 2.306–2.306 |
| skyborne-horde | 6.686/8.575/10.337 | 5.964–7.148 | 3.622–3.917 | 2.354–2.354 |
| orc | 12.695/12.695/12.695 | 7.115–7.115 | 3.901–3.901 | 2.346–2.346 |
| tauren | 6.157/6.161/5.747 | 6.992–6.992 | 3.842–3.842 | 2.315–2.315 |
| horde | 7.251/6.904/5.767 | 7.115–7.115 | 3.901–3.901 | 2.346–2.346 |
| alliance | 7.387/7.387/7.353 | 11.323–12.382 | 8.305–9.136 | 6.133–6.738 |
| undead | 11.412/11.586/11.819 | 8.549–8.562 | 5.983–5.993 | 4.297–4.303 |
| dwarf | 6.498/4.945/4.768 | 6.904–6.981 | 3.799–3.836 | 2.303–2.313 |
| troll | 11.933/12.069/10.291 | 6.983–6.996 | 3.837–3.844 | 2.313–2.316 |

위 대비는 흰색과 채팅 배경 합성 상대휘도95백분위의 비다. 외곽선 효과·글꼴·게임 렌더링은 시험하지 않았다. 일부 밝은 배경 채팅은4.5 미만이며 그 수치를 숨기지 않는다. 계획의4.5 게이트는 상태띠에 적용된다.

## 정독과 실행 연결
사용자가 제공한 AGENTS 전문을 적용했다. 프로젝트/작업위치 AGENTS.md 파일은 발견되지 않았다. 생성 코드의 호출은 main→measure→source_and_allowed/read/contrast/differences→metrics/checks이고39조합과원본772경로를 실제 실행했다. 최종 measure.py를 처음부터 끝까지 다시 읽었다. 정독한 텍스트의 실제 행 범위는 아래와 같다. protected.json은 해시 자료 목록으로 모든772기록을 파싱해 실제 파일을 읽었다. metrics.json 역시 수치자료39행 전부 파싱하고 집계했다. 이미지 육안 검수나 게임 시험을 수행한 것으로 세지 않는다.
- Codex/plans/2026-12-21-theme-fidelity-plan.md 1–117 (전문).
- Codex/plans/2026-12-21-theme-fidelity-phase35.3-세부계획.md 1–4 (전문).
- Codex/results/REQUEST_LEDGER_phase35.3.md 1–6 (전문).
- Codex/results/handoffs/theme-fidelity-35/101/brief.md 1–2 (전문).
- Codex/results/handoffs/theme-fidelity-35/98/geometry.json 1–134 (전문).
- Codex/results/handoffs/theme-fidelity-35/98/convert-base.ps1 1–73 (전문).
- Codex/results/handoffs/theme-fidelity-35/99/export-layout.ps1 1–132 (전문).
- Codex/results/handoffs/theme-fidelity-35/99/work_log.md 1–64 (전문).
- Codex/results/handoffs/theme-fidelity-35/100/export-layout.ps1 1–135 (전문).
- Codex/results/handoffs/theme-fidelity-35/100/work_log.md 1–48 (전문).
- Codex/results/handoffs/theme-fidelity-35/101/measure.py 1–247 (전문).
- Codex/results/handoffs/theme-fidelity-35/101/checks.json 1–21 (전문).
- C:/Users/lksz1/.agents/skills/skill_LKS_original_communication-decisions/references/policies/feedback_flow_interruption.md 1–66 (전문).
- C:/Users/lksz1/.agents/skills/skill_LKS_original_plan-execution/references/policies/feedback_unit_loop.md 1–73 (전문).
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_code_comment_discipline.md 1–41 (전문).
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_post_edit_runtime_verification.md 1–46 (전문).
- C:/Users/lksz1/.codex/tools/banned_lexicon.json 1–75 (전문).

소유 신규파일: hand/101/measure.py, metrics.json(39행 자료), checks.json, work_log.md; 미수정6종×3규격 hud.png18장. 최초 탐색의 경로열거는 PNG진단파일까지 폴더로 가정하여 실패했고 읽기만 했으며 출력 생성 없이 테마목록을 명시해 재조회했다.
남은 조치: alliance UHD before 비교 예외를 원 제작 담당에게 전달해야 한다. 이 작업에서는35.2 이미지를 고치지 않았다. 기존 제작·재조립·round-trip 검사는99/100 work_log의 실제 PASS 행을 선행근거로 사용했다. Step102는 별도 발주 대기, 게임 미검증. commit·정리삭제·설치본 변경 없음. 재호출 시 brief/규칙/이 기록/measure.py/지정 비교입력을 다시 읽고 같은 스크립트에서 필요한 측정만 갱신한다.

## alliance UHD 1행 연계 갱신
수정 전 영향: 100이 수정한 alliance/uhd/hud.png를 기존 measure.measure()로 읽음 → metrics 해당1행과 checks 전체 집계만 함께 고침. 나머지38행은 확인만·실행 제외·기록 보존. measure.py·입력원본·그림·코드 계약·소비자·사본·잠근 시험은 무변경, 치환 한 줄 해당 없음. 선행 metrics/checks/log는 D:/Projects/Project_WF/_local_only/hud101-update-1g3h6m33에 Copy-Item으로 보존. update-brief1행, 기존 brief1–2, work_log1–86, 100/work_log1–64, audit_log1–18 및 audit-rounding/rounding-coverage 전문을 읽어 수정과 독립검수 근거를 확인했다. 실제 행수는 실행 뒤 기록으로 보완한다.

실행 명령: python D:/Projects/Project_WF/_local_only/hud101-update-1g3h6m33/update-metrics.py (runpy.run_path로 변경 없는101/measure.py의 measure()를 alliance/uhd에만 호출).
원 출력: D:/Projects/Project_WF/_local_only/hud101-update-1g3h6m33/run.txt.
판정: PASS updated only alliance/uhd metrics row; other 38 rows identical and not remeasured.
판정: PASS before outside 2px rim RGBA pixels=0, alpha pixels=0, max RGB delta=0.
판정: PASS status alpha255, white contrast p95=7.3530160059522895, Dominos opening alpha pixels=0.
판정: AGGREGATED rows=39 prior_protected=772 prior_missing=0 prior_mismatched=0 exceptions=0 all_gates_pass=True.
보호 원본772개는 앞선 통과 기록을 보존하여 합산했으며 이번에는 재검사하지 않았다. 해당1장의 상태띠·채팅·경계·aux·보호영역·before 비교는 기존함수에서 실제 재측정했다. 예전23,122픽셀 예외는 해소됐으며 위의 과거 기록은 이력으로 남긴다. 이번 수정으로 measure.py·그림·설치본·나머지38행은 변경하지 않았다. 갱신된checks 전문을 다시 읽고 metrics의38행 동일성을 실제assert로 검증했다.
이번 재독의 정확한 행 범위(앞선 수기 범위 보완):
- Codex/results/handoffs/theme-fidelity-35/101/update-brief.md 1–1 (전문).
- Codex/results/handoffs/theme-fidelity-35/101/brief.md 1–2 (전문).
- Codex/results/handoffs/theme-fidelity-35/100/work_log.md 1–63 (전문).
- Codex/results/handoffs/theme-fidelity-35/100/audit_log.md 1–16 (전문).
- Codex/results/handoffs/theme-fidelity-35/100/audit-rounding.md 1–7 (전문).
- Codex/results/handoffs/theme-fidelity-35/100/rounding-coverage.md 1–6 (전문).
- Codex/results/handoffs/theme-fidelity-35/101/work_log.md 1–81 (전문).
- Codex/results/handoffs/theme-fidelity-35/101/checks.json 1–13 (전문).
남은 결정 대기 없음. Step102 미착수, 실제 게임 미검증, commit·삭제 없음. 반환 후 멈춘다.
