# 106 설치 전 해시·복구 모의 작업 기록

실행: brief.md:9~75의 PowerShell 코드 구간을 그대로 추출하여 실행했다. 종료 코드 0. 신규 출력 경로 4곳과 이 기록 파일이 없음을 실행 전에 확인했다. 제품 코드 작성·수정, 게임 쓰기·조작, 삭제, 커밋은 수행하지 않았다.

## 실행 출력과 판정

- `changed 17`: 기존 파일 교체 대상 17개.
- `new 38`: 트롤 Whole 조각 34개, 문장 1개, 이름 그림 3개.
- `retired 97`: 데빌2 테마 파일 94개와 이름 그림 3개.
- `current and backup intact 1699`: 백업 목록 1,699개에 대해 게임 현재 파일·백업·보존 해시 일치. 신규 대상의 게임 경로 기존 파일 없음.
- `stage and restore passed 55 97`: 선별 복사 55개와 제외 대상 97개의 복구 모의 통과.
- 지정 명령의 교체 17·신규 38·제외 97개, 허용 경로, 대소문자 중복, 링크·junction, 복사 해시 및 복구 해시 assertion이 모두 통과했다. 105 시험은 반복하지 않았다.

생성 위치는 `D:/Projects/Project_WF/_local_only/wf36-r67/` 아래 `staged` 55파일, `restore-test` 114파일(기존 교체 17+제외 97), `restore-new` 38파일, `approved-install.json`이다. 데빌2는 게임에서 변경하지 않고 복구 모의 사본에 보존했다. 출력 폴더는 모두 새로 생성되었다.

## 영향 지도

brief.md:3~8의 지도를 적용했다. 확정 제품·build.runtime_files와 게임·backup은 확인만, staged·restore-test·restore-new·approved-install.json은 신규 생성, 설정·이전 기록·다른 애드온은 변경 대상 밖이다. 치환 작업은 없다. 소비자는 Step107 총괄이며 실제 설치 판단은 이 작업 범위 밖이다.

## 판단 근거로 읽은 범위

- 대화로 제공된 사용자 AGENTS 지침 전문 및 본인 발주문 전문.
- `D:/Projects/AGENTS.md:1~80` 전문. 작업 루트와 hud35에는 AGENTS.md 파일이 없었다.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_communication-decisions/references/policies/feedback_flow_interruption.md:1~66` 전문.
- `C:/Users/lksz1/.agents/skills/skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md:1~57` 전문. 처음 묶음 출력의 절단 구간은 개별 재독으로 보충했다.
- `Codex/plans/2026-12-21-live-themes-plan.md:1~138` 전문(늘 지킬 제약 포함).
- `Codex/plans/2026-12-21-live-themes-phase36.2-세부계획.md:1~8` 전문.
- `Codex/results/REQUEST_LEDGER_phase36.2.md:1~15` 전문.
- `Codex/results/handoffs/live-themes-36/TRIAGE_phase36.2.md:1~2` 전문.
- `Codex/results/handoffs/live-themes-36/106/brief.md:1~76` 전문.

## 자체검수 1회

실행 출력과 지정 명령의 기대 수량·허용 목록을 대조하고, 생성 파일 수를 읽기 전용으로 확인했다. 55=17+38, 복구 기존 사본 114=17+97, 신규 분리 사본 38로 일치했다. 충돌·assertion 실패 없음. 실제 설치·리로드·게임 표시는 수행하지 않았으므로 미검증이다.
