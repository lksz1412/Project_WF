공통 루트 D:/Projects/Project_WF/_local_only/hud35 아래만 작업. 계획 Codex/plans/2026-12-21-live-themes-plan.md, 2026-12-21-live-themes-phase36.1-세부계획.md와 Codex/results/REQUEST_LEDGER_phase36.1.md, Codex/results/handoffs/live-themes-36/TRIAGE_phase36.1.md 및 field.md, 해당 발주 전문. 사용자 명시 GO. 이전 35장 확정 원본은 불변. 게임 직접 쓰기·조작은 master 전담. 기록은 Codex/results/handoffs/live-themes-36/<단계>/work_log.md. 실제 수정 전 영향 지도 전 행, 필수 입력 정독 범위·검증 명령·판정 줄, 변경·근거, 간결히. 새 설치기나 문서 대량 수정 없음.
# 105 테마 연동
1. R67 테마 완료에 직접 필요한 로컬 소스와 시험만. 104 기존 작업·원본 유지. 분리된 helper 검증 34개는 D:/Projects/Project_WF/_local_only/wf36-r67/troll-data/Whole/{fhd,qhd,uhd}/frame_N.tga. devil Whole 엔트리 좌표 그대로로만 분할한 트롤 최종본. 제품 새 Themes/troll/Whole 에 누락 없이 복사·바이트 검증. 그림 생성·편집 금지. 색·크기 완전 동일. clear 파일 없음. 설치는 총괄. 기존 빌드 art 생성 모드 금지.
2. Core Theme 선택 0~11 기존 순서 고정, 12 troll 13 clear, 데빌 기본. devil2 등록·순환·기존 활성 제거, 저장된 devil2는 devil로 이관. 트롤은 horde 계열의 기존 정규 등록을 사용하고 통짜만 표시. 투명판은 기존 기능 유지, 장식/기본 패널 배경/이전 테마 잔상 0. 전환 뒤 원복/전투 가드 유지. 기존 사본·현재 설정 파일은 변경 금지. StatusStrip의 name_troll.tga는 실제 저장소에 있음(총괄이 게임에 배치). clear는 기존 텍스트 fallback을 활용한다. 사양에 따라 별도 트롤 옛 부품 재조립 없이 Whole을 올바르게 검증·사용한다. 신규 트롤 빈칸·기존 devil2 잔존 금지. 상황에 따라 기존 코드에 맞추되 대대적인 재개발 금지.
3. 영향 지도 시작값(관련 항목 전수 검색 후 원본 대조·보완). 함께 고침: Collection/AddOns/!DevilForever_Core/Theme.lua, DevilForever_Appearance/{Crests,Composition,WholeFrames}.lua 배치/등록 데이터, DevilForever_Skin_StatusStrip/ThemeSwitcher.lua, Collection/tools/build.py의 RETIRED_THEMES, 14종과 연동된 tests/core/run.py, composition/{parts,run}.py, statusstrip/theme_switcher.py, install/verify_archives.py 및 필요한 대응부. 확인만: Appearance.lua, Commands.lua, 세 기본 토큰 lua, Skin_Dominos의 petEdge 연동, 기존 미술 도구(구식 생성기로 덮지 말 것), 설치기·배포·기타 설정은 범위 밖. hud_parts.THEMES는 실제 parts 등록과 맞게. 등록 소스에서 devil2는 완전히 제외, 구판 미술 파일은 소스 보존용, 게임에서는 총괄이 백업 후 분리. 기존 트롤 미술 부품과 새 Whole을 혼동하지 말 것. 기존 시험을 약화하지 말고 바뀐 선택에 맞춘 검증으로 대체, 실제 테스트 실행. 추가 다운로드·헬퍼·push 없음. 출력과 변경 파일명·시험 결과 바로 공유.
4. 실제 설치 전에 게임에 복사할 파일은 총괄이 합산하므로 새로 참조하는 경로 알려주기. Codex/results/handoffs/live-themes-36/105/convert-log.md 읽기. 104를 다시 시험하지 말고 연동 시험만. 짧고 정확하게 진행.
| 곳 | 유형 | 찾는 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Theme·ThemeSwitcher와 WholeFrames·Composition·Crests | 같은 값·등록과 소비처 | devil2·troll·clear·테마 목록 전수, 순환과 복원 호출 양방향 | 함께 고침 | 활성 14종과 저장 선택 |
| 트롤 34조각 및 테마 이름 | 생성 입력·사본 | convert-log와 WholeFrames, 파일별 해시 | 함께 고침 | 승인 그림 일치 |
| Commands·Appearance·Dominos와 부품 입력, 기존 도구 | 호출·크기·서명·빈 값 | 입력 구조와 사용처 전수 | 확인만 | 다른 기능 보존 |
| build 및 앞서 적은 시험 | 포장·잠근 시험 | 모든 실제 선택·표시 경로 대조 | 함께 고침 | 구판 제외, 14종 실동작 |
| 기존 그림·계정·설치기·게시물·이력 | 소스·기록 | 계획 경계 | 영향 없음 | 불변 |
기존 parts.py의 실제 Composition 호출 및 처음·끝, 양방향 순환 시험으로 투명판에 옛 패널·문장·풀·둘레가 남지 않고 복귀하는지 확인하고 데이터가 새로 필요하면 근거·파일을 기록. 코드 관련 발주 정책은 104와 같다. 게임 조작·설치와 git staging·commit·push 금지. 이미 정한 것: 확정 39장 원본 유지, 두 금선·직각·오라 수정 불변, 이전 상태띠 투명 구간 보존. work_log는 이 105 폴더에 작성.
보존하는 금선과 접합은 R75 최종 출력. Dominos 스킨의 applyPetEdges는 crest.petEdge가 있으면 별도로 장식한다. clear는 이 경로에도 그림이 없어야 한다. Composition.Apply의 hideCovered가 채팅과 기능 앵커를 숨기지 않는 점 활용. 설치용 스크립트는 total build X. 설치기 본체, 설정·다른 소스는 그대로.
R76 이후 금속 보강은 105/silver-brief.md가 앞선 104 변경 제한 중 해당 부분만 대체한다. 트롤은 Whole 전용이므로 포장 때 사용하지 않는 트롤의 구판 Parts 51·Ornaments 30·Composition 6·PetEdge 1은 제외한다. 원본은 보존하고 실제 등록과 연결된 트롤 파일만 설치한다.
