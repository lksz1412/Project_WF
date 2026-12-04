중대 0 · 중간 0 · 경미 0

Round3 ‘적대’ 관점 완료. 지정 범위에서 결함을 발견하지 못했습니다. 제품② 1회와 코드③의 연계·뜻·적대 3라운드 검증을 모두 마쳤습니다.

반증 결과:

- **빈 opening 통과:** 검사기 `92행`의 `opening.any() and ...`, `253행`의 `bool(opening.any()) and ...`가 빈 마스크를 허용하지 않습니다. 뒤의 `.min()`도 빈 입력이면 예외가 나므로 성공으로 보고되는 경로는 아닙니다. 기록된 opening은 15,920 / 19,866 / 39,240화소입니다.
- **aux 누락·중복·원점·UV 오류 은폐:** 검사기 `222행`의 `sorted(actual_aux)==sorted(expected_aux) and interior_differences==0`은 타일 중복까지 비교합니다. `native_redraw_verify.py:520`의 `p["coords"] == expected`와 `shipped_ornament_samples.py:113–115`의 크기 검사·실제 UV crop도 함께 적용됩니다. 기록된 aux 타일은 2/2/3개이며 중복이 없습니다.
- **보호 검사 결과 덮어쓰기:** 현재 검사기에서 `checks.rows`, `["passed"]`, `R347_ring_exception` 잔재를 검색한 결과 0입니다. `ornament_page_checks.py:123`의 `not any(any(h.values()) for h in pages.values())`와 native 검사 `291행`의 `overlap == 0`을 다른 승인 조건이 덮어쓰지 않습니다.
- **fringe 예외 확대:** 검사기 `61행`의 `inside&=~gold`, `63행`의 추가 영역에도 `&~gold`, `86행`의 `inside&(before[:,:,3]>0)&~aux`가 있어 금선·HEAD alpha0·aux 내부를 fringe 예외에 넣지 않습니다.
- **alpha241을 불투명으로 오인:** backing 검사는 `208행`에서 `np.all(pix[:,:,3]==GLASS_ALPHA)`를 요구합니다. `finalize.py:28`은 `"The source backdrop still contributes14/255"`라고 기록합니다. 원배경 RGB 동일 화소 0을 alpha255로 바꾸어 설명한 곳은 발견하지 못했습니다.
- **UHD 경계 누락:** 검사기 `240–251행`의 aux 반개구간과 `focus=max(y,step["y"]+step["height"])`를 고정 데이터에 대조했습니다. 실제 focus는 `[760,1696,1414,1716]`으로 요청 구간 전체를 포함합니다. partial/uncovered는 `<255`/`==0`으로 구별됩니다.
- **원천 변경으로 검사 통과:** 고정 HEAD는 검사기 `22행`의 `fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859`입니다. 이번 읽기 전용 해시 대조에서 Composition·OrnamentsData·geometry·ornaments·canonical master·재료 원본 6개가 모두 시작 baseline과 동일했습니다. `repair.py:26`의 `candidate[~mask]` 보존 조건 및 Round1 실제 RGBA 결과도 일치합니다.

재독 범위:

- 검사기 `16–66, 79–99, 104–124, 200–257`.
- native_redraw_verify `269–292, 511–522, 692–731`.
- shipped_ornament_samples `97–121`; ornament_page_checks `103–126`.
- repair `16–38`; finalize `6–18, 28–34`.
- JSON은 baseline의 위 6개 파일 해시와 measurements의 opening·aux 타일·focus·alpha·fringe·마스크 밖 변경 key를 추출했습니다.

새 지도 밖 연결 없음. verifier 재실행·새 변이시험·파일 쓰기·commit 없음. 실제 게임 관측 및 runtime model·effort·usage는 미관측입니다. **전체 발주 검증 종료, 미해소 결함 0건입니다.**
