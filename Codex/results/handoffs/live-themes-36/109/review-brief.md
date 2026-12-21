# 109 검수
R78의 목적을 R79의 투명으로 구현한다. 기본 자원이 마나일 때 소모부 배경 알파 0, 남은 파랑과 글자·위치 보존. R80~84에 따라 아래 별도 보조 마나바는 확인만 한다. 시험 예시 및 실전 코드 경로, 기존 사용자 지정 배경 보존, 자원 전환, 비공개 값과 foreground를 대조한다.
| 대상 | 유형·방법 | 영향도 | 이유 |
|---|---|---|---|
| Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua 및 109/check_mana.py | 원본 diff 및 실제 실행 | 변경 | 마나만 투명 |
| 그 PitBull4의 ModuleHandling/BarModules.lua 및 Controls/BetterStatusBar.lua, Utils.lua, Modules/PowerBar/load.xml, Modules/AltManaBar/AltManaBar.lua | 입력·소비·계약·별도 표시 | 확인만 | 보조바 유지, 호출과 표시 조건 |
| Collection/tests/pitbull4runtime/run.py | 기존 호출 | 확인만 | 3개 기존 시험 및 새 시험 |
| 생성된 Collection/patches/PitBull4.patch | 기계 대조 | 변경 | 기존 73파일 재생성·복원 검증과 git diff의 PowerBar 부분 대조. 이전 72개 별도 모듈 역사는 대상 밖 |
실행 출력은 109/work_log.md의 실제 실행과 판정 절 및 마지막 --before 보강과 109/patch-check.md만 읽는다. 기존 통과 시험 재실행 금지. 주어진 제품과 시험 입력 전문을 창별 400~500행씩 잘림 없이 읽는다. P1 코드 ③ 연계·뜻·적대 3관점, 생성된 패치 ④ 실행 판정과 변경 줄. 설치 후 시각 ②는 같은 세션에서 별도. 반증과 지도 밖 연결 하나 이상 확인. 중대는 실행 불능·의도 반전, 중간은 사용상 구체적 오동작, 경미는 다듬기. 첫 행은 등급별 수, 읽은 파일/행과 실제 인용 근거·한계. 빈 통과 금지. 관련 36장 계획의 늘 지킬 제약, 36.2-rev 세부계획·요청 대장과 TRIAGE_phase36.2-rev.md의 이미 정한 것 및 본 발주가 입력이다. 게임·파일 조작·스폰 금지.