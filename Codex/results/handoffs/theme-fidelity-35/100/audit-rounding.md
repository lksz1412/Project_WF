중대 0 · 중간 0 · 경미 0

반올림 수정 1건의 해소를 확인했다. exporter:109에서 `approvedAlliance=Read(b)`로 보관하고, :112에서 정확한 2px 테두리 밖을 해당 바이트로 복원한다. :130의 `AllianceOnly` 필터로 해당 한 장만 생성한다.

실행 근거 `hud100-rounding-s0wo62w6/checks.txt:1`은 `PASS before-vs-after outside exact 2px rim RGBA difference pixels=0`이다. 버튼 내부 알파0, 테두리 알파255 유지, 기존 23,122픽셀 반올림 오차 복원과 다른 출력·before·원천 해시 보존도 기록에 있다. before·결과·갱신된 proof를 전체 표시해 대조했으며 모순은 발견하지 못했다.

정독 범위: review-rounding1, rounding-brief1, brief1–19, exporter1–138, work_log1–63, geometry1–134, run1–2, checks1–7. 재실행·파일 변경 없음.
