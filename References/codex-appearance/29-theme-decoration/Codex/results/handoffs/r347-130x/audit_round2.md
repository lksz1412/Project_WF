중대 0 · 중간 0 · 경미 0

Round2 ‘뜻·의도’ 관점 완료. 13:0x와 현재 코드 사이의 의미 불일치는 발견하지 못했습니다. Round3은 수행하지 않았습니다.

반증 시도와 근거:

- **복원 범위가 넓어졌는가:** `repair.py:22`의 `mask=(head[:,:,3]==0)&(start[:,:,3]>0)`와 `25행`의 `candidate[mask]=head[mask]`는 추가된 불투명 화소만 HEAD RGBA로 복원합니다. `26–28행`은 마스크 밖·금선·원래 투명 영역 보존을 각각 검사합니다. Round1의 전체 RGBA 대조 결과와 일치합니다.
- **기존 R347 경계까지 철회했는가:** 검사기 `86행`의 `fringe=inside&(before[:,:,3]>0)&~aux`, `93행`의 canonical RGB·alpha255 검사는 고정된 기존 경계 보존 결정과 같습니다. 추가 고리를 남기는 예외로 확대되지 않았습니다.
- **바 아래 바탕과 위 장식을 혼동했는가:** `Composition.lua:500`의 `tileArea(..., "BACKGROUND", 0)`와 검사기 `219–222행`의 frame·layer·sublevel·전체 aux 타일·내부 RGBA 조건이 해당 요청을 표현합니다.
- **보호 검사를 약화했는가:** `ornament_page_checks.py:104–106`은 aux·기존 패널·모든 full_button을 검사 영역에 포함하고, `123행`은 `not any(any(h.values()) for h in pages.values())`를 요구합니다. 제거된 고리 예외를 다른 허용 조건으로 옮긴 곳은 발견하지 못했습니다.
- **‘배경 화소 0’을 완전 불투명으로 표현했는가:** 검사기 `253행`은 투명 구멍과 원배경 RGB 동일 화소를 검사하고, `255행`은 반투명 화소도 별도 기록합니다. `finalize.py:28`의 원문은 `"The source backdrop still contributes14/255 through the unchanged translucent backing"`이며 alpha241을 불투명으로 주장하지 않습니다.
- **누출 0을 새 합격 조건으로 강제했는가:** 검사기 `252행`의 `"diagnostic, not a zero-leak acceptance rule"`과 실제 `253행` 조건이 일치합니다. 누출 측정값은 합격 조건에 들어가지 않습니다.
- **배경 비교가 다른 원천을 썼는가:** 새로 읽은 `preview_devil_gameplay.py:15–17`의 CAPTURE_HASH·WALL, `native_redraw.py:375–378`의 hash 검증, `shipped_ornament_samples.py:193`과 검사기 `236행`의 동일 crop·크기·LANCZOS fit을 대조했습니다. 기존 합성과 새 비교가 같은 배경을 사용합니다.

읽은 범위:

- 첫 커버: `preview_devil_gameplay.py:1–149` 전문.
- 재독: 지정 brief `438–446`; 검사기 `43–125, 211–257`; theme-extensions `1–25`; shipped_ornament_samples `124–126, 182–224, 264–284`; native_redraw `21–30, 375–378`.
- 재독: repair `20–43`; finalize `21–29`; Composition `74–82, 129–135, 495–504`; ornament_page_checks `103–126`.
- 나머지 미변경 영역은 Round1 전독과 기록된 해시·실행 근거를 유지해 판단했습니다.

새 지도 밖 연결 없음. 파일 쓰기·verifier 재실행·새 변이시험 없음. runtime model·effort·usage는 미관측입니다. Round3 발주를 기다립니다.
