# 109 작업 기록
기준 hud35 / R79. 소유 파일 PowerBar.lua·109/check_mana.py·이 기록. 게임·계정·설치·패치·커밋은 수행하지 않는다.

## 수정 전 영향 지도
변경 목록: 기본 마나 배경 알파만 0. 전경·값 계산 유지. 일반/유닛 없는 시험 경로의 기존 모듈 훅 사용.
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| PowerBar.lua | 같은 규칙·입력 생성·호출과 피호출 | 전문, resolve_power/GetColor/GetLayoutDB | 함께 고침 | 현재 자원 판별 재사용, 기본 배경에만 적용 |
| BarModules.lua | 소비·파싱·호출 | 전문, GetBackgroundColor/GetExampleBackgroundColor와 UpdateFrame | 확인만 | 인자 순서 차이를 무시하는 frame 단일 인자 훅. 사용자 배경은 기존 우선권 보존 |
| BetterStatusBar.lua | 소비·호출·실제 출력 | 전문, 일반/public/native 알파 setter | 확인만 | 숫자 0은 Lua에서 참. 매 업데이트 alpha를 재설정하므로 자원 복귀 가능 |
| PowerBar/load.xml | 입력·로드 | 전문 | 확인만 | 같은 파일 그대로 로드 |
| Collection/tests/pitbull4runtime/run.py | 잠근 시험·소비 | 전문과 PowerBar/background_alpha 전수 검색 | 확인만 | 기존 power 이벤트 시험 보존·실행 |
| Collection/tests/pitbull4/run.py 및 layoutv2/native.lua 검색 결과 | 같은 용어 | 기계 검색 | 영향 없음 | 모듈 존재·허용 설정·프레임 구조 검사이며 새 훅으로 계약 변경 없음 |
| Collection/patches/PitBull4.patch | 생성 쌍둥이 사본 | brief 및 git 경로 | 확인만 | 총괄이 재생성·대조 |
| 104/mana.md·계획·요청 대장·처리표 | 이웃 결정·기록 | 전문 | 영향 없음 | R78 구분 목적을 R79 투명 선택으로 구현. 이전 관측 보존 |
| 109/check_mana.py | 신규 실행 검증 | 실제 Lua 전체 파일 로드 | 함께 고침 | 실제 BarModules 및 상태바 생성·업데이트 체인 확인 |
| 별도 보조 자원/테마/오라/단축창 | 범위 경계 | PowerBar 모듈로 변경 한정 | 영향 없음 | 수정하지 않음 |

## 진행
수정 전 원본 사본: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{568e13f0-1dae-4996-bebf-a1360a1a3d96}\Temp\wf109-8zfb3kuq/PowerBar.before.lua. 새 실행 폴더 C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{568e13f0-1dae-4996-bebf-a1360a1a3d96}\Temp\wf109-8zfb3kuq. 삭제 없음.

## 추가 발주와 수정 전 영향 지도
총괄이 소스 확인 후 보조바 변경 금지를 대체하고 AltManaBar도 지정했다. brief 추가 절·세부계획 전문과 AltManaBar.lua·load.xml 전문을 읽었다.
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| AltManaBar.lua | 같은 규칙·입력 생성·호출·피호출 | 전문 및 기존 runtime AltManaBar 시험 | 함께 고침 | 마나 전용이므로 기존 배경 훅에서 기본 배경 알파만 0 |
| AltManaBar/load.xml | 로드·입력 | 전문 | 확인만 | 파일·로드 계약 그대로 |
| BarModules.lua·BetterStatusBar.lua | 소비·파싱·호출 | 기존 전문 정독 | 확인만 | PowerBar와 동일 소비 체인 |
| pitbull4runtime/run.py | 잠근 시험 | 전문 | 확인만 | 표시 조건·이벤트 기존 시험 그대로 실행 |
| PitBull4.patch | 생성 사본 | 총괄 발주 | 확인만 | 총괄 생성 |
| 기록·테마·오라·단축창 | 이웃 결정 | 기존 계획과 추가 발주 | 영향 없음 | 과거 기록 보존·범위 밖 코드 수정 없음 |

총괄이 사용자 추가 발화로 AltManaBar 확장을 취소했다. 자신의 추가 훅만 제거하고 HEAD 원본 bytes와 일치 확인(True). 최종 수정 범위는 PowerBar 하나다. 위 추가 발주 표는 중간 이력으로 보존한다.

## 구현과 단위 확인
PowerBar.lua:250~263의 배경 훅과 시험 훅 alias만 추가했다. custom_background가 있으면 기존 색·알파를 반환 체인에 맡긴다. config mode 및 유닛 없는 force_show는 기존 MANA 시험 전경에 맞춰 알파 0. 일반은 기존 resolve_power의 MANA 판별만 사용한다. RGB 계산·전경·값·위치·텍스처·글자 변경 없음. 비마나에서는 알파를 반환하지 않아 기존 background_alpha가 다시 적용된다.
배경 훅 시그니처는 frame만 소비하므로 BarModules.lua의 일반·provider 인자 순서 차이를 타지 않는다. GetExampleBackgroundColor가 같은 훅을 사용해 유닛 없는 미리보기도 처리한다. 변경 후 훅 본문과 소비 체인 대조 완료.
원래 PowerBar HEAD는 CRLF 294개. 같은 줄끝 유지, 최종 diff는 추가14/삭제0. 단순 git diff --check는 CR을 공백으로 표시했으며 실제 줄끝 공백은 없고 cr-at-eol을 명시한 지정 파일 검사는 rc=0.

## 실제 실행과 판정
공통 실행 위치 D:/Projects/Project_WF/_local_only/hud35. Lua 5.1/lupa 2.8. 게임 클라이언트 API는 stub이며 세 제품 Lua 파일 전체를 로드했다. 원 출력은 아래 임시 경로에만 보관했다.
- `python -I Codex/results/handoffs/live-themes-36/109/check_mana.py --before` → rc=0; `PASS before reproduction alpha=.7 scenarios=24 real BarModules/BetterStatusBar/LiveStatusBar`.
- `python -I Codex/results/handoffs/live-themes-36/109/check_mana.py` → rc=0; `PASS mana alpha=0 scenarios=26 real BarModules/BetterStatusBar/LiveStatusBar`.
- 같은 두 번째 명령에서 기존 시험 원문을 runpy로 가져와 호출: `PASS existing powerbar_one_event_one_redraw`; `Update_calls=1,power_events_registered=1`.
- `PASS existing livestatusbar_texture_set_once`; `texture_calls=2`.
- `PASS existing altmanabar_unit_events_and_early_return`; `plain_events=6,unit_events=3,frame_updates=0,format_calls_per_value=0`.
- `git -c core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol diff --check -- Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua` → rc=0, 오류0.
원 출력: C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{f4ca2476-5b24-4a95-b370-a82678f4a3a9}/Temp/wf109-run-00ewt124/{before,after}.txt.

시나리오: public LiveStatusBar와 GetRawValue를 비활성화한 일반 BetterStatusBar 경로에서 플레이어/대상×0·60·100%; 유닛 유무별 config/force_show 미리보기; 사용자 배경(.2,.3,.4)와 alpha .7 유지; MANA→RAGE→MANA 및 ENERGY 복귀; native sink용 비공개 sentinel current/maximum과 공개값 복귀; nil 자원 token/type에 기존 cache 적용. 전경 RGB=(0,0,1)·alpha=.8·value 비율 유지 확인. 24/26은 묶은 시나리오 개수이며 assert 총수는 아니다. 이전판의 기본 alpha=1에 대응하는 사용자 alpha=.7 입력으로 불투명 배경이 남음을 재현했다.

## 읽은 파일과 행 범위
- D:/Projects/AGENTS.md:1~80
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/SKILL.md:1~23
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_change_impact_analysis.md:1~65
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_code_ownership_scope.md:1~83
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_code_comment_discipline.md:1~41
- C:/Users/lksz1/.agents/skills/skill_LKS_original_change-control/references/policies/feedback_post_edit_runtime_verification.md:1~46
- C:/Users/lksz1/.agents/skills/skill_LKS_original_communication-decisions/references/policies/feedback_flow_interruption.md:1~66
- C:/Users/lksz1/.agents/skills/skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md:1~57
- C:/Users/lksz1/.agents/skills/skill_LKS_original_plan-execution/references/policies/feedback_unit_loop.md:1~73
- C:/Users/lksz1/.codex/tools/banned_lexicon.json:1~75
- Codex/plans/2026-12-21-live-themes-plan.md:1~151
- Codex/plans/2026-12-21-live-themes-phase36.2-rev-세부계획.md:1~3
- Codex/results/REQUEST_LEDGER_phase36.2-rev.md:1~9
- Codex/results/handoffs/live-themes-36/TRIAGE_phase36.2-rev.md:1~4
- Codex/results/handoffs/live-themes-36/109/brief.md:1~18
- Codex/results/handoffs/live-themes-36/104/mana.md:1~3
- Collection/AddOns/PitBull4/ModuleHandling/BarModules.lua:1~795
- Collection/AddOns/PitBull4/Controls/BetterStatusBar.lua:1~1580
- Collection/tests/pitbull4runtime/run.py:1~1491
- Collection/AddOns/PitBull4/Modules/PowerBar/load.xml:1~6
- Collection/AddOns/PitBull4/Modules/AltManaBar/AltManaBar.lua:1~271
- Collection/AddOns/PitBull4/Modules/AltManaBar/load.xml:1~3
- Codex/results/handoffs/live-themes-36/109/check_mana.py:1~155
- PowerBar.lua: 원본1~294, 수정후250~263 및 diff. BetterStatusBar는 1~525/526~1060/1061~1580으로 분할 정독. runtime/run.py는 1~400/401~800/801~1200/1201~1491, 잘린 436~495 재독.

## 남은 한계·결정 대기·반환 상태
게임 표시·실제 비공개 값·리로드·설치·패치 생성 미검증이며 총괄 담당이다. native client의 비공개 값은 실제 보안값이 아닌 접근 불가 sentinel로 모의했다. 기존 runtime 전체 suite를 돌렸다는 주장이 아니며 관련 3시험만 실행했다. 별도 독립 검수 대기. 추가 사용자 결정 대기 없음. 삭제·게임·계정·커밋·네트워크·스폰 없음. 다른 작업자의 변경을 보존했다. 같은 작업 A가 검수 보고를 받으면 지정 파일을 읽고 수정 시험만 진행한다.
- 최종 SHA256 Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua 947c4720ff1067651a6d2f30e4d14eca874daae3bd9647cdaaf2a47161d7d83b
- 최종 SHA256 Collection/AddOns/PitBull4/Modules/AltManaBar/AltManaBar.lua 9f82f8bb7050053b37d5d95230cc0ae9da1e03f03ff6f131b72a50584c6aefb4
- 최종 SHA256 Codex/results/handoffs/live-themes-36/109/check_mana.py e8b36e9fa59064c5014bddff15e70e8ee33c2b1aa9eb137b2124e331b4951f21

## --before 기준 고정 · 수정 전 영향 지도
같은 작업 A 추가 발주. 이번 범위는 check_mana.py:143의 git show 기준과 이 기록 추가뿐이다. 기존 발주와 후속 메시지(보조바 확장 취소, CRLF 유지, 현재 기준 고정)를 다시 확인했다.
| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| 109/check_mana.py:143 | 같은 값·경로·호출·파싱 | 전문1~155 및 HEAD:/--before/975eed9f 검색 | 함께 고침 | HEAD 대신 975eed9f2c904f1da57e95f870cc2f8dfc51fe33 사용. subprocess byte 출력→decode→runtime→check 체인 그대로 |
| git commit의 PowerBar.lua | 입력 생성·고정 입력 | git show 지정 전체해시:경로 전문1~294 | 확인만 | 작업 직전 소스가 고정 입력, 생성부·파일 수정 없음 |
| 109/brief.md | 호출·같은 기준·범위 | 전문1~19 | 확인만 | 끝 절의 고정 커밋 지정 준수 |
| 109/check_mana.py main/check/runtime | 소비·잠근 재현 검증 | 전문1~155 | 확인만 | --before 조건에서 기존 alpha .7의 24시나리오를 그대로 실행 |
| 109/work_log.md | 이웃 결정·기록 | 기존 전문1~82 | 함께 고침(추가만) | 이전 결과 보존, 이번 실행과 판정 추가 |
| 쌍둥이 사본 | 없음 | 109 경로 검색·목록 | 영향 없음 | 검증 도구 사본 없음. 백업은 임시 폴더에만 생성 |
| 제품·패치·게임·그 외 시험 | 범위 경계 | 이번 발주·brief | 영향 없음 | 제품 경로와 시험 내용 불변, 앞선 성공 시험 반복 없음 |

재독: D:/Projects/AGENTS.md:1~80, change-control/SKILL.md:1~23, 같은 스킬의 정책 change_impact_analysis:1~65/code_ownership_scope:1~83/code_comment_discipline:1~41/post_edit_runtime_verification:1~46, communication-decisions 정책 flow_interruption:1~66, file-reading 정책 full_file_read_required:1~57, plan-execution 정책 unit_loop:1~73. 정책 파일 전체 경로는 위 읽기 목록과 같다.
이번 입력 재독: Codex/plans/2026-12-21-live-themes-plan.md:1~151, phase36.2-rev 세부계획:1~3, REQUEST_LEDGER_phase36.2-rev.md:1~9, TRIAGE_phase36.2-rev.md:1~4, 109/brief.md:1~19, 109/check_mana.py:1~155, 109/work_log.md:1~82 및 지정 커밋 PowerBar.lua:1~294. 이번 수정은 검증 도구의 입력 선택만이며 기존 제품 소비 파일은 수정·재시험하지 않는다.
원본 검증 도구 백업: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{67f5fd72-d17f-4d82-97a2-b15d2962ba6f}\Temp\wf109-fixed-before-5zy52g5o\check_mana.before.py

수정후 143행을 재독하고 고정 커밋 문자열이 subprocess→decode→check로 전달됨을 확인했다.
- 실행 명령: `python -I Codex/results/handoffs/live-themes-36/109/check_mana.py --before`
- 판정: rc=0; PASS before reproduction alpha=.7 scenarios=24 real BarModules/BetterStatusBar/LiveStatusBar
- 원 출력: C:\Users\lksz1\AppData\Local\Packages\openai.codex_2p2nqsd0c76g0\AC\#!sandbox.{945deda2-df75-4d8f-9ade-8e26ac1f307e}\Temp\wf109-fixed-before-run-mt48tsdz\before.txt
- 최종 check_mana.py SHA256: f1e73d798670f7a9b436efc58182e753d4bb4cf8004aaed7b346c55f3011f9b8
- 제품·패치·게임·타 파일 수정 없음. --before 경로만 재실행. 커밋·스폰·삭제 없음. 결정 대기 없음.
