# 109 · 핏불 마나 소모부
기준 D:/Projects/Project_WF/_local_only/hud35, codex/theme-fidelity-35, 975eed9f. 36장 계획의 늘 지킬 제약, 36.2-rev 세부계획·요청 대장·처리표 및 이 발주문을 전문으로 읽는다. R78의 구분 목적과 R79의 투명 선택을 함께 반영한다. 게임 조작과 설치는 총괄이 한다. 기존 테마, 오라와 하단 단축창은 변경 금지.
| 곳 | 유형 | 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua | 동작·입력·로드 | resolve_power와 GetColor 및 load.xml | 함께 고침 | 기본 마나에만 배경 투명. 실제·시험 모드 확인 |
| PitBull4/ModuleHandling/BarModules.lua 및 Controls/BetterStatusBar.lua | 호출·소비 양쪽 | GetBackgroundColor, SetBackgroundAlpha 및 live·일반 경로 | 확인만 | 공용 코드 수정 금지. 빠진 값, 다른 자원, 전경, 기존 사용자 지정 배경 보존 |
| Collection/tests/pitbull4runtime/run.py 및 관련 잠근 시험 | 기존 시험·소비 | PowerBar, background_alpha 검색 | 확인만 | 관련 시험 실행. 이전 시험 완화 금지 |
| Collection/patches/PitBull4.patch | 생성된 사본 | patches.py regenerate 및 verify | 총괄이 생성 | 소스와 함께 전달 |
| 109/check_mana.py 및 work_log.md | 신규 검증과 기록 | 실제 Lua 호출·결과 줄 | 작업 A | 이전 결함과 수정후 대조. 게임 사용자 설정·계정 접근 금지 |
마나의 빈 배경 알파만 0. 기존 색상 계산을 건드리지 않고 기존 모듈 훅을 우선 검토한다. 일반과 시험, 비마나 복귀, 값 0·부분·가득, 사용자 배경, 비공개 자원, 플레이어와 대상, 바 재사용을 확인한다. 가능하면 실제 BarModules.lua 및 상태바 호출까지 테스트한다. 같은 작업 사본 내 다른 변경은 되돌리지 않는다. 실제 실행은 한 번, 수정 뒤 수정 시험만. 작업 A는 영향 지도와 읽은 파일·행, 실행 명령과 판정, 남은 한계를 work_log에 둔다. 새 작업 폴더만 사용하고 정리 삭제 금지. 검수는 별도, 원격 작업·게임 입력·계정·커밋 금지.

## 실제 확인 후 범위 정정
가는 55% 표시도 마나 전용이다. 주 자원이 마나일 때는 숨고 드루이드 등 다른 자원 사용 시에만 표시되는 보조 마나바도 포함한다. 이 내용은 앞의 보조바 변경 금지를 대체한다.
| 곳 | 유형 | 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Collection/AddOns/PitBull4/Modules/AltManaBar/AltManaBar.lua | 별도 마나 입력·같은 소비자 | modules_Camelot.xml·load.xml, GetColor, GetExampleValue와 런타임 시험 검색 | 함께 고침 | 실제 및 시험에서 소모부만 투명하게, 기존 표시 조건 유지 |
## R80·81 최종 범위
바로 위의 보조바 관련 확장을 취소한다. AltManaBar는 확인만 하고 작업 전 상태로 유지한다. PowerBar만 설치한다.
추가 확인. check_mana.py의 --before가 읽는 HEAD는 커밋 후 작업본으로 바뀐다. 작업 직전 975eed9f 커밋의 고정된 전체 해시를 사용하고 이 경로만 다시 확인한다. 제품 파일 변경 없음.
