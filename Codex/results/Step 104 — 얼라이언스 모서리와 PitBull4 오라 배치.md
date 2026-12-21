# Step 104 — 얼라이언스 모서리와 PitBull4 오라 배치

## 수행
[Phase 36.1 착수 — 마스터 플랜 재독] R67이 36장 기본안과 설치·리로드를 승인했다. R67~69에 따라 104의 첫 작업으로 얼라이언스 단축바와 채팅창의 공통 경계와 두 바깥쪽 모서리를 맞췄다. R71~74로 최종 마감은 두 바깥 모서리 직각과 두 금선으로 교체했다. R70 마나 원인은 104/mana.md에서 확인했다. 이어서 시험 효과가 들어간 첫 그룹의 실제 표시 높이를 반영했다.

## 근거·판단
4K 원본의 배치 y189에서 밝은 색(예시 RGB 252,245,215)의 알파 88이 기존 FixAlliance에서 255로 바뀌었다. 중앙의 채팅창 금선은 y212에서 별도 바 테두리에 가렸다. 기존 35장 원본을 유지한 채 장식 이외의 공통 경계에 한 금속 프로파일을 쓰고 양쪽 기둥은 직각으로 바꿨다. 이전 수정본은 단축바 금선까지 지워졌다. 세로 금선을 하단까지 연결하고 4K 그림 y193~194에 밑변을 따로 넣었다. 채팅창 금선은 y212~213에서 전체 너비를 잇는다. 배치 기준 1080·1440·2160의 구멍 침범 0. 밝은 줄의 초기 직각판 4K 첫 두 행 채널 최댓값은 68. 모의 배치 높이는 114, 바깥 묶음은 116부터. 실제 전투 경로는 변경하지 않았다.
| 곳 | 영향도 | 근거 |
|---|---|---|
| 승인 계획 및 36.1 세부계획, 대장 | 함께 고침 | 16장·39장·§11·R67~75 대조. 대상은 계획과 별도 새 경계, 이전 기록·사본·시험·파서 변경 없음 |
| 얼라이언스 3규격 | 함께 고침 | 104/work_log.md 첫 영향 지도. 35 원본·배치 소비자 확인만 |
| Layout.lua, 시험, 배포용 패치 | 함께 고침 | 같은 기록 오라 영향 지도. 실제 효과와 전투 컨테이너 확인만 |

읽은 범위는 36장 계획 1~137, 36.1 세부계획 1~9, 대장 1~19, 기존 36/field.md 1~13과 art/delivery 1~11, cycle 1~2, 이전 100/export-layout.ps1 전문 및 98/geometry.json 좌표 값, 104/brief·checks·review-brief·work_log·compile-alliance.ps1 전문, 3규격 출력과 4K 양끝, 설치본 Layout/Update/Forever/Aura의 범위는 field.md 및 작업 기록 참조. V2.lua 1~231, 두 load XML 전문, pitbull4runtime/run.py 1~345·346~705·706~1080·1081~1438 및 새 53행, patches.py 전문, 생성 패치 변경 hunk 대조. 105 포맷 준비 105/convert-brief와 convert-log 전문. 복구 및 세션별 읽은 범위는 field.md, 104/work_log.md와 감사 기록 참조.

복구 2026-12-21. session-recovery 1~21, compaction_recovery 1~98, home AGENTS 1~153(44~66 잘린 구간 재독), D:/Projects/AGENTS 1~80. config에서 project_doc·fallback 지정 미발견. communication_style 1~87, flow_interruption 1~66, plan-execution 1~138·139~291, multi-session-orchestration 1~147·148~292, transcript-reading 1~23, record-formats 1~91. C:/Users/lksz1/.codex/sessions/2026/12/20/rollout-2026-12-20T22-57-37-01a293be-61ce-7ad3-9767-15ee8600293c.jsonl, compacted 5003·7289 경계. response_item role=user content text 및 timestamp의 5152·5230·5351·5639·5720·6008·6104·6183·6272·6832·6849·6863·6915·6941행과 대장 36.1 1~19 R61~74 일치. 별도 queue 형식 미관측. 35.3-rev Result 1~49, 36 계획 1~137, 현재 104 작업 기록 1~86, 실행 확인 1~7, 마나 1~3, compile 1~97, Layout 1~571, 추가 시험 53행, 직전 art/delivery 1~11, 세부계획 1~9. 이전 대비 git numstat 계획 24/24, 코드 19/3·시험 +53·패치 54/8, 세 규격 출력 6개, 급감 없음. 계획과 세부계획 재독, Step 103 1~24, 같은 Result 1~49, SESSIONS 1~10, TRIAGE 1~4, field 1~13. 인계 Codex v0.1.0 1~114, v0.1.1 1~25, v0.1.5 1~16, Claude v0.1.0 1~95 및 v0.1.5 1~136·137~286·287~454·455~587. 실행 적용 원본은 field.md 13행 중 적합한 파일(결정 요청·계획 검토 제외) 및 change-control 1~23, code_ownership_scope 1~83, code_comment_discipline 1~41, post_edit_runtime_verification 1~46, handover 1~43. 사용자 추가 결정 없음.

R75로 작업 중 다시 검토했다. 단색과 접점이 남은 1차 직각판은 폐기했다. 기둥이 4K x417에서 시작하는데 x433부터만 연결하던 오류를 확인했다. 원래 금색 단면의 밝은 부분과 음영·결을 수평 맞댐에도 살렸다. 중간판에서 확인한 가로 틈과 검은 띠도 수정했다. 두 금선의 밝은 부분이 양옆과 만나는지 및 기둥 안팎의 명암을 확대와 실물 크기로 확인했다. 104/checks.md 8행은 최신 측정이다.
| 곳 | 유형·찾은 방법 | 영향도 | 이유 |
|---|---|---|---|
| 104/material-brief.md, material-check.md 및 work_log.md | 같은 수치·사용처·검사·출력, 세 규격 재조립 및 수직 단면 | 함께 고침 | 같은 A가 재질과 실제 기둥 범위 수정. 전체 지도는 위 발주와 해당 작업 기록 |
| Codex/docs/HANDOVER_v0.1.5.md, 36장 계획·대장·처리표·세션 | 이력·연계 파일 검색과 지시 대조 | 함께 고침 | 직각·재질·검수 시점 명시, 이력 보존. 별도 파서·자동 시험·생성 사본 없음 |
| 다른 테마·마나·계정·미터기 | 원본·해시·이웃, 104/mana.md 및 field.md | 확인만 | 대상 외 원본 유지 |
추가 범위는 104/brief 1~6, square-brief 1~5, audit-initial 1~9, material-brief 1~11, material-check 1~5, audit-square 1~16, material-review 1~9와 보강 문구, compile 1~110, work_log 1~127, 검수 원문과 검수자의 정독 범위는 104/audit_log.md 참조. R75 7604행을 요청 대장 20행 및 36.1 계획 10행에 편입했다. 오라 호출부 재대조는 Update 1~423·424~835·836~1223, Forever 1~320·321~630, Aura 1~151, pitbull4runtime/run.py 1~345·346~705·706~1100·1101~1491이다.

## 변경·생성 파일
게임 적용 전 사본은 Collection/AddOns/DevilForever_Appearance/Themes/alliance/Whole 하위 10개 변경 조각과 PitBull4/Modules/Aura/Layout.lua. 조립 기준 그림은 Codex/results/live-themes-36/alliance, 수행 근거는 Codex/results/handoffs/live-themes-36/104. 35장 원본 및 계정 설정 직접 변경 없음.

## 게이트
104/work_log.md 및 checks.md. 34개 조각 재조립 오차·중복·누락 0. 기존 38px 겹침 재현 후 간격 2px, 28건 통과, 실제 크기 조합 271건 겹침 0. Git diff 실행 오류는 권한 검토 뒤 별도 사본에서 패치 생성과 재적용으로 해결했다. 패치 원본 73개 파일의 적용·일치 검사 실패 0. 패치의 diff 문맥 공백과 기존 줄바꿈은 그대로 유지한다.

104/audit-initial 및 audit-square의 도중 결과를 최종 통과로 세지 않았다. R75 시각의 중간 2건(단색, 은색 기둥 경계)은 104/compile-alliance.ps1의 실제 금테·기둥 폭과 보호 검사를 바꿔 해결했다. 104/audit_log.md 최종 시각 10관점과 코드 3관점, 중대 0·중간 0. 2026-12-21 20:34~20:39 검수. 1080에서 양 끝 금테 옆 x55와 대칭 위치에 1픽셀 폭 갈색 마감이 보인다. 실물 y114~120과 세로부 참조를 대조했다. 주 금테는 이어져 있어 경미 1건으로 남겼다. 원본 39장은 4ddb4aba의 git 객체와 전부 일치한다.
검수 담당의 실제 모델·강도·입력·캐시 입력·출력·추론 및 개별 검수 비용 미관측. 실제 전투 미검증.
## 다음
105에서 트롤·투명판을 등록하고 데빌2를 제외한다. 게임 설치는 107에서 한다.
기록시각 2026-12-21T20:39:37.6935702+09:00