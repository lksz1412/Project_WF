중대 0 · 중간 0 · 경미 0 — 지정한 역방향 한 행 이동 결함은 해소됐습니다.

`ScrollingMessages.lua:64–65`에서 음수 행 위치를 유지하고, `:325–326`에서 새로 표시한 메시지의 행 수로 환산합니다.

```lua
self.lineOffset = offset
```

```lua
elseif (self.lineOffset or 0) < 0 then
  self.lineOffset = math.max(0, rows + self.lineOffset)
```

따라서 지정 사례 `(2,0) → -1 → (1,1)`이 이어집니다. `run.py:1707–1712`는 이 경계와 다시 앞으로 한 행 이동한 `(2,0)`까지 검사합니다. 한 행 왕복·양끝 경계·일반 창·새 메시지 수신 검사도 확인했습니다.

실행은 반복하지 않았습니다. `work_log.md:73–78`의 해당 수정 시험 `cases=1 passed=1 failed=0`을 원문과 대조했습니다. 패치 변경 블록도 제품과 일치하며, 현재 패치 SHA256은 기록된 `B27F5586F1BB06E4521517107A41240B47EA3B117C9F34BC213AAFF86966D090`과 같습니다.

재독 범위:

- `ScrollingMessages.lua:1–344`
- `Buttons.lua:1–394`
- `API/CustomTab.lua:1–72`
- `run.py:1642–1755` — 해당 시험 전문 포함
- `Chattynator.patch:245–360` — 스크롤 변경 블록 전문
- `audit_log.md:1–56`, `patch-check.md:1–12`, `work_log.md:73–78`

버튼의 스크롤 상태 소비와 전투 기록 탭 연결에서 이번 수정으로 생긴 추가 결함은 찾지 못했습니다. 실게임·시각·한영 입력은 미실행이며 별도 검수 대상입니다. 파일 수정·기록 쓰기·스폰·게임 조작은 하지 않았습니다.