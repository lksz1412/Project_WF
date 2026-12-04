구현 완료. 독립 B 검수 대기합니다. 커밋·스테이징·푸시·삭제 없음.

- raised_step 3장: **FHD400/QHD464/UHD2 = 866화소**만 채움. 금·기존 불투명 화소·backing·마스크 밖 RGBA 차이 전부0.
- verifier: 원래 geometry aux 복원. raw count 보존, navy exact 조건의 고리만 예외. 기존604개 검사 ID·순서 유지.
- 기존 파일15개 변경: TGA3·verifier1·견본/metadata10·checks1. 비교 PNG6장 신규 생성.

실행 판정:

- `repair.py`: rc0, `PIXEL_FILL total866 RESULT PASS`.
- 첫 verifier: rc1, `KeyError: 'mean_channel_error'`. 지역변수 충돌 수정. 실패 로그 보존.
- 수정 후 verifier: rc0, **604/604, failed0, RESULT PASS**.
- `finalize.py`: rc0, `OWNED_EXISTING15 COMPARISONS6`. 범위 밖 변경은 master 소유 문서3개뿐.

기록·입력:

- [work_log.md](/D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/records/r347-124x/work_log.md:1): 전문 읽기5–18, 영향 지도20–38, aux 계약57–65, **실행 출력67–76**, B 입력87–95. 반환 전1–95 전문 읽음.
- [measurements.json](/D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/records/r347-124x/measurements.json): 정확 좌표·마스크·해시·raw count·변경15경로.
- 같은 records의 `{fhd,qhd,uhd}-gap-before-after-{1,4}x.png`6장. 실제 이전/현재 출하 합성을 같은 배율로 비교.
- 실행기·원 출력: `work/alliance-r347-124x/run-3307c83b01/`의 `repair.py`, `finalize.py`, `repair.log`, `verify.log`, `verify-fixed.log`, `checks-fixed.json`, `finalize.log`, `aux-source-evidence.txt`.

aux 실제 위젯은 0으로 단정하지 않았습니다. preset 각341행·`Skin.lua:50–72`·`stanceBar.lua:66–97`·`buttonBar.lua:199–282` 계약상 stance 버튼이 존재하면 hit rect와 고리가 **조건부로 겹칩니다**. 실제 크기·개수·가시 texture 화소·게임 관측은 미검증이며 기록에 명시했습니다. 남은 사용자 결정 없음.
