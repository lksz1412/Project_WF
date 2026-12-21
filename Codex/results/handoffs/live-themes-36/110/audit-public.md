중대 0 · 중간 0 · 경미 0 — 지정한 1번 재정렬과 입력 여백에서 새 결함은 찾지 못했습니다.

- `ChatSetup/Chattynator.lua:367–380`: 명시 명령으로 1번만 공통 배치 계산에 맞추고 영수증을 복구합니다. 핵심 원문은 `prepared("public")`, `receipt[1] = copyPlace(window)`입니다. 자동 Follow의 수동 이동 보호는 유지됩니다.
- `Display/Main.lua:254`: `ChatFrame1EditBox:SetPoint("TOPRIGHT", self, "BOTTOMRIGHT", -24, height + 4)`로 요청한 오른쪽 24단위 여백이 반영됐습니다.
- `run.py:1870–1906`: 현장 좌표·nil 영수증에서 명령 실행, 2·3번 보존, 이후 수동 이동 보호, 전투·미관리 프로필·명령 충돌을 검사합니다. `:1781`은 오른쪽 여백 `-24`를 검사합니다.
- 마지막 실행 기록의 `cases=2 passed=2 failed=0`을 대조했습니다. 성공 시험은 재실행하지 않았습니다.
- 현재 패치 해시 `594F6690…8A6A58B4`가 `patch-check.md` 기록과 일치하고, 변경 블록에도 `-24`가 반영됐습니다.

재독 범위: `field-fix.md:1–10`, `work_log.md:76–101`, `patch-check.md:1–18`, `ChatSetup/Chattynator.lua:1–444`, `Display/Main.lua:1–352`, `Skins/DevilForever.lua:1–286`, `ChatLayout.lua:1–304`, `run.py:1741–1800·1866–1925`, 패치 `:102–244`.

실게임의 1번 복귀·리로드 유지·한영 아이콘 실제 여유는 미검증입니다. 파일 수정·시험 실행·스폰·게임 조작은 하지 않았습니다.