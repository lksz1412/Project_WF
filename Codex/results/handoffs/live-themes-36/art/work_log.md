# R64 포맷 변환 기록
- 읽은 범위: 제공 AGENTS와 발주 전문. brief.md, REQUEST_LEDGER_phase36.1.md, REQUEST_LEDGER_phase35.3-rev.md, 2026-12-21-theme-fidelity-plan.md, TRIAGE_phase35.3.md, field.md 및 지정 flow_interruption/full_file_read_required 정책 모두 1행부터 끝까지.
- WholeFrames.lua는 배치 데이터로 읽고 해당 좌표 추출. 화면 출력 절단은 전문 정독으로 세지 않음.
- 첫 명령 정규식 매칭 0건. 부모에게 즉시 알림. 출력 파일 없음. 종료 패턴 수정 후 PowerShell 1회 Format32bppArgb LockBits/Marshal.Copy BGRA 행 복사.
- 186조각 중 변경 78개 출력, 동일 108개 생략. 헤더/패딩/푸터 보존. 게임 경로 읽기 전용.
- 자체검사 1회 Python Pillow 읽기: 16장 재조립 RGBA 차이 모두 0. 변경 파일 헤더/길이/푸터 일치.
- 산출 D:/Projects/Project_WF/_local_only/art36-delivery/ready/Themes 및 manifest.json, verification.txt. 삭제/commit 없음.
