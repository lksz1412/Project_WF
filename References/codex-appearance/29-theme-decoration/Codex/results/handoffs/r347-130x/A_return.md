구현 완료. 독립 검수 대기다.

- 고리 **16,052화소**를 HEAD의 투명 RGBA로 복원했다. 고리 밖·금선·기존 경계 변화0.
- 설정에 `backingInset: {"aux": 0}` 추가. aux 고리 예외 제거, 전체 바탕 배치·RGBA 검사 강화.
- 실제 검사 **607/607 PASS**. 기존604개 검사 ID·순서 유지, 새 검사3개 추가.
- 안쪽 투명 구멍0, 바깥 남색 노출0. UHD y1696–1716도0. 기존 바탕 alpha241은 유지했다.
- 기존 파일17개 변경. 시작 해시 대조에서 허용 밖 기존 파일 변화0. 커밋 없음.

기록: `References/codex-appearance/29-theme-decoration/faction-redraw/alliance/records/r347-130x/`

B 입력: verifier1–345·설정 JSON·raised_step3장과 before 사본·measurements.json·비교PNG6개·소비 견본·checks/sample-sources 및 영향 지도 연계 파일. 실행 근거는 `work_log.md:51–64`, 읽은 범위는5–13행이다. scratch 실행기는 `work/alliance-r347-130x/run-c739990aee/repair.py`·`finalize.py`; verifier 재실행은 필요 없다.

결정 대기 없음. 실게임 관측은 미실시다.
