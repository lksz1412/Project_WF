# Step 110 · 설치 전 검수
입력은 현재 작업 사본 D:/Projects/Project_WF/_local_only/hud35 기준. 36장 계획의 「늘 지킬 제약」, 36.2-rev2 세부계획과 현재 요청 대장, TRIAGE_phase36.2-rev2.md 머리, 110/brief.md 원문과 아래 지도. 110/run_selected.py와 110/work_log.md의 실행 명령과 판정 절 및 110/patch-check.md부터 대조. 성공 실행은 반복하지 않는다. Chattynator는 사용자가 설치해 쓰는 대상 자체의 로컬 연동 수정 검수다. 다른 저작에 참고 자료로 쓰지 않는다. 개발 중 중간 diff 대신 최종 변경분을 본다. 게임 접근·계정 접근·실측은 총괄 전용이다.
이미 정한 것 · 39장과 14선택 유지. 트롤 4K에서 확인한다. 핏불·미터기 위치는 확정, Grid2 확인만. R94는 채팅 세 칸 크기 조정으로, 단축바·테마·채널·사용자 별도 배치·폰트와 한영 입력을 보존한다. 구판의 띠 중앙 탭은 단축바와 겹치므로 이제 칸 안쪽에 둔다.
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Collection/AddOns/DevilForever_ChatSetup/Chattynator.lua | 생성·복원·호출 | panelInner, prepared, seed, Follow, windows | 함께 고침 | 최초·기존·미관리 구분과 최초 리로드 |
| Collection/AddOns/Chattynator/Display/{Main,ScrollingMessages,Buttons,Tabs}.lua | 소비 및 호출 | 최소 크기·앵커·스크롤·탭 | 함께 고침 | 본문 행 경계, 손잡이, 실제 버튼과 입력 영역 |
| 두 애드온 각각의 이름.toc 및 Chattynator/Core/Initialize.lua, Core/Overrides.lua, Core/Objects.lua, Core/Config.lua, Core/Constants.lua, Core/Fonts.lua, Skins/Main.lua, Skins/Dark.lua, Skins/DevilForever.lua, DevilForever_ChatSetup/ChatLayout.lua | 호출·공개·초기화 | ADDON_LOADED, bridge, Refresh, callbacks, scroll | 확인만, 수정된 곳은 함께 고침 | 초기 순서·연속 적용·한영 전환 |
| Collection/AddOns/!DevilForever_Core/Presets/{fhd,qhd,uhd}.lua 및 DevilForever_Appearance/Composition.lua | 입력 | appearance.chat1~3, border, TextInset | 확인만 | 입력 숫자 대조, 프리셋 배치 데이터만 Python 추출 |
| Collection/tests/chatsetup/run.py | 잠근 시험 | 실제 Lua 실행 | 함께 고침 | 동작 변경과 기존 사양 보호 |
| Collection/patches/Chattynator.patch 및 Collection/tools/patches.py | 생성 사본 | regenerate·verify | 생성·확인 | 패치 재적용 일치 |
코드 ③의 연계·의도·적대 3라운드. 시각 ③은 P4의 렌더, 규격·간격, 연계·호환성, 완결성, 사용 의도와 세 창·세 규격, 탭·입력창, 손잡이·본문, 수동 위치 보존, 리로드 반증을 각 1라운드로 구분한다. 실제 4K 화면은 적용 후 같은 B가 이어서 본다. 첫 커버 파일별 전독 후 관점별 관련 문맥과 변경 밖 기계 확인. 반증하고 지도 밖 연결을 찾는다. 첫 줄 중대·중간·경미 수. 결함마다 파일:줄과 원문 인용, 누가 어떤 상황에 어떤 오류를 겪는지, 원래 있던 문제인지 적는다. 실행 불능·의도 반전 중대, 실제 오용·우회 필요 중간, 나머지 경미 최대 5건. 빈 통과 금지. 근거와 읽은 창별 범위를 적는다.