# 110 게임에서 확인한 첫 창
설치 전 게임에서 세 창 중 1번 크기가 따로 바뀌어 있었다. 현재 기본 프로필, seeded, version 2, preset uhd. 바뀐 게임 저장 데이터 및 백업 비교에서 1번 창 TOPLEFT UIParent TOPLEFT x=4.666666984558106 y=-991.7781982421875 w=520.888916015625 h=181.5556640625로 자동 배치 기록의 1번만 nil. 해당 창은 월드 첫 리로드 뒤 이탈했다. 2·3번은 새 자리에서 정상. 사용자가 창 3개 전부 맞추라고 했으므로 이 1번만 한 번 복귀. 이후 사용자가 옮긴 창은 그대로 둘 것. 현 입력창의 한영 아이콘은 우측 경계에서 약 35px 더 튀어나오므로 오른쪽 inset은 24 단위 확보(43px). 
| 곳 | 유형 | 확인 | 영향도 | 이유 |
|---|---|---|---|---|
| ChatSetup/Chattynator.lua | 관리 기록·생성·소비 | Follow, IsManaged | 함께 고침 | 이 실제 1번 기존 창만 1회 회수, 나머지 보호 |
| Display/Main.lua | 피호출 | ApplyPreparedInterior | 함께 고침 | 오른쪽 한영 여백 |
| tests/chatsetup/run.py | 잠근 시험 | 위 함수와 기존 수동 보호 | 함께 고침 | 실데이터 회수, 이후 수동 다시 보호, 입력 |
| Skins/DevilForever.lua, ChatLayout.lua | 연계 | bridge 및 전역 | 확인만 | 갱신 경로 |
| 생성 patch | 사본 | patches.py | 총괄 | 작업자 수정 금지 |
정독·실행 기록은 같은 work_log에 추가. 새로 들어온 R98은 111이므로 여기서는 제외.