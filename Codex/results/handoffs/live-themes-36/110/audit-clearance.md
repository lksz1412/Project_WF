중대 0 · 중간 0 · 경미 0 — 최종 간격과 연계 기대값이 일치합니다.

- `ChatSetup/Chattynator.lua:179–180`:
  ```lua
  local gap = ({fhd = 24, qhd = 48, uhd = 64})[family]
  return top and gap and -(top - gap) * pixel
  ```
  앞서 확인한 upper.top 802/1118/1724에서 각각 빼면 물리 y778/1070/1660입니다.
- 불변 `Main.lua:267–272`는 반환값을 `bottom - windowTop`으로 소비합니다. uhd 시험의 `-1660 - (-1821) = 161`이며, `run.py:1784`의 상대값 161과 `:2059`의 세 절대값이 맞습니다. 본문 하단 7단위와 입력 좌우 8/24단위도 유지됩니다.
- `work_log.md:184–185`의 수정 시험 두 건은 각각 `cases=1 passed=1 failed=0`입니다. 시험은 재실행하지 않았습니다.

읽은 범위: `input.md:1–12`, `work_log.md:172–186`, `ChatSetup/Chattynator.lua:1–400·401–461`, `Main.lua:1–401`, `run.py:1778–1787·2057–2105`. 이번 변경으로 추가된 지도 밖 연결은 찾지 못했습니다.

실게임 간격은 별도 확인 대상입니다. 파일 수정·게임·삭제·스폰·커밋은 하지 않았습니다.