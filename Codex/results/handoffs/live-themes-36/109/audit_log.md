중대 0 · 중간 0 · 경미 0

코드 ③의 연계·뜻·적대 3라운드와 생성 패치 ④ 대조를 완료했습니다. 지정 범위에서 수정으로 생긴 확정 결함은 발견하지 못했습니다.

- **연계:** `PowerBar.lua:259`의 `return nil, nil, nil, 0`을 `BarModules.lua:334~337`의 `a = a * bar_db.background_alpha`가 받아 0으로 유지합니다. 일반 표시와 LiveStatusBar 모두 매 업데이트 `SetBackgroundAlpha(a)`를 호출합니다(`:529~531`, `:560~562`). Lua에서 숫자 0은 참이므로 기본 알파로 되돌아가지 않습니다.
- **뜻:** `PowerBar.lua:251~252`의 `if self:GetLayoutDB(frame).custom_background then` / `return nil`과 `BarModules.lua:314~325`의 사용자 배경 반환을 대조했습니다. 사용자 지정 배경을 보존하며, 기존 전경·값·글자·위치 코드는 diff에서 변경되지 않았습니다.
- **적대:** MANA→RAGE→MANA, ENERGY, 사용자 배경, 시험 표시, 비공개 값 전환을 반증 대상으로 대조했습니다. 비마나에서는 훅이 알파를 반환하지 않아 기존 알파가 재적용됩니다. `BetterStatusBar.lua:1432`의 `self.native_bg:SetAlpha(alpha or self.normal_alpha)`도 0을 그대로 전달합니다.
- **지도 밖 연결 탐색:** 배경 알파를 읽는 기존 fade 계산을 확인했습니다. `BetterStatusBar.lua:246`의 `local bg_alpha = self:GetBackgroundAlpha()` 및 `:262~268`이 연결됩니다. 기존 애니메이션 경로이며 이번 변경으로 생긴 구체적 오동작 근거는 발견하지 못했습니다.
- **패치:** 제품 추가 14행과 `PitBull4.patch:7793~7806`을 기계 대조한 출력은 `patch_hook_matches_source=True`입니다. git diff는 PowerBar 14행 추가와 패치 해당 부분만 보여 주며 AltManaBar 변경은 없습니다. 패치 기록 `patch-check.md:10`의 원문은 `OK patched PitBull4 (73 files). verify patches=1 unmodified=0 failures=0.`입니다.

실행은 재수행하지 않았습니다. `work_log.md:42~46,101~104`에 기록된 수정 전 24개·수정 후 26개 시나리오 및 기존 관련 시험 3개 통과를 시험 원문과 대조했습니다. 현재 제품·검증 도구 SHA256도 기록과 일치합니다.

한계: 게임 표시·설치·리로드와 실제 비공개 값은 미검증입니다. 신규 시험은 `CONFIG=true`에서 유닛 유무를 교차하므로, config 밖의 유닛 없는 `force_show` 단독 경로는 원문 대조로만 확인했습니다. fade/animated 활성 실행 역시 이 시험의 확인 범위가 아닙니다.

읽은 범위와 창별 결과는 다음과 같습니다. 각 창에서 확정 결함 발견 0건입니다. 경로 기준은 `D:/Projects/Project_WF/_local_only/hud35`입니다.

| 파일 | 읽은 행·창 |
|---|---|
| `Collection/AddOns/PitBull4/Modules/PowerBar/PowerBar.lua` | 1~308 전문; 후속 177~278 재대조 |
| `Collection/AddOns/PitBull4/ModuleHandling/BarModules.lua` | 1~400 / 401~795 |
| `Collection/AddOns/PitBull4/Controls/BetterStatusBar.lua` | 1~400 / 401~800 / 801~1200 / 1201~1580 |
| `Collection/AddOns/PitBull4/Utils.lua` | 1~493 |
| `Collection/AddOns/PitBull4/Modules/PowerBar/load.xml` | 1~6 |
| `Collection/AddOns/PitBull4/Modules/AltManaBar/AltManaBar.lua` | 1~271 |
| `Collection/tests/pitbull4runtime/run.py` | 1~400 / 401~800 / 801~1200 / 1201~1491 |
| `109/check_mana.py` | 1~155 |
| `Collection/patches/PitBull4.patch` | 지정 변경부 7764~7836 및 전체 git diff |
| `109/review-brief.md`, `109/patch-check.md` | 각각 1~9, 1~10 |
| 36장 계획·36.2-rev 세부계획·요청 대장·TRIAGE | 각각 1~151, 1~3, 1~10, 1~4 |
| 실행 기록 | `109/work_log.md:40~50,100~105` |
| 지정 규칙 | `D:/Projects/AGENTS.md:1~80`; review-chunking 스킬 1~138·두 정책 1~139/1~39; flow_interruption 1~66; full_file_read_required 1~57 |

파일 수정·삭제·스폰·게임 조작·커밋은 수행하지 않았습니다.