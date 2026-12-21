중대 0 · 중간 1 · 경미 0 — 설치 전 사전 검수 결과. 실게임·한영 입력·시각 검수는 미완료입니다.

**중간 1 — 긴 메시지 경계를 역방향으로 스크롤하면 행을 건너뜁니다.**

- 위치: `Collection/AddOns/Chattynator/Display/ScrollingMessages.lua:62–64`
- 원문:
  ```lua
  elseif offset < 0 then
    self.scrollIndex = math.max(1, self.scrollIndex + amount)
    self.lineOffset = 0
  ```
- 상황과 영향: 관리 창에서 여러 줄짜리 메시지를 읽다가 메시지 경계를 넘어 아래로 한 칸 스크롤하면, 다음 메시지의 이어지는 행 대신 맨 아래 행으로 점프합니다. 긴 메시지를 행 단위로 왕복해서 읽으려는 사용자가 위치를 잃습니다.
- 재현: 최신 메시지 2행·이전 메시지 3행을 실제 제품 `Render`·`ScrollByAmount`로 처리했습니다. `(scrollIndex=1, lineOffset=0)`에서 `ScrollByAmount(2)` 후 `(2,0)`, 이어 `ScrollByAmount(-1)`의 예상은 `(1,1)`이지만 실제는 `(1,0)`입니다.
- 실행 출력: `actual index,offset= 1 0 ; expected 1,1 for one row newer from index 2 offset 0`
- 근거 한계: 기존 시험의 프레임·글자 객체 대체 구현을 초기화에 재사용한 새 경계 재현입니다. 실게임 관측은 아닙니다. 새 임시 폴더 `wf110-b-repro-evzj9ak9` 생성, 삭제 없음.
- 연계: 같은 파일 `:54–74`, `:316–320`; `Collection/tests/chatsetup/run.py:1643–1709`. 기존 시험은 단일 긴 메시지 내부 이동과 새 메시지 수신을 검사하지만, 여러 줄 메시지 경계를 역방향으로 넘는 경우는 검사하지 않습니다.
- 도입 여부: 이번에 추가한 관리 창 전용 스크롤 분기에서 도입됐습니다. 등급은 총괄 확인 전 제안입니다.

실행 근거부터 대조했습니다. `110/work_log.md`에 기록된 전체 49개 성공과 후속 변경별 선택 시험을 구분했으며, 현재 52개 전체가 실행됐다고 판정하지 않았습니다. `patch-check.md`의 패치 재적용 일치 기록도 확인했습니다. 성공 시험은 반복하지 않았습니다.

코드의 연계·의도·적대 세 관점으로 초기화 순서, 영수증 갱신, 수동 이동 보존, 세 규격 입력, 탭·입력·손잡이 영역, 긴 메시지와 새 메시지 수신을 대조했습니다. 시각 관점은 소스와 실행 기록으로 확인 가능한 사전 대조까지입니다. 실제 렌더·간격·입력 활성화·한영 전환·드래그·리로드 표시는 총괄의 게임 적용 뒤 이어서 확인해야 합니다.

**지도 밖 연결:** `Display/Tabs.lua:318–322`의 사용자 지정 탭 설치 흐름입니다.

```lua
self.customHolders[tabData.custom]:SetAllPoints(self.chatFrame.ScrollingMessages)
addonTable.API.CustomTabs[tabData.custom].install(self.customHolders[tabData.custom])
```

총괄이 추가한 `API/CustomTab.lua:1–72`를 전독했습니다. `:23–31`에서 전투 기록 버튼과 `ChatFrame2`가 이 영역을 소비합니다. 따라서 새 본문 크기와 클리핑 영역의 연계 확인 대상입니다. 이 연결에서 별도의 확정 결함은 찾지 못했으며, 실제 전투 기록 탭 표시는 미검증입니다.

읽은 창 범위는 다음과 같습니다. 경로는 작업 사본 기준입니다.

| 파일 | 읽은 범위 |
|---|---|
| `110/review-brief.md`, `brief.md`, `work_log.md`, `patch-check.md`, `run_selected.py` | 각각 1–12, 1–11, 1–56, 1–7, 1–11 |
| 36장 계획 | 1–53 부분 읽기 — 지정된 「늘 지킬 제약」 포함 |
| 36.2-rev2 세부계획·현재 요청 대장·TRIAGE 머리 | 각각 1–4, 1–11, 1–4 |
| `DevilForever_ChatSetup/Chattynator.lua` | 1–417 |
| `Chattynator/Display/Main.lua` | 1–352 |
| `Display/ScrollingMessages.lua`, `Buttons.lua` | 각각 1–334, 1–394 |
| `Display/Tabs.lua` | 1–400 / 401–612 |
| 두 애드온 TOC | 각각 1–71, 1–11 |
| `Core/Initialize.lua`, `Overrides.lua`, `Objects.lua` | 각각 1–256, 1–251, 1–11 |
| `Core/Config.lua`, `Constants.lua`, `Fonts.lua` | 각각 1–405, 1–71, 1–175 |
| `Skins/Main.lua`, `DevilForever.lua` | 각각 1–114, 1–286 |
| `Skins/Dark.lua` | 1–300 / 301–522 |
| `DevilForever_ChatSetup/ChatLayout.lua` | 1–304 |
| `DevilForever_Appearance/Composition.lua` | 1–400 / 401–800 / 801–916 |
| `tests/chatsetup/run.py` | 1–400 / 401–800 / 801–1200 / 1201–1600 / 1601–1855 |
| `patches/Chattynator.patch` | 1–400 / 401–663, 잘린 245–288 재읽기 |
| `tools/patches.py`, `API/CustomTab.lua` | 각각 1–336, 1–72 |

세 프리셋은 각 768행의 배치 데이터로 취급하여 Python으로 `chat1–3`·`ribbon`의 좌표와 크기를 추출했습니다. 전문 정독으로 세지 않았습니다. 지정된 루트 지침, 검수 스킬·두 정책, 흐름 보호·전문 정독 정책, 시각 스킬·코어·접근성·검증 문서는 전문을 읽었고, 출력이 잘린 구간은 나눠 보완했습니다.

제품 파일 수정·게임 접근·스폰·커밋·정리 삭제는 하지 않았습니다.