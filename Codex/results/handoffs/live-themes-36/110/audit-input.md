중대 0 · 중간 0 · 경미 0 — R105 수정 연계에서 새 결함은 찾지 못했습니다. 실게임 위치·한영 입력은 미검증입니다.

- `ChatSetup/Chattynator.lua:174–176`의 `return top and -(top - 20) * pixel`을 프리셋 실데이터와 대조했습니다. 입력창 하단은 fhd 782 / qhd 1098 / uhd 1704 물리 픽셀로 요청과 일치합니다.
- `Main.lua:250`은 본문 하단을 공통 7단위로 유지합니다. `:271–272`의 `BOTTOMLEFT … 8, bottom - windowTop`, `BOTTOMRIGHT … -24, bottom - windowTop`은 입력창을 별도 위치에 두며 기존 좌우 여백을 보존합니다.
- `Main.lua:332–333`의 scale 1·높이 적용, `Core/Overrides.lua:171–215`의 기존 표시·숨김 흐름을 대조했습니다. 변경 적용은 관리된 DevilForever 창의 bottom 입력 옵션으로 제한됩니다.
- 해당 시험 `run.py:2058–2104`는 세 규격에서 표시→숨김, 초안·scale·여백·본문 하단·잠금 보존을 검사합니다. 마지막 실행 기록은 `cases=1 passed=1 failed=0`입니다. 성공 시험은 반복하지 않았습니다.
- 패치 `:193–201`과 제품이 일치하며, 현재 SHA256도 기록된 `C6CB434C…12EE2EA9`와 같습니다.

연계·의도·적대 관점으로 입력 원천, 좌표 부호, 호출 순서, 활성·비활성 상태를 대조했습니다. 지도 밖 연결을 찾았으나, 이번 새 의존성인 `appearance.upper`와 기존 입력 표시 소비처는 지도에 포함돼 있어 추가 연결은 발견하지 못했습니다.

재독 범위: `input.md:1–9`, `work_log.md:137–166`, `patch-check.md:16–30`; `ChatSetup/Chattynator.lua:1–400·401–457`, `Main.lua:1–401`, `Overrides.lua:1–251`, `Skins/DevilForever.lua:1–286`, `ChatLayout.lua:1–304`; 시험 `:1769–1792·2051–2123`, 패치 `:189–205`. 프리셋은 Python으로 `appearance.upper` 좌표·크기를 추출했으며 전문 정독으로 세지 않았습니다.

파일 수정·삭제·게임·스폰·커밋은 하지 않았습니다.