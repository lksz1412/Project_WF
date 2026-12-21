# 105 최종 검수
동일 36.1 B. 절대 작업 사본 D:/Projects/Project_WF/_local_only/hud35만 사용. 현재 입력 지정 범위 전문, 출력 증거는 해당 명령과 판정 절만 확인. 검수 범위는 이번 변화와 필수 연동부다. 104 오라는 재평가·시험하지 않는다. 사용자 R76이 은색 재질을 수정하도록 했다. 이전 104 고정사항은 금테 2개·외곽 직각·사자와 원본 보존·화면 내 개구부·기둥과 경계 단차 금지. 확정 39장 원본 불변. 사용자 요청은 Codex/results/REQUEST_LEDGER_phase36.1.md, 기준은 36장 실행계획과 36.1 세부계획, 105/brief.md 및 silver-brief.md. 실행 판정은 105/work_log.md의 실행 결과 절, 105/convert-log.md, 105/checks.md. 권한·역할 경계 그대로. 
| 곳 | 유형 | 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Collection/AddOns/!DevilForever_Core/Theme.lua 및 DevilForever_Appearance/{Crests,Composition,WholeFrames,OrnamentsData}.lua, DevilForever_Skin_StatusStrip/ThemeSwitcher.lua | 등록·명세·소비·사본 | 실제 실행→선택→전환과 저장·로드·경로 추적 | 함께 고침 | 트롤·투명 등록, 데빌2 제외 |
| 아래 변경 시험·도구 | 잠근 시험 및 사용하는 쪽 | 동작과 시험 비교 | 함께 고침 | 14종, 과거 트롤 그림 미포함 |
| Commands.lua, Appearance.lua, Themes/{devil,horde,alliance}.lua, Dominos 스킨 | 호출 및 입력 | 실제 소스와 대응 | 확인만 | 기존 기능·선택·가시성·전투 가드 |
| Codex/results/handoffs/live-themes-36/104/compile-alliance.ps1 및 Codex/results/live-themes-36/alliance 세 규격 hud·edge, 얼라이언스 변경 조각 | R76 변경 및 사본 | 원본 금속 및 밝기와 2542f587 좌표 및 두 금테 대조 | 함께 고침 | 회색 면 보정 |
| Codex/results/theme-fidelity-35/{alliance,troll} 세 규격 hud.png, 98/geometry.json, 104의 마스크 원천 | 그림과 배치 입력 | 실제 기준 대조 | 확인만 | 장식·틈·원본 보호 |
| Themes/troll/Whole 34개 | 제품 출력 | 전체 배치 데이터 및 재조립 실측으로 대조 | 함께 고침 | 이전 승인 트롤의 바이트 보존 |
검수 방법. 규칙 및 지정 파일을 전문으로 첫 커버, 표·배치 데이터는 실제값 추출, 코드 실행 기록 먼저. ① 코드③ 연계(기존 호출·표시·빌드와 등록/복원)·의도(트롤 선택·데빌2 없음·무장식)·적대(선택 누락·잔상·프레임 숨김·복귀 실패) 3관점. ② 그림④ 트롤 변환의 기계 대조 및 바뀐 줄. ③ 시각③ R76 P4 한 라운드씩 10관점(렌더, 규격, 연계, 완전성, 의도, 은색 원본과 광택, 금테, 단차, 보호, 원배율 반증). 이후 라운드는 해당 부분+기계 확인. 빈 통과 금지. 실제 발견은 등급·파일:줄 인용, 중간은 누가 무엇을 잘못 쓰는지, 경미는 다섯까지. 지도 밖 연결과 반증·창별 행 범위 포함. 성공 시험 반복 금지. 수정·게임 조작 금지. 다른 작업자나 과거 산출물에 영향을 주지 않는다.
변경 도구는 Collection/tools/build.py와 hud_parts.py, 시험은 Collection/tests/core/run.py, composition/parts.py, composition/run.py, statusstrip/theme_switcher.py, install/verify_archives.py. 기존 1440 드워프 예비 그림 비교 실패는 105/checks.md의 기준 대조 확인. 이번 설치는 전체 배포 패키지와 구분하며 실제 39장·호출 경로가 판정 기준이다. 원본 조건을 없애지 않았는지 확인. 실측한 R76 자료는 C:/Users/lksz1/.codex/visualizations/2026/12/20/01a293be-61ce-7ad3-9767-15ee8600293c/live36-check/silver-{real,joint,left,right}.png.
검수에서 확인한 추가 연결은 Collection/tests/statusstrip/run.py다. theme_switcher.py 11행에서 읽는 시험 입력으로 확인만 한다.
