# R105 입력칸
사용자 13135행 “야 이건 뭐냐? 왜 말치는 칸이 자리를 차지하고 있어서 대화창이 아래가 잘리냐”. 1번 본문 아래쪽을 입력 상태와 무관하게 다른 두 창과 같게. 입력기는 기존 활성화·해제 사용, 1번 창 폭과 여백(8,24) 유지, 단축바 위 빈 공간(4K y1704가 입력창 하단, appearance.upper.top-20, 다른 해상도도 단축바에 닿지 않게)으로 분리. 한영 입력·잠금·채널·지금 맞춘 탭과 본문 유지. 입력창 사용 시 본문이 가려지거나 튀지 않게. 게임·스폰·커밋·삭제 금지. 실행하고 판정과 정독 범위 work_log.
| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| Chattynator/Display/Main.lua | 표시·호출·소비 | ApplyPreparedInterior, UpdateEditBox | 함께 고침 | 기존 bottom 관리 창 분리 |
| DevilForever_ChatSetup/Chattynator.lua | 생성·입력 | rootRect, ribbon, upper | 필요시 함께 고침 | 배율과 프리셋 반영 |
| tests/chatsetup/run.py | 잠근 시험 | 최초·실제 재배치·입력 | 함께 고침 | 열림·닫힘·본문 하단 동일 3규격 |
| Skins/DevilForever, Core/Overrides, ChatLayout, presets | 연계 | 기존 입력기와 내장 표시 | 확인만 | 원래 한영 동작 |
| Chattynator.patch | 생성 사본 | patches.py | 총괄 | 수정 금지 |
## 최종 간격
233920 게임 실측에서 1·3 본문 최하단 y2096, 제목 1·2·3 모두 y1809~1824로 맞았지만 입력 중 트롤 왼쪽 장식의 꼭짓점이 y1687인데 입력창 바닥 y1704다. 확정 39장 왼쪽 1/4 알파>32 첫 행 최솟값 fhd788/qhd1079/uhd1669. 새 목표는 물리 y778/1070/1660으로, 원래 upper.top 802/1118/1724에서 각 24/48/64를 뺀다. 본문과 단축바와 모든 테마 사이의 여백 확보가 이유다. 기존 시험 기대 y도 같이 맞춘다. 단일 변경으로 ChatSetup/Chattynator.lua의 GetChattynatorInputBottom 및 tests/chatsetup/run.py 해당 시험만. 같은 scope 지도. 입력 preset family를 기존 partSizes에서 쓰는 방식으로 확인. Main 및 patch와 다른 것은 그대로. 실게임 재검증은 총괄.
기존 prepared_bounds의 117도 구판 간격에 따른 값이라 같은 변경에 포함, 해당 시험만 추가 실행한다.
