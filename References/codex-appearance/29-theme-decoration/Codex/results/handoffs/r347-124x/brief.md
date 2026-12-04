# R347 검수 12:4x · Step96 발주

사용자 지정 원문: D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-30-review-round1.md 마지막 절. 기존 승인 작업의 후속 국소 수정이다. 별도 재기획·범위 확대 없이 진행한다.

1. raised_step 금 테 바로 아래 투명 틈: FHD 400개, QHD 464개, UHD 2개. 기존 남색 고리와 같은 canonical master 남색 공식으로 RGBA를 채워 alpha255. 이 mask 밖 픽셀 변화0.
2. References의 alliance_redraw_verify.py에서 공용 보호 사각형을 geometry aux로 복구한다. 올바른 원화 남색 고리만 예외로 두고 원래 보호 개수와 raw 측정을 보존한다. 보조 바 요소와 고리의 실제 겹침을 확인·기록한다. 실제 클래스별 stance의 hit 영역은 aux 원점에서 시작할 수 있으므로 조건부 겹침과 실게임 미관측을 구별한다. master 최초 가정인 실제 요소 겹침0을 완료 조건으로 강제하지 않는다.
3. 출하 파일 소비 견본과 metadata·검사 결과만 재생성한다. 제품②/P4/연계1회, 코드③/P3/연계·뜻·적대3라운드의 독립 검수. 이미 통과한 무관한 앞단 시험은 반복하지 않는다.

금지: Composition.lua·Collection/tools·tests·다른 테마·troll·기존 원화·과거 결과·commit·stage·push. 최신 절에 theme-done 요구가 없어 추가하지 않는다. master는 계획·요청 대장·handoffs·Step96/Result/Ledger만 맡는다. A는 지정 제품·검사기·소비 견본과 records/r347-124x만 맡는다. 타인 변경을 되돌리지 않는다.

| 곳 | 유형·찾는 방법 | 영향도 | 이유 |
|---|---|---|---|
| raised_step 3장·verifier의 raised_geometry/verify_alliance/verify_pewter | 같은 값·규칙; 지정 brief·현재 코드·알파 실측 | 함께 고침 | 틈·ring mask·geometry aux 검사 정합 |
| alliance 출하 견본·metadata·checks | 읽는 쪽; shipped/native의 실제 호출 흐름 | 함께 고침 | 제품 변경이 소비되는 출력 |
| canonical master·geometry·HEAD·기존 repair | 입력 생산자; 픽셀 좌표·스키마 대조 | 확인만 | 원천·기존 조건 보존 |
| native_redraw_verify·ornament_page_checks·shipped_ornament_samples·final_runtime·Composition.lua | 호출측/피호출측; 함수 인자·반환·보호 범위·실제 배치 | 확인만 | 실제 소비 흐름·공용 검사 계약 보존 |
| Collection/tools·tests | 잠근 시험·소비 계약 검색 | 확인만 | 수정 금지; 관련 실제 verifier 실행으로 이번 변경 확인 |
| 쌍둥이 출하 PNG | 생성물 목록·hash 대조 | 함께 고침 | 생성 경로로 갱신, 수작업 그림 수정 없음 |
| 다른 테마·troll·과거 records | 시작 해시·git diff | 영향 없음 | 사용자 금지·과거 기록 보존 |

A가 작성한 영향 지도 전 행·찾은 방법·실행 판정 줄은 records/r347-124x/work_log.md가 원본이다. master 시작6360개 파일 해시·HEAD/index는 work/alliance-r347-124x/baseline.json, 수정 대상 사본132개는 같은 폴더 before/에 있다. 새 실행은 새 폴더, 작업 중 삭제 정리 금지.
