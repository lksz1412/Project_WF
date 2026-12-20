# 인계 — Devil Forever 애드온 모음집 · Claude → Codex 전체 인계 v0.1.5

작성: 2026-12-20 (Phase 27 Step 88) · 작업 가지 `claude/adoring-hypatia-000557` · 인계 시점 HEAD = 이 가지에서 `git log -1` 로 확인 (마지막으로 알려진 값 `f7ff77e1` 또는 그 뒤 · 이 문서를 넣는 커밋은 master 가 만든다)

이 문서는 사용자 지시 R403·R404 로 쓴다.

- R403 원문: "이번 작업을 마치면 너는 코덱스에 아예 업무를 넘길 핸드오버를 준비해"
- R404 원문: "특히 어떤 작업을 어떤 지시하에 어떻게 작업했고, 어떤 문제점들이 있었고, 어떻게 해결하려고 했는지를 상세하게 적어. 그것을 기반으로 문제가 있는 부분이 있었는지 그쪽에서 검사하고 수정할 방법을 찾도록."
- R405 원문(인계 작성 중 받음 · 대장 :282): "칼 이미지는 기존이 맞아. 칼 이미지 말고 다른곳들만 자연스럽게 이어지는 하나의 덩어리로 만들라고 하는 것까지 핸드오버에 넣어"

그래서 이 문서의 목적은 둘이다. ① 다음 작업자(Codex)가 이 일을 끊김 없이 이어받는다 — 첫 일은 ③-1(alliance 하단 HUD, 칼 빼고 한 덩어리). ② 다음 작업자가 Claude 가 한 일을 **감사**해 결함을 찾고 고칠 방법을 고른다. ②를 위해 모든 주장에 근거 위치를 붙였고, Claude 의 오독·실패·거절된 결과도 숨기지 않고 적었다.

---

## 0. 읽는 법 · 근거 표기

| 표기 | 뜻 | 실제 위치 |
|---|---|---|
| `R<번호>` | 사용자 요청 대장 행 | `Claude/results/REQUEST_LEDGER_phase27.md` (R152–R379 = 표 행 · R380–R405 = 표 아래 줄 기록, R405 는 :282) |
| `Step <N> 이력` | 스텝 이력 파일 | `Claude/results/Step <N> — <제목>.md` |
| `세부계획 Step <N>` | Phase 27 세부 계획서의 그 행 | `Claude/plans/2026-11-18-devil-forever-addon-collection-phase27-세부계획.md` |
| `마스터 플랜 :<줄>` | 마스터 플랜 줄 | `Claude/plans/2026-11-18-devil-forever-addon-collection-plan.md` |
| 커밋 해시 8자 | 작업 가지 또는 rf27 가지의 커밋 | `git show <해시>` |
| `work_log` 경로 | 작업 서브의 실행 기록(읽은 범위·영향 지도·게이트 판정 줄) | 각 절에 경로 |
| **근거 미발견** | 근거 문건을 찾지 못한 주장 | 그대로 둔다 — 감사 대상 |
| **미검증** | 게임 안에서 확인되지 않은 동작 | 정적 검사·Lua 하네스 통과는 게임 통과가 아니다(마스터 플랜 :486) |

판단을 적은 곳은 「Claude 판단」 으로 따로 밝혔다. 이 문서를 쓴 서브가 이번에 직접 확인한 사실(파일 존재·git 상태)은 「(Step 88 확인)」 으로 적었다.

---

## ⑤ 인계 사슬 (먼저 읽을 순서)

1. `Codex/docs/HANDOVER_v0.1.0.md` — Codex 시기(Step 1–5)의 마지막 인계.
2. `Claude/docs/HANDOVER_v0.1.0.md` 본문 — Claude Phase 0–25 첫 인계 (2026-11-18).
3. 같은 파일 「갱신 — 2026-11-20」 — Phase 25 끝(0.1.5 빌드 구조).
4. 같은 파일 「갱신 — 2026-11-26 18:45」 — Phase 27 중간 세션 전환(Step 72 검수 전, Devil 6.1 Alpha 설치 중이던 때).
5. **이 파일** — Phase 27 Step 51–88 전체와 Codex 로의 전체 인계.

다음 작업자가 읽을 순서: 이 파일 → 마스터 플랜 본문(특히 「늘 지킬 제약」 :152–182, 「Phase 27 멈출 일 미리 점검」 :599–614, 「통짜 프레임 멈출 일」 :616–628) → Phase 27 세부 계획서 1–56 → 요청 대장 R152–R405 → 아래 각 절이 가리키는 work_log.

---

## 1. 현재 상태 (2026-12-20 기준)

| 항목 | 상태 | 근거 |
|---|---|---|
| 게임 폴더 설치본 | stage `D:/Projects/Project_WF/_local_only/claude-p27-stage-4633c2a0` · 커밋 `9e0859a0` (Step 86) · PitBull4판 0.1.5 · 30 폴더 · 4,241 파일 · 설치 2026-12-20 20:51:45 +09:00 · 설치 때 실행 중 게임 거절이 켜져 있었음(`allowRunningGame: false` — 지금 게임이 꺼져 있다는 뜻이 아님) | `_local_only/claude-p27-backup-16d4c177/installation.json` (Step 88 확인) · 대장 「Step 86 처리」 줄 |
| 그 설치 직전 백업 | `D:/Projects/Project_WF/_local_only/claude-p27-backup-16d4c177` (AddOns 4,363 파일 · WTF 115 파일 + `installation.json`) | 같은 `installation.json` |
| 설치 뒤 손댄 것 | Musca Auras 계열 6 폴더(WeakAuras·WeakAurasArchive·WeakAurasModelPaths·WeakAurasOptions·WeakAurasTemplates·WeakAurasCompanion)를 대장 R393 행의 캐릭터 `AddOns.txt` 에서 disabled. 애드온 파일과 저장값(주술사 팩 오라 89개)은 그대로. 백업 `_local_only/rf27/work/gamecheck-r388/backup-addons-txt-20261220-200205.txt` | R392·R393 |
| 작업 가지 | `claude/adoring-hypatia-000557`, worktree `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557` · HEAD = `git log -1` 로 확인 (마지막으로 알려진 값 `f7ff77e1` 또는 그 뒤) | `git log` (Step 88 확인) |
| 원격 반영 | 로컬 원격 추적 ref 기준: `origin/main` = `c64dcd7c` (Phase 26 Step 50), `origin/claude/phase27-local-20261124` = `4ef91d5c`. 작업 가지 이름의 원격 ref 는 없다 → `4ef91d5c` 이후 작업은 원격에 없는 것으로 보인다 (fetch 하지 않아 **미검증**) | `git branch -a` (Step 88 확인) |
| rf27 가지 | worktree `D:/Projects/Project_WF/_local_only/rf27` · 가지 `codex/theme-redraw-20261127` HEAD `d5c685cb` (Step 82/83 도구) · 작업 가지에 병합됨(`d3bce81f`, `d5c685cb` 는 HEAD 의 조상) | `git log`, `merge-base --is-ancestor` (Step 88 확인) |
| rf27 작업 트리 | 커밋 안 된 변경 238개 — troll Ornaments TGA(R340 으로 쓰지 않는 21:04 troll 재작화)와 `References/codex-appearance/29-theme-decoration/…` alliance 기록 파일. 지우거나 커밋하지 않은 채로 있다 | `git status` (Step 88 확인) · R340 |
| 작업 가지 작업 트리 | 추적 안 된 파일 10개 — `References/claude-appearance/81-weapon-refs/doomhammer-1..4`, `shalamayne-1..4`, `81-codex-snapshots/alliance-r347/uhd-*-final.png` | `git status` (Step 88 확인) |
| main 병합 | 하지 않음. 사용자 허락 필요(R351 대장 처리 칸 요약 — 원문 없음: "merge into the work branch and game install stay with the user (merge needs permission)") | R351 |
| 릴리스 | GitHub 태그는 `v0.1.4` 하나. v0.1.4 는 고치지 않는다. v0.1.5 릴리스(세부계획 Step 54)는 하지 않음 · FUF 판 릴리스(Step 55)는 R364 로 취소 | `git tag` (Step 88 확인) · 세부계획 Step 54·55 |
| Step 87 (alliance) | v1–v4 **채택 안 함**(R405 "칼 이미지는 기존이 맞아"). 아무것도 설치하지 않았다. 남은 일은 ③-1 — 칼은 지금 설치본 그대로 두고 칼 밖의 모든 곳을 자연스럽게 이어지는 한 덩어리로 | R405 (대장 :282) |
| Phase 27 Result | 없음. 세부계획 Step 57(닫기) ⏸ | 세부계획 Step 57 |

---

## ① 받은 지시 — Phase 27 의 사용자 결정 (따옴표 안 = 사용자 원문 · 따옴표 없는 칸 = 대장 처리 칸 요지 — 원문은 대장 행에서 확인)

Phase 27 은 R152 로 열렸다: Codex 토큰이 떨어져 Codex 가 하려던 일을 Claude 가 이어받았다. 아래는 지금도 효력이 있는 결정만 주제별로 모았다. 대체된 결정은 「→」 로 표시했다.

| 주제 | 결정 (따옴표 = 원문 · 그 밖 = 요지) | 대장 |
|---|---|---|
| 범위 | "헤키리 관련된것 빼고는 전부 진행하자. 애드온 만들어서 설치해두면 내가 리로드하고 확인해볼게." | R153 |
| 게임 확인 방식 | "내가 게임 플레이를하지 말랬지 애드온 설정을하지 말랬냐? 화면 캡쳐랑 적용 내용 확인해오는 건 하이쿠 서브세션에 맡겨서 해와라. … 대신 한단계 한단계 커밋은 제대로해라." | R154 |
| 그림은 Codex, Claude 는 코드·위치 | "테마 그림은 내가 코덱스한테 시킬게 너는 코드단, 위치단 같은 쪽을 봐줘." | R162 |
| 채팅 | 자체 채팅 개발 취소(R166) → "Chattynator로 GO" + 세 창 배정 | R166·R167 |
| 설치 뒤 명령 금지 | "아니 처음 설치한 사람한테 명령어를 치라고 한다고? 그게 말이돼?" | R205 |
| 전투 알림 | Musca Auras 를 모음집에 넣고 Hekili 는 설치 안 함(R208) · "Musca로" · 소리 끔 | R208·R223 |
| 배치 하나 | Old 배치와 New/Old 전환 칸 제거, New 만 | R226 |
| 배치 기준 | 데빌 테마(New) 기준, 다른 테마는 Codex 가 데빌 구조로 다시 그림 · 늘린 나사 금지 | R219 |
| unit 프레임 | "핏불로 고정하기로하고 뉴 올드 두 버전 테스트까지 해보고 뉴 버전으로 가기로했는데 그 내용은 어디가고 개소리냐?" — PitBull4 고정, FUF 릴리스 없음 | R364 |
| 오라 배치 | 아군(나 포함) = 버프 바로 위·내 것 큼, 적 = 디버프 바로 위·내 것 큼(R259) · 아군 디버프 전부 큼·적 버프 전부 큼·실제 개수만큼(R260) · 오른쪽 위(기본 버프 창)로 보내지 않음(R245) | R245·R246→R259·R260 |
| 해제 테두리 | 해제 가능한 디버프만 종류별 테두리 색 | R247 |
| 테마 | troll 제외 "과감히 트롤은 버리고 간다. 트롤 배제" · devil2 별도 테마(devil 은 그대로) | R340·R278 |
| devil2 무기 | 왼쪽 둠해머, 오른쪽 샬라메인(R276·R305) · 호드/얼라 판과 같은 크기·위치(R306) · 데빌 어깨 선 없음(R341) · 칼은 손잡이를 Dominos 아래로 넣어 키움(R320·R356) | R305·R306·R320·R341·R356 |
| alliance 칼 | 한 캡처를 손잡이 중심선으로 나눈 위/아래 반쪽 — 왼쪽 = 위 반쪽 뒤집기, 오른쪽 = 아래 반쪽(R360) · 오른쪽과 같은 배율(R358) · "원본 이미지상 저게 맞으니까 그대로둬."(R362) · **지금 설치본의 칼이 맞다 — Step 87 칼 변경 안 받음** (R405) | R358·R360·R362·R405 |
| alliance 남은 일 | "칼 이미지 말고 다른곳들만 자연스럽게 이어지는 하나의 덩어리로" | R405 |
| 해상도 우선 | "지금처럼 둬. uhd가 메인이고 나머지는 덤이야" | R361 |
| 통짜 그림 | "통째로가." + 나머지 12종도 한 덩어리로 · Step 82 통짜(지금 그림 그대로) 채택 "적당하다. ㅇㅋ 저렇게 가자" | R381·R386 |
| Codex 재작화 거절 | "얼라 이전 버전이 더 낫다" · "전부다 원본이 더 낫다" · "일 그만두고 이미 있는것만 처리해라" | R383·R384·R385 |
| 바 둘레 양옆 조각 | "모든 도미노스 테두리 양측에 이어지는 경사로 이미지들 전부 제대로 뜨게 만들어야해. 그리고 다른 딜미터기, 어그로미터기 같은거 둘다 그냥 그 위에 얹어지는거야. 위치는 지금 그대로 두고 …" | R394 |
| 하단 HUD 한 장 | "86 진행, 장식 전부 한 장에 넣어 모든 테마가 전부 다 필수로 지켜야하는 대화창 규격, 도미노스, 미니맵 규격들을 제대로 지켜야한다. 그리고 얼라는 다시 한번 제대로 이미지 검토를 코덱스 astra 6.3 에 수정하게 맡겨라. …" | R397 |
| 문장(crest) | "문장은 대화창의 배경에 깔리도록 하라는건데 왜 뭐가 문제인건데" — 문장은 대화창 배경 설계 그대로 | R398 |
| 인계 | R403·R404·R405 (맨 위) | R403–R405 |

---

## ② 작업 요약 — Step 51–88 한눈에

| Step | 내용 | 결과 | 근거 |
|---|---|---|---|
| 51 | 테마 넘김 그림 63장(코드 생성)·`ThemeSwitcher.lua` | ✅ `c34716a3` | Step 51 이력 |
| 52 | 로컬 설치 도구 `install_local.ps1`·확인표·첫 설치 | ✅ 설치(백업 `5b85dff4`) | Step 52 이력 |
| 53 | Haiku 서브 화면 확인 | ✅(막힘 3회 → 사용자 직접 확인 R158) | Step 53 이력 2개 |
| 54 | 릴리스 v0.1.5 | ⏸ | 세부계획 Step 54 |
| 55 | 릴리스 v0.1.5-fuf | 취소(R364) | 세부계획 Step 55 |
| 56 | 두 판 ZIP·카탈로그·설치기 시험(선행) | ✅ 옛 후보 ZIP 기준 | Step 56 이력 |
| 57 | Phase 닫기 | ⏸ | 세부계획 Step 57 |
| 58 | 사용자 확인 결함 고침 4회차 | ✅ | Step 58 이력 |
| 59 | HUD 부품 조립 코드·Codex 부품 규격서 | ✅ | Step 59 이력 |
| 60–63 | Chattynator 교체·한영·패널 맞춤·자동 다시 적용 | ✅ | Step 60–63 이력 |
| 64–69 | Hekili 빼기·Musca·Old 제거·데빌 기준·Details 두 창·Grid2 | ✅ | Step 64–69 이력 |
| 70–72 | 오라 배치 조사·제안·사용자 선택·해제 테두리 | ✅ | Step 70–72 이력 |
| 73 | Codex 테마 13종 검수 | ✅ C0 M4 m6 | Step 73 이력 |
| 74 | DevilUI 6.1 Alpha 원본 설치 → 제거·복원 | ✅ | Step 74 이력 · R253 |
| 75 | 인벤 Devil 게시판 읽기 | ✅ | Step 75 이력 |
| 76 | Codex HUD 가지 인수(병합 `893b1999`) | ✅ | Step 76 이력 |
| 77 | Codex 장식 발주문 `appearance-29` | 🔄 발주문 끝, 제출은 사용자 몫 | 세부계획 Step 77 · 스텝 이력 파일 **근거 미발견** |
| 78 | Devil 밖 오라 배치 조사 | ✅ | 세부계획 Step 78 · 스텝 이력 파일 **근거 미발견** |
| 79 | 아군/적군 오라·무기 버프·Musca 1.22.0 | ✅ 설치 `f865225e` | Step 79 이력 |
| 80 | Claude 장식 그림 | 중지(R264) | 세부계획 Step 80 · 스텝 이력 파일 **근거 미발견** |
| 81 | codex 플러그인으로 테마 재작화 | 세부계획 표기 🔄 · 실제로는 R352·R363 병합·설치 뒤 R376–R380 에서 Step 82 로 넘어감 | 세부계획 Step 81 · R267–R379 · 스텝 이력 파일 **근거 미발견** |
| 82 | 통짜 프레임 Lua + 13종 통짜 | ✅ rf27 `d4f0219d`, 병합 `d3bce81f`, 설치 R386 | 세부계획 Step 82 · `handoffs/phase27/step82/work_log.md` |
| 83 | Codex 13종 통짜 재작화 | 중지(R384) | 세부계획 Step 83 |
| 84 | 설치본 게임 확인(진단) | ✅ 원인 찾음 | 세부계획 Step 84 · 대장 「Step 84 진단」 줄 |
| 85 | 바 둘레 양옆 조각 항상 표시 | ✅ `7f250fbe`, 설치 | Step 85 이력 |
| 86 | 하단 HUD 전체 한 장 | ✅ `9e0859a0`, 설치(현재 설치본) | Step 86 이력 |
| 87 | alliance Codex gpt-6.3-astra 재작화 v1–v4 | v1–v4 채택 안 함(R405) · 칼 밖 한 덩어리 작업은 Codex 에 넘김(③-1) | 대장 Step 87 줄들 · R405 |
| 88 | 이 인계 | 🔄 | 세부계획 Step 88 |

세부계획 Step 81·87·88 상태 칸과 Step 77 「제출 대기」 는 이 문서 작성 시점 표기 그대로다.

---

## 3. 작업별 상세 (R404 형식)

각 절은 같은 칸을 쓴다: **지시** / **작업 방법** / **문제점** / **해결 시도** / **미검증·남은 위험** / **Codex 가 검사할 곳**.

### 3.1 Step 51 — 테마 넘김 그림·코드

- **지시**: Codex 발주문 `Collection/codex-briefs/appearance-26-theme-switcher.md` 의 Codex 몫(그림·코드)을 Claude 가 한다(R152–R154).
- **작업 방법**: 작업 A(bada-a2-coder)가 생성 도구 `Collection/tools/theme_switcher_art.py`(배포 안 함, 같은 입력이면 같은 바이트), TGA 63장(`DevilForever_Skin_StatusStrip/Media/ThemeSwitcher/<preset>/`), `ThemeSwitcher.lua` 106→236줄, 시험 `tests/statusstrip/theme_switcher.py` 를 만듦. 검수 B(bada-a3-reviewer) 중대·중간 0, 경미 4. 커밋 `c34716a3` (Step 51 이력 :7–:32).
- **문제점**: `patches.py:140` 의 `os.devnull` 이 Windows 에서 Git diff 로 넘어가 실패 — 스크래치 래퍼로 돌림(Step 51 이력 :32). 이 문제는 Phase 27 끝까지 남았다(4.1).
- **해결 시도**: 도구는 고치지 않고 래퍼 사용(원래 있던 문제로 분류).
- **미검증·남은 위험**: 화살표 글자 대체 때 `SetTexture(nil)` (작업 A 판단 — 게임 확인 항목, Step 51 이력 :25). 이후 Step 58 D1 에서 실제 게임 오류("Font not set")가 나왔다(3.5).
- **Codex 가 검사할 곳**: `ThemeSwitcher.lua` 의 글꼴 설정 순서와 텍스처 대체 분기 · `python -I Collection/tools/theme_switcher_art.py --check` · R226 으로 지운 버전 전환 그림 6장이 코드에서 참조되지 않는지(Step 67 이력 :6).

### 3.2 Step 52 — 로컬 설치 도구·확인표·첫 설치

- **지시**: 빌드해 게임 폴더에 설치, 사용자가 리로드해 확인(R153·R154).
- **작업 방법**: 스테이징 도우미 `stage_build.py`(당시 스크래치, 지금 저장소 `Claude/results/handoffs/step88/stage_build.py`)가 `build.install_selection → install_sources → check_sources → plan_entries` 순서로 설치 트리와 `receipt.json` 을 만든다(`Claude/results/handoffs/phase27/iter_1/work_log-52.md:40,67`). 새 도구 `Collection/tools/install_local.ps1`: 게임 경로 고정·Wow.exe·실행 중 거절·링크 거절·영수증 대조 → `AddOns`·`WTF` 백업과 목록 대조 → 패키지 폴더만 미러 → 설치 뒤 대조 → `installation.json`. 확인표 `Collection/codex-briefs/phase27-game-check.md`. 복원 지점 커밋 `b8e1a889` 뒤 설치, 백업 `claude-p27-backup-5b85dff4` (Step 52 이력 :6–:10).
- **문제점**: 검수 중간 3 — M1 측정식이 화면 아래 기준, M2 반만 설치됐을 때 알리지 않음, M3 「원래 preset 으로 되돌리기」가 설정을 덮어씀(Step 52 이력 :9).
- **해결 시도**: 같은 A 가 한 번에 고침 → 같은 B 재검증 중대·중간 0.
- **미검증·남은 위험**: `stage_build.py` 는 Phase 27 내내 저장소 밖 스크래치에 있었고, Step 88 에서 `Claude/results/handoffs/step88/stage_build.py` 로 저장소에 들어왔다(코드는 스크래치 사본과 같고 머리 docstring·주석 두 줄만 더함 · Git Bash 에서 실행). 쓰는 곳 경로(`WORKTREE`·`LOCAL`)가 파일 안에 고정돼 있다. `build_wrap.py`(`_local_only/rf27/work/step85/`)는 여전히 저장소 밖이다.
- **Codex 가 검사할 곳**: `install_local.ps1` 1–223 (백업 이름 규칙 `^claude-p27-backup-[0-9a-f]{8}$` :131, 게임 실행 중 거절 :58) · 스테이징 도우미를 저장소 도구로 올릴지 결정(4장).

### 3.3 Step 53 — Haiku 서브 화면 확인 (실패)

- **지시**: 화면 캡처와 적용 확인은 Haiku 서브세션이 한다, 플레이는 하지 않는다(R154).
- **작업 방법**: 화면 확인 서브(bada-a4-helper 정의, Haiku)가 computer use 로 확인표를 돌리게 함.
- **문제점**: 1회차 = 접근 요청 `user_denied`(사용자 취침 중, R155) · 2–3회차 = 키 입력 묶음이 "Batch aborted after 0 of 9 actions (user interrupt)" 로 세 번 멈춤, 명령 0줄. 원인 **근거 미발견**(Wow.exe 권한 상승 아님은 확인) (Step 53 이력 두 파일).
- **해결 시도**: 사용자가 직접 확인(R158) → 결함 5건이 Step 58 로.
- **미검증·남은 위험**: 컴퓨터 사용으로 게임을 조작·확인하는 경로는 이 PC 에서 한 번도 성공하지 않았다(Step 84 도 — 3.15).
- **Codex 가 검사할 곳**: 게임 확인은 사용자 스크린샷(`_forever_/Screenshots`)을 기준으로 삼는 편이 기록상 유일하게 맞았다(R389).

### 3.4 Step 56 — 두 판 ZIP·카탈로그·설치기 시험 (선행 실행)

- **지시**: §11 질문 1 기본값(.NET SDK 설치)·릴리스 전 준비(R154).
- **작업 방법**: 후보 ZIP 두 판(커밋 `3facebd5`) 두 번 빌드 같은 sha256 · `ReleaseCatalog.json` 다시 씀 · .NET SDK 10.0.404(`C:\Users\lksz1\.dotnet`)로 `DevilForeverSetup.exe` 빌드 · `tests/installer/run.py` 9 PASS (Step 56 이력 :7–:12).
- **문제점**: 이 ZIP 들은 Step 58 이후 바뀐 코드(Chattynator·Musca·Hekili 제외·통짜 그림)를 담지 않는다. `ReleaseCatalog.json` 에 Hekili 가 남아 있다(Step 64 이력 :11 경미). FUF 판은 R364 로 릴리스하지 않는다.
- **해결 시도**: 없음 — 릴리스 때 다시 빌드하기로 기록(Step 56 이력 :23).
- **Codex 가 검사할 곳**: 릴리스 전 `catalog.py`·`ReleaseCatalog.json` 다시 쓰기, 설치기 재빌드(EXE ProductVersion 이 커밋 id 를 담음), FUF 코드 경로 제거(R364 대장 처리 칸 요약: "Build still has the fuf variant code path — removing it is listed for the close-out").

### 3.5 Step 58 — 사용자 확인 결함 고침 (1–4회차)

- **지시**: R158(상태띠에 테마 버튼 없음 · 늘어난 HUD 그림 · Grid2 자리·크기·정사각형 · V2 확정·주시 대상 가운데·오라 통일 · 대상의 대상 표시) → R159(Grid2 위 = 퀘스트 위, 오른쪽 = 퀘스트 왼쪽 · V1 은 Old 로 남기고 전환 칸 · 주시 대상은 플레이어와 대상 사이 가운데) → R160 → R161("두배는 커져도될것") → R162.
- **작업 방법**: 같은 A 가 먼저 진단(D1 `SetText` 가 글꼴보다 먼저 불려 "Font not set" · D2 HUD 그림 늘어남 · D3–D5) → 커밋 `a2531127`·`5389bbf9`·`87e617fd`, 설치 3회(백업 `767a1dcc`·`a48b4467`·`65cdb3bf`) (Step 58 이력 :6–:10).
- **문제점**: 3회차(HUD 그림 잘라 붙이기)는 그림이 테마마다 손그림 한 장이라 반복 조각이 없어 멈춤 → R162 로 Step 59. 4회차 Grid2 두 배 칸은 40인 창에서 겹침(줄이지 않고 시험에 고정, 사용자 판단 대기).
- **해결 시도**: Grid2 크기는 뒤에 R233 으로 75% 로 줄임(3.8).
- **Codex 가 검사할 곳**: New/Old 전환은 R226 으로 사라졌으므로 Step 58 의 전환 관련 코드가 Step 67 에서 남김없이 지워졌는지.

### 3.6 Step 59 — HUD 부품 조립 코드·Codex 부품 규격서

- **지시**: R162.
- **작업 방법**: `Collection/codex-briefs/appearance-27-hud-parts.md`(부품 규격) · `Composition.lua` 부품 조립(같은 배율, 반복 띠는 자르고 늘리지 않음, 단축바 1–3 둘레 틀 = 실제 Dominos 바 + 여백, 마우스 끔) · 임시 부품 도구 `tools/hud_parts.py` · 시험 `tests/composition/parts.py`. 커밋 `7797ed71`·`034a2552`, 설치(백업 `77d4a273`) (Step 59 이력).
- **문제점**: 검수 중간 1 — Dominos 바를 끌어 옮기면 틀이 안 따라감.
- **해결 시도**: `SavePosition` 훅 추가 → 재검증 중대·중간 0.
- **미검증·남은 위험**: 이 부품 경로는 Step 82·86 이후 **통짜 그림이 맞지 않을 때의 폴백**으로만 쓰인다. 틀이 Dominos 흐려짐을 따라가지 않음(경미).
- **Codex 가 검사할 곳**: `Composition.lua` 의 폴백 경로가 Step 85 변경 뒤에도 게임에서 맞게 도는지(3.17).

### 3.7 Step 60–63 — 대화창 Chattynator · 한영 · 패널 맞춤 · 자동 다시 적용

- **지시**: R163·R166·R167(Chattynator, 세 창 배정) · R169(한영 안 됨) · R172(사용자 시험: `/run ChatFrame1EditBox:SetScale(1)` 로 한영 됨) · R173·R175(탭 줄을 테마 띠에, 글 영역은 패널 안) · R176·R177·R179·R181–R185 · R186–R198(Step 61 뒤 재확인) · R205(명령 금지).
- **작업 방법**:
  - Step 60: Chattynator 237 싣기, Devil 스킨 패치 `Collection/patches/Chattynator.patch`, `DevilForever_ChatSetup/Chattynator.lua` 세 창 한 번 채움. 커밋 `e4b74671` (Step 60 이력).
  - Step 61: 입력창 배율 1(R172 원인 = Chattynator `Display/Main.lua:243` SetScale), 패널 맞춤, 전장·파티찾기 채널, 이름 크기, V2 시전 막대, 첫 접속 다시 적용. 커밋 `2f2513c1` (Step 61 이력).
  - Step 62: 1번 창 최소 크기 240×140 문제, 탭 줄 가운데 = 테마 띠 가운데(R187 이 R175 보다 우선), 타이머 ReloadUI 가 실행되지 않아 예약 + `/dfp go` 안내, 레벨·이름 가운데, 토템. 커밋 `adf8004a` (Step 62 이력).
  - Step 63: 같은 접속에서 PitBull4·Quartz 에 적용, Dominos·Grid2 는 다음 접속(`layoutRevision.due`), 명령 없음. 커밋 `7c64e649` (Step 63 이력).
- **문제점**: R173 과 R175 가 동시에 맞지 않아 Step 61 에서 R175 우선으로 기본값을 골랐는데 사용자가 R187 로 뒤집음. R186: 한영 여전히 안 됨·New/Old 전환 먹통·창 크기 안 맞음("크기를 맞춘게 맞냐? 장난해?"). Step 62 는 사용자에게 `/dfp go` 를 치게 했고 R205 로 거절됨.
- **해결 시도**: Step 62 → Step 63 으로 명령 없는 적용. Step 63 검수 중간 1(사용자가 고른 버전을 다음 접속에 덮어씀) 고침.
- **미검증·남은 위험**: Step 63 경미 3건 — 판정이 `profiles.Default` 만 봄, Quartz 가 꺼져 있으면 그 몫이 나중에 안 옴, `due` 지우기가 캐릭터를 안 봄(Step 63 이력 :21). 한영이 배율 1 에서 되는 원리 **미검증**(Step 62 이력 :33). R234 대화창 높이는 "코드 변경 없음(테마 그림 쪽)" 으로 닫음(Step 69 이력 :6).
- **Codex 가 검사할 곳**: `!DevilForever_Core/Presets.lua` 의 `due` 처리(Step 63 이력 인용 줄 :691–695,765 — 이후 수정으로 줄 번호가 바뀌었을 수 있음) · `DevilForever_ChatSetup/Chattynator.lua` 의 FIT_VERSION·패널 사각형 계산 · 통짜 그림(Step 86) 이후 패널 안쪽 사각형이 그림과 여전히 맞는지(spec 게이트는 개구부만 본다).

### 3.8 Step 64–69 — Hekili 빼기 · Musca · Old 제거 · 데빌 기준 · Details 두 창 · Grid2

- **지시**: R208·R223(Musca, Hekili 폴더 빼기, 소리 끔) · R212–R214 · R216–R221·R225·R229·R230(데빌 기준, 같은 폭 세 창, 시간 표시 끔) · R226(Old 제거) · R227·R228(Details 두 창) · R232("Musca 받아. 내가 선택했는데 당연히 받아왔어야하는거 아니냐?") · R233–R237(Grid2 75%, Details 쌓기, 글씨).
- **작업 방법**: Step 64–68 묶음 커밋 `d3a8f50b`, 설치(백업 `fd219cb7`) · Musca 1.21.0 + Step 69 커밋 `77b4e898`, 설치(백업 `fe55b18b`, 2026-11-26 18:31) · 게임 폴더 Hekili 11 폴더는 `_local_only/claude-p27-removed-hekili-e540a46b` 로 옮김(삭제 없음) · Kaliel's Tracker 는 `_local_only/claude-p27-removed-56d0823d` 로 옮김(R215) (Step 64–69 이력, R215·R223).
- **문제점**:
  - R223 에서 Musca 를 골랐는데 Claude 는 다운로드 승인이 따로 없다고 보고 받지 않음 → R232 에서 사용자가 지적. (대장 R232 처리 칸: "R223 picked the addon but did not name a download, so it was held")
  - R227: Details 2번 창을 만들지 않던 원인 = `DevilForever_DetailsLayout/Layout.lua:36–40` 이 없는 창을 만들지 않고 거절 — 마스터 플랜 Phase 10(:243)의 의도를 놓침.
  - Step 68 의 Details 자리는 빈자리가 없어 기본값으로 정했고 R235 로 대체.
  - Step 64·69 묶음 첫 설치 시도는 백업 폴더 이름 규칙 오류로 rc=1(아무것도 안 바꿈) (Step 69 이력 :32).
- **해결 시도**: R232 뒤 받음 · Step 68 → Step 69 로 자리 교체.
- **미검증·남은 위험**: Step 64 경미 — `WeakAurasSaved` 는 `/dfp` 저장·복원에 없음, `/wa` 창 클릭음 남음, 주술사 팩 오라 **미검증**(Step 64 이력 :40). Grid2 글씨 한 번 바꿈이 사용자가 고른 값도 바꿀 수 있음 · fhd Details 자리 빠듯 · Details 가 오른쪽 장식과 겹침 허용(Step 69 이력 :11).
- **Codex 가 검사할 곳**: `Defaults/WeakAuras.lua` 의 `freshOnly` 처리 · Musca 첫 접속 환영 창이 직업 팩을 설치하는 경로(`WeakAuras/WeakAuras.lua:663–693`, R391)를 막는 기본값이 없다는 점(3.16) · `DetailsLayout/Layout.lua` 의 자리 값과 통짜 그림의 겹침(R394 로 미터는 그림 위에 얹는 것으로 결정).

### 3.9 Step 70–72·75·78·79 — 오라 배치

- **지시**: R238–R244(인벤 Devil 조사·제안 4종, R244 = 통계 3 + 독자 1) · R245("뭔 개소리야 오른쪽 위로 왜 보내.") · R246(사용자 직접 선택) · R247(해제 테두리) · R254·R255·R256(동시 조사 승인) · R258(무기 버프, 내 버프 크게, Musca 1.22.0 "신버전 따라가") · R259·R260.
- **작업 방법**:
  - Step 70: 이미지 68장 판독·설정 93파일·프로필 119개 집계 → `Claude/results/handoffs/phase27/proposal-70-auras.md` (Step 70 이력).
  - Step 71: 고쳐 쓰기 시작 전 R246 으로 중단(Step 71 이력).
  - Step 72: `Layout.lua` 에 `debuffs_first`, HideBlizzard `aura`, 해제 테두리(`!H`). 검수 중대 1 = Forever 에서는 디버프가 게임 쪽 표시로 넘어가 테두리 코드가 디버프를 못 봄 → 1차(전투 밖 읽기 + 전투 중 게임 고리) → 재검수 중간 1(고리를 전투 중에만 만듦) → 2차(고리는 전투 밖에서만 만들고 전투 중엔 `SetUnit`/`UpdateAllAuras`) → 중대·중간 0. 커밋 `30060196`, 설치(백업 `a9d11069`, 커밋 `accb33c0` 메시지) (Step 72 이력).
  - Step 75: 게시판 159글 읽기(Step 75 이력). Step 78: Devil 밖 조사(세부계획 Step 78, 이력 파일 **근거 미발견**).
  - Step 79: 아군/적군 배치, 내 것 큼, 무기 강화 버프(`C_Item.GetWeaponEnchantInfo`), Musca 1.22.0(file 9817695), revision 11. 검수 중간 1(주시 대상 크기) → master 가 R182(소환수 크기 유지) 기준으로 결정. 커밋 `927aa575`, 설치(백업 `09c1b7aa`, 커밋 `6453fec2` 메시지) (Step 79 이력).
- **문제점**: Step 70 제안이 오른쪽 위 기본 버프 창을 쓰는 안을 담아 R245 로 거절. Step 72 의 첫 구현은 Forever 의 디버프 표시 구조를 놓쳐 중대 결함.
- **미검증·남은 위험**: 전투 중 고리·전투 중 배치·무기 아이콘 모두 게임 **미검증**(Step 72 이력 :25, Step 79 이력 :26, 확인표 §18·§20) · 주시 대상에 R259 규칙을 줄지(R182 vs R259) 결정 대기 · 반응 판정은 `UnitIsFriend`.
- **Codex 가 검사할 곳**: `Collection/AddOns/PitBull4/Modules/Aura/{Layout,Update,Forever,Highlight}.lua` 와 `Collection/patches/PitBull4.patch` 일치(`patches.py verify`) · `tests/pitbull4runtime/run.py` · 전투 중 taint 가능성(보호 프레임을 전투 중 만지지 않는지).

### 3.10 Step 73·76·77 — Codex HUD 가지 검수·인수·장식 발주문

- **지시**: R248(Codex 13종 검수) · R250 · R252(① 이미지는 완성, 나머지는 Claude ② 비치는 게 좋다 ③ 장식 다시 의뢰 — "니가 코덱스 앱을 컴퓨터 유즈로 켜서 의뢰를 넣어라" ④ 상태띠 최상위).
- **작업 방법**: Step 73 검수 B(bada-b-auditor, P4 10라운드) 중대 0 중간 4 경미 6, master 가 네 건 모두 원문 재측정으로 확인(Step 73 이력 :13) · Step 76 병합 `893b1999`, `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` 작성, Codex `Composition.lua` 변경 정독 — 결함 없음(Step 76 이력) · Step 77 발주문 `Collection/codex-briefs/appearance-29-theme-decoration.md` (커밋 `7d1d15fd`).
- **문제점**: Step 77 의 Codex 앱 제출은 컴퓨터 사용 접근이 거절되어(20:27) 사용자 몫으로 남음(세부계획 Step 77). Codex 장식 결과는 R263 에서 사용자가 거절("코덱스 개새끼가 내가 돈을 받아도 안쓸 쓰레기를 생성해놨다").
- **Codex 가 검사할 곳**: `CLAUDE_REVIEW.md` 가 적은 M1–M4 가 지금 코드에서 어떻게 되었는지(통짜 그림 뒤 대부분 의미가 바뀜) · Step 76 결정 대기 「Masque 가 나중에 만든 Normal 영역 감시 누락 가능」(Step 76 이력 :25) — Step 84 의 Onyx 검출 실패와 이어질 수 있다(3.15, Claude 판단).

### 3.11 Step 74 — DevilUI 6.1 Alpha 원본 설치·제거

- **지시**: R249("저 6.1 알파라고 되어 있는애가 진짜 찐 근본이다. 우리것은 백업하고 저 설치하는거 컴퓨터 유즈로 설치해봐라.") → R253("알파 분석 끝났으면 삭제해 … 우리것으로 되돌려.").
- **작업 방법**: 설치 EXE 는 실행하지 않고 커밋된 정적 추출본 `work/old-reference-collection-0qlzzyxg/extracted-alpha-nsis` 를 복사(SPECIAL 변형), 우리 폴더는 이름 바꿔 보관, WTF 사본 (Step 74 이력). R253 에서 Devil 폴더를 `_local_only/claude-p27-devil61-backup-b3cc320e/AddOns.Devil61Alpha` 로 옮기고 우리 것 복원(R253 처리 칸).
- **문제점**: 판 차이(게임 16001 vs Devil 60100) — 게임에서 실제로 어떻게 보였는지 기록 **근거 미발견**. R251 에서 사용자가 설치 여부·위치를 의심해 확인함.
- **Codex 가 검사할 곳**: 게임 `Fonts` 에 추가했던 2002.ttf·2002b.ttf·K_Damage.TTF 가 R253 에서 `Fonts.Devil61Alpha` 로 옮겨졌는지(R253 처리 칸 "3 fonts to …/Fonts.Devil61Alpha").

### 3.12 Step 80 — Claude 장식 그림 (중지)

- **지시**: R263("장식을 니가 한번 만들어볼래? … 니가 더잘할듯").
- **작업 방법**: 생성 도구 `Collection/tools/theme_decoration_art.py` 와 horde·tauren fhd 샘플(커밋 `50277a06`).
- **문제점**: R264("니가 한게 코덱스가 아까한거랑 뭐가 다른데? 80년도 슈퍼마리오 나올 시절에나 쓸만했겠다. 스탑.") — 코드로 그린 장식은 품질이 모자람.
- **해결 시도**: 중지, 배포 안 함(세부계획 Step 80).
- **Codex 가 검사할 곳**: `theme_decoration_art.py` 가 배포 묶음에 들어가지 않는지(`Collection/tools/` 는 묶지 않음 — work_log-52 영향 지도).

### 3.13 Step 81 — codex 플러그인으로 테마 재작화 (R267–R379)

이 Step 은 대장 R267–R379 의 100여 행에 걸쳐 있고 스텝 이력 파일은 없다(**근거 미발견**). 기록은 대장, `Claude/results/handoffs/phase27/iter_5/work_log-81.md`, `audit_log-81-*.md`(17개), 발주문 `Collection/codex-briefs/appearance-30-theme-redraw-spec.md`·`appearance-30-review-round1.md`, 스냅샷 `References/claude-appearance/81-*` 에 있다.

- **지시(골자)**: R267(플러그인으로 Codex 에 명확한 명세를 주고 작업시켜라) · R268(종족별 구획·컨셉을 Claude 가 쥐여 줘라, 원화 중 살릴 것은 나이트 엘프뿐) · R270("니가 그림은 못그려도 판단은 잘하잖아? … 검수까지 하면서 작업물을 뽑아와야한다.") · 이후 테마마다 수십 건의 모양 지시.
- **작업 방법**: Claude 가 명세를 쓰고 `codex-companion.mjs task --write --background`(cwd rf27)로 보냄 → Codex 결과를 Claude 검수 B 가 보고 → 같은 Codex 스레드로 피드백(세부계획 Step 81). 사용자 승인된 테마는 스냅샷으로 보관(R271 등).
- **주요 흐름과 문제점**:

| 갈래 | 흐름 | 문제점 (대장) |
|---|---|---|
| horde 둠해머 | R272 호드 = 오크와 다르게 → R273 둠해머 → R279/R280 실제 무기 이미지 → R285/R286 재생성 말고 잘라서 누끼 → R288 손잡이 중심선 위아래 나눔 → R292 머리 쪽이 Dominos 쪽 → R293·R297–R300 크기·감싸기 → R302 "호드 완성" | R283 을 손잡이 중심 **가로 자름**으로 오독 → R287 "미쳤냐? 손잡이를 기준으로 나누라고." → R288 · R291 남은 옛 Codex 실행이 깃발을 주 모양으로 만듦 · R296 「높여」 를 위치 올리기로 오독 → R298 "아니 올리라는게 아니라 배율을 키우라고" |
| alliance 칼 | R274 샬라메인 → R275 오른쪽만 → R281 양쪽 반반 → R294 칼만 → R295/R301 배율 → R356 devil2 따라 → R358 왼쪽 같은 배율 → R360 위/아래 반쪽 → R362 그대로 → R363 설치 | R357 을 devil2 망치로 오독 → R358 "아니 얼라 칼이야기야" · R359 "망치는 왜 건들여" · R360 이전 코드(`split_weapon_redraw.oriented_half`/`fit_sword_pair`, e1fcf0f5)가 양쪽에 아래 반쪽을 썼고 검수가 거울 대칭만 봄 |
| devil2 | R276–R278 별도 테마 · R284 오독 → R305 "왜 니마음대로 바꾸냐?" · R306 같은 크기·위치 · R320 칼 끼워 넣기 · R341 어깨 선 제거 | R284("반반으로 좌우 배치하랬잖아")를 devil2 에도 적용한 오독. R323 을 devil2 로 오독 → R324 에서 언데드 이야기로 정정 |
| alliance 틀·금속 | R303/R307/R309/R310(이음매·한 덩어리) → R314(80년대 느낌) → R316(Claude 가 직접 누끼·영역 지정) → R326(은빛 몸체 + 금 테두리) → R327–R329·R338(남색) → R343–R348(Dominos 테두리 밝기·질감) → R350(올라온 상자 제거) → R365–R367(재현 불가·재채색) → R372–R379(fix2 거절·한 장 그리기·분할) | R304 "저딴걸 검수했다고 들이민거냐?" — 어깨 잘라 보기만 하고 보냄 · R345/R346 — 숫자 게이트(밝기·채도)만으로 「처리됨」 이라 보고, 눈으로 대조한 사람이 없었음 · R349 이미 R80–R82 로 정해진 것을 다시 물음(R351 에서 인정) · R365 — 출하된 alliance 둘레 TGA 24개는 git 이 무시하는 `work/` 스크립트와 손 수정으로 만들어져 저장소에서 재현 불가 · R367 — 자르기·작은 점 반복 루프 방식 거절 · R373 fix2 거절(아래 바를 덮어씀) · R374–R375 이미지 도구 최대 1672×941 → 같은 비율로 그려 키우기 · R378 출하 렌더를 「원화」 로 잘못 넘김 → 정정 |
| 언데드 | R311–R313 · R324 | — |
| 드워프 | R321–R322 · R330 · R331 · R336(모루 반토막, 망치 없음) | — |
| troll | R332–R335 → R340 제외 | 실제 WoW 이미지 찾기가 사용자 기대와 어긋남(R333·R334) |
| 부품 구조 확장 | R339 "니가 알아서 잘 만들어와라" → 선택 부품(배경 텍스처·둘레 두께·장식 층) | — |

- **병합·설치**: R352 rf27 → 작업 가지 병합 `b3614454`, 설치(stage `08731b2c`, 백업 `46555645`) · R363 칼 작업 병합 `5023f7fa`, 설치(stage `8ae62908`, 백업 `f39cab28`).
- **미검증·남은 위험**:
  - R353 aux 버튼이 alliance 둘레와 8/13/20 px 겹침(fhd/qhd/uhd, 추정) — 코드 변경 보류, 권고안 A 만 기록.
  - R356: FHD 칼은 프레임 밖으로 55 px 만 보임 — R361 로 그대로 둠.
  - R365 재현성 — 출하 파일을 생성기에 고정 자산으로 넣는 일(R366)은 R367 로 방법이 바뀐 뒤 마무리 기록 **근거 미발견**.
- **Codex 가 검사할 곳**: rf27 `work/` 아래 Codex·Claude 스크립트가 git 밖이라는 점(rf27 `.gitignore:17` `work/` — R365 처리 칸) · 출하 TGA 와 생성기 출력이 다른 곳(Step 85·86 의 `ornaments_data.py --check` 가 alliance qhd/uhd join TGA 4개 `differing=4` 를 「원래 있던 차이」 로 보고 넘김 — `handoffs/step85/work_log.md:39`).

### 3.14 Step 82–83 — 통짜 프레임 · Codex 13종 재작화 (거절)

- **지시**: R380 → R381("통째로가. 그리고 일단 나머지 12종도 동일하게 기존 완성버전을 배치한 한 덩어리로 만들어서 동일하게 배치할수 있게만들어. 또한 12종을 다시 코덱스에 의뢰해서 …") · R382(예상 시간 과대 지적) · R383·R384·R385 · R386.
- **작업 방법 (Step 82)**: rf27 에서 작업 A 가 `Composition.lua` 에 통짜 경로 추가(`WholeFrames.lua` 에 그 테마×해상도가 있고 범위·개수·서명이 맞으면 통짜 조각만, 아니면 지금 부품 경로 · pcall), 새 도구 `Collection/tools/hud_whole_art.py`(`--build`·`--check`·`--preview`, 뒤에 `--export`·`--ingest`·`--selftest-ingest`), 2의 거듭제곱 조각 442개. 게이트: 39 조합 렌더 차이 0(`handoffs/phase27/step82/work_log.md:68,125`). 검수 중대 1(링을 그림에 구우면 바를 옮길 때 링이 두 개) → 굽지 않고 따로 쓰는 링 그림으로 고침(같은 파일 :140–:178). 커밋 rf27 `d4f0219d`, 도구 `d5c685cb`, 병합 `d3bce81f`, 설치 R386(stage `af339845`, 백업 `6684ee1c`).
- **작업 방법 (Step 83)**: 테마 하나씩 Codex 재작화 → alliance·devil·devil2·dwarf·gnome 재작화, 사용자 전부 거절(R383·R384), horde 작업 중지. 재작화본은 `work/whole-r383/` 시험 루트에만(세부계획 Step 83).
- **문제점**:
  - `d4f0219d` 커밋 메시지는 "Alliance parts committed at the installed fix2 state they were built from." 라고 적었다. 그러나 대장 R372 는 fix2 를 "Not committed, not installed." 로, R373 은 "fix2 rejected by user" 로 적었고, 그 사이 설치 기록(R363 → R386)에도 fix2 설치는 없다. → 커밋 메시지의 「installed」 는 **근거 미발견**이고, Step 82 의 alliance 통짜 그림은 사용자가 R373 에서 거절한 fix2 부품으로 만들어졌을 수 있다(Claude 판단 · 감사 필요). 사용자는 그 뒤 R386 에서 통짜 결과를 보고 채택했고, R405 에서 그 설치본의 칼이 맞다고 했다.
  - 크기: 통짜 TGA 192,976,888 바이트(442 파일) — 압축 없는 32-bit 의 하한(step82 work_log :182).
  - 오래된 그림: 부품 그림만 바뀌고 자리가 같으면 서명이 같아 옛 통짜가 그려짐 → 부품을 바꾸면 `--build` 후 `--check` 필수(:181). 단 다시 그린 통짜를 ingest 한 테마가 생기면 이 규칙이 그 테마와 충돌한다(4.4).
  - 프리셋 폭과 다른 화면은 늘이지 않고 부품 경로로 돌아감(:85).
- **Codex 가 검사할 곳**: alliance `Themes/alliance/Parts/*`·`Ornaments/*`(d4f0219d 가 바꾼 45 파일)과 R373 거절 내용(아래 바가 모서리·칼 아래 반을 덮음)을 대조 — ③-1 작업의 입력 상태 확인을 겸한다 · `python -I Collection/tools/hud_whole_art.py --check`.

### 3.15 Step 84 — 설치본 게임 확인 (진단)

- **지시**: R387("설치했냐? 접속했는데 지금 뭔가 조금 엉망인데 특히 마르쿠스? …") · R388("…니가 설치한 UI 망가졌어. 코덱스한테 시켜서 컴퓨터 유즈로 띄워진 와우 창을 보고 뭐가 문제인지 찾아오라고 해라. 게임 실행까지는 내가 해놓을테니까 …") · R389 · R390("도미노스 테두리 좌우로 넣은 이미지들이 전부 깨져서 저따위로 나오는데").
- **작업 방법**: Codex(플러그인)에 창 캡처를 맡김 → Codex 실패(PowerShell 제한 언어 모드, Computer Use 'not approved to use wow') · Claude 쪽 캡처 `wow-window-1.png` 판독 · A1 진단(읽기 전용) (대장 「Step 84 중간」·「Step 84 진단」 줄). 산출 `_local_only/rf27/work/gamecheck-r388/{a1,claude}/`.
- **문제점**:
  - Claude 의 첫 보고 「HUD·Dominos·미니맵·채팅 등이 안 보임」 은 **틀렸다** — PrintWindow 캡처가 UI 층을 놓친 것이고 실제 화면엔 UI 가 있었다(R389 처리 줄).
  - 진단: devil2 망치의 `join_left`(above_surround 층)가 「측정한 바 둘레 == 저장 기본 상자 ±1 px」 일 때만 그려지는데(`Composition.lua:425–426,442` 당시 줄), 게임 측정 {430,1709,3410,1819} 이 저장값 {433,1712,3407,1816} 보다 3 px 큼 → 숨김. 원인 추정 = Onyx 검출 실패로 바 프레임 + 간격 대체(`Composition.lua:676–683` 당시 줄) — **어느 검사가 실패하는지 미검증**.
  - 기록 불일치: R390 처리 줄은 「devil2 **qhd** 액션바 둘레」 라고 적었고, 진단 줄은 「해상도 **uhd** 3840x2160」 이며 비교값도 uhd 상자다. A1 산출에는 `whole_qhd_devil2.png` 가 있다(Step 88 확인). → 실제 해상도와 A1 이 본 해상도가 같은지 **감사 필요**.
- **해결 시도**: Step 85(게이트 제거), 이어 Step 86(한 장).
- **Codex 가 검사할 곳**: `Composition.lua` 의 Onyx 검출(`onyxNormal` 판정)이 게임에서 왜 실패하는지 · 사용자 스크린샷 기준 재확인.

### 3.16 Musca Auras 직업 팩 비활성 (R391–R393)

- **지시**: R391("무스카? 위크 오라 그새끼는 왜 내가 세팅하지도 않은게 저렇게 가운데 떠있냐") · R392("그냥 지워도 다시 깔라고 시킬수 있냐? 일단 무스카는 비활성만 시켜") · R393("게임 껐다").
- **작업 방법**: 원인 = Musca 자체 첫 접속 환영 창이 직업 HUD 팩 제공(`WeakAuras/WeakAuras.lua:663–693`) → 주술사 팩 오라 89개(uid mcShamV2…) 설치(저장값 `classPackOffered.SHAMAN`). 우리 `Defaults/WeakAuras.lua` 는 소리 끔만. 게임 종료 확인 뒤 캐릭터 `AddOns.txt` 백업 후 Musca 계열 6 폴더 disabled (R391–R393).
- **문제점**: 팩 삭제·재발 방지는 보류. 지워도 `/wa welcome`·옵션 Packs 에서 다시 설치 가능(`WeakAuras.lua:432,700–717`, R392 답).
- **미검증·남은 위험**: 이 비활성은 그 캐릭터만이다. 다른 캐릭터·새 설치 사용자는 같은 팩 제공을 받는다(Claude 판단).
- **Codex 가 검사할 곳**: 모음집 기본값에서 환영 창·팩 제공을 끌 수 있는 저장 키가 있는지(`Collection/AddOns/WeakAuras/WeakAuras.lua:663–717`) — 결정은 사용자(7장).

### 3.17 Step 85 — 바 둘레 양옆 조각 항상 표시

- **지시**: R394 · R395("아니 시발 모든 테마들이 다 똑같은 문제라는데 왜 그것만하겠다는건데?").
- **작업 방법**: 작업 A(새 A)가 ±1 px 기본 상자 게이트를 없앰 — `above_surround`/`join` 조각을 장식이 그려질 때 항상 그림 · 고아가 된 `defaultSurround`, `OrnamentsData.lua` 의 `surround` 표와 생성기 출력 제거 · 새 시험 `side_pieces_drawn_without_onyx_moved_or_hidden_bars`(Onyx 실패 +3 px, 바 이동, 바 숨김, 전 테마×해상도). HEAD 코드에 새 시험을 돌리면 `problems=36` 으로 게임 증상 재현(`handoffs/step85/work_log.md:59`). 커밋 `7f250fbe`, 검수 중대 0 중간 0 경미 5, 설치(stage `3db1d2bf`, 백업 `7deac060`) (Step 85 이력).
- **문제점**: R395 — master 의 보고가 「devil2 만」 으로 읽혀 사용자가 화냄. 실제로는 공통 코드라 13종 전부에 적용(R395 답).
- **미검증·남은 위험**: 게임의 둘레 측정은 여전히 3 px 큼 · 바가 없을 때 위 프레임의 strata 는 이전 값 유지(`work_log.md:69–70`) · 경미 5건(그리는 순서 주석, 바 숨김 때 위 조각 남음, 생성기 docstring, 시험 현실성, 조각이 링이 아니라 화면 끝에 붙음) · devil2 `end_right` 층 이름 `below_surround_and_buttons` 를 코드가 모름(지도 밖·원래 있던 것).
- **Codex 가 검사할 곳**: 이 경로는 통짜 그림이 맞지 않을 때의 폴백이다 — `parts.py` 의 해당 시험 · devil2 `end_right` 층 이름.

### 3.18 Step 86 — 하단 HUD 전체 한 장

- **지시**: R396("…왜 테마마다 모두 도미노스 양측 어깨가 저따위로 들쭉날쭉 다 다르냐? 이따위로 할거면 쪼개서 배치하지 말고 하나를 그냥 배치하는방향으로 하는게 맞지 않냐?") · R397(GO, 규격 필수).
- **작업 방법**: 같은 A 가 통짜 그림을 하단 HUD 전체(띠·덱·창 배경·둘레 링·양 어깨·이음·모든 장식·나사·문장)로 넓힘 — 오늘 그림을 설계 위치(Onyx 이상 위치)에 조립 · 통짜가 맞으면 Lua 는 통짜 조각만 그림(실시간 둘레·장식·문장·나사 없음) · `hud_whole_art.py` 재작성(design/build/check + spec 게이트·sheets·export·ingest) · 442 조각 재생성 · 검수 뒤 ingest 는 모든 게이트 통과 때만 쓰고 링 띠 불투명 검사 추가. 커밋 `9e0859a0`, 설치(stage `4633c2a0`, 백업 `16d4c177`) (Step 86 이력, `handoffs/step86/work_log.md`).
- **문제점**:
  - 검수 중간 1(범위): 한 장으로 합쳐도 alliance 외 12종 그림 자체의 불연속은 남음 — GO 전 고지했다고 기록(Step 86 이력 :6).
  - **계획과 구현 차이**: 세부계획 Step 86 행은 "Dominos bars 1–3 pinned to the design box so the buttons sit in the painted ring" 라고 적었고, 대장 R396 처리 줄도 「Dominos 고정」 이다. 그러나 work_log 결정은 "Dominos are not moved by Composition … A user-moved bar keeps the ring at the design box (no re-pin). Active re-pinning of Dominos frames left as a decision." (`handoffs/step86/work_log.md:73`). 즉 실제로는 프리셋 공식이 버튼을 설계 상자에 놓는다는 전제에 기대고 능동 고정은 하지 않았다.
  - 통짜가 적용되면 Dominos 가 없거나 바가 숨겨져도 링이 그려진다(:74). 링과 위 조각이 이제 버튼 아래 BACKGROUND 에 그려진다(:75).
  - 문장(crest)이 devil·devil2 를 뺀 테마에서 대화창 3 안에 있음(spec 게이트 예외) → R398 로 설계 그대로.
  - alliance 는 링과 바 개구부 사이가 1 px(fhd/qhd)·2 px(uhd) 투명(:112–114) → Step 87 brief 규칙 4 → ③-1 에서도 메울 대상.
- **미검증·남은 위험**: 게임 클라이언트에서 돌려 보지 않음(:76). 사용자의 Step 86 게임 확인 결과는 R398·R405 외에 기록 **근거 미발견**. Step 84 에서 게임 측정이 3 px 달랐던 점과 「바를 고정하지 않음」 이 겹치면 링과 버튼이 어긋날 수 있다(Claude 판단, **미검증**). sheets 52장은 작업 A 가 직접 보지 않았다(:76).
- **Codex 가 검사할 곳**: `Composition.lua` GetPartsPlan 끝(통짜 판정)·PaintSurround(통짜일 때 측정 안 함) · `!DevilForever_Core/Presets/uhd.lua` 의 DominosDB 조각(바 1–3 `x = 445/1429/2413 / effective + shiftX`, work_log :14) · 사용자 스크린샷으로 링 안쪽과 버튼 정렬 · `--check` 의 ROUNDING=1 허용이 숨기는 차이가 없는지(:50–:51).

### 3.19 Step 87 — alliance Codex gpt-6.3-astra 재작화 v1–v4 (칼 변경 거절, R405)

- **지시**: R397(alliance 는 Codex astra 6.3 에 검토·수정, 지켜야 할 규격과 불연속·단차 제거를 전할 것) · R398 · R399("저 칼이 어느 샘플링 이미지에서 온건지, 어떤의미의 검인지 설명추가해서 수정해오라고해") · R400("아니 니가 코덱스에 그 내용을 제공하고 이미지를 재작성해오라고 시키라고 미친새끼야") · R401("샬라메인이 좌측에 배치한 반쪽에 저런 연결부가 있더냐고 물어봐라.") · R402("그 부분은 샘플이미지를 그대로 짤라서 갖다 쓰라고.....") · **R405("칼 이미지는 기존이 맞아. 칼 이미지 말고 다른곳들만 자연스럽게 이어지는 하나의 덩어리로 만들라고 하는 것까지 핸드오버에 넣어")**.
- **작업 방법**: brief `Claude/results/handoffs/step87/brief.md` (규칙 1–6: 정확한 캔버스, 개구부 바이트 불변, 링 띠 불투명 유지, 1/2 px 틈 메우기, 규격 유지, 한 재질·한 빛) · 입력 `alliance-input/`(Step 86 `--export`) · Codex 기록은 `step87/Codex/plans/`·`step87/Codex/results/handoffs/alliance/` · Claude 수납 게이트(시험 루트 `rf27/work/step87/test-root`…`test-root4`) · 전후 비교 PNG `rf27/work/step87/`.

| 판 | 내용 | 결과 |
|---|---|---|
| v1 | 아래 레일 금속·금선 정리, 1/2 px 틈 닫기 | Codex 검사·Claude 수납 게이트 PASS, 비교 5장 전송 → 그 뒤 칼 관련 지시(R399) |
| v2 | R400: Claude 가 샬라메인 정보(샬라토르+엘레메인, 바리안→안두인)와 반쪽 규칙(오른쪽 = 아래 반쪽·R318, 왼쪽 = 위 반쪽 뒤집기·R360)을 주고 칼을 다시 그림 | PASS |
| v3 | R401: 왼쪽 반쪽 연결부는 실제 샬라메인에 없음, Codex 가 잘못 덧그림(uhd x337–381 y141–173) → 지움 | PASS |
| v4 | R402: 양쪽 칼 모두 `sword-refs/shalamayne-whole-upper-lower.png` 에서 그대로 잘라 씀(왼 = 위 반쪽 x265–682 y218–285 좌우 뒤집기, 오른 = 아래 반쪽 y313–418 위아래 뒤집기, uhd 100%·qhd 218/417·fhd 47/417). 앞판 오른쪽 칼도 손그림이었음 | PASS(`test-root4`) |
| 판정 | **R405: 칼 이미지는 지금 설치본(Step 87 이전, R362·R363 의 칼)이 맞다** → v1–v4 어느 것도 채택 안 함, 설치 안 함 | — |

- **문제점**:
  - R399 를 「Codex 에 설명을 써 오라고 전달」 로 오독 → R400 정정.
  - v1 이후 일이 칼로 쏠렸다. 사용자가 R397 에서 맡긴 핵심(불연속·단차 제거)이 아니라, R399–R402 의 칼 질문에 답하느라 Codex 가 칼을 세 번 다시 그리고 잘라 붙였다. 결과적으로 칼은 지금 설치본이 맞았고(R405), 칼 밖의 한 덩어리 작업은 남았다(③-1).
  - v1–v3 의 칼은 샘플을 본뜬 손그림이었다(v4 NOTES :15, 대장 R402 처리 줄 "앞판 오른쪽 칼도 손그림이었음").
  - **참고 이미지 경로 문제 (Step 88 발견)**: 대장 R399 줄은 참고 폴더를 `References/claude-appearance/81-weapon-refs/ shalamayne-1..4` 로 적었다. 그러나 같은 폴더의 `SOURCE.md` 는 "이 폴더의 doomhammer-1..4, shalamayne-1..4 파일은 이미지가 아니다 — 사이트가 HTTP 403 과 HTML 차단 페이지(각 579617 바이트)를 돌려줬다. 이미지로 쓰지 말 것." 이라고 적었고, 이번에 `file` 로 확인하니 실제로 HTML 문서다(Step 88 확인). v1–v3 때 Codex 에 무엇을 넘겼는지는 `step87/Codex/` 기록으로 **감사 필요**.
  - v4 NOTES 에 남은 것: UHD 레일 어두운 점 2개 (14,211)·(19,210) · 게임 시험 없음(`alliance-output/NOTES.md:9`).
- **재사용 조건**: v1 의 칼 밖 수리(아래 레일 금속·금선 정리, 1/2 px 틈 닫기)는 ③-1 에서 참고하거나 가져다 써도 되지만, **지금 설치본의 칼 픽셀을 하나도 바꾸지 않을 때만**이다(R405). `alliance-output/` 은 지금 v4 로 덮여 있어 v1 출력 원본은 그 폴더에 없다 — v1 기록은 Codex `iter_1/work_log.md`·`iter_2/repaint.py` 와 비교 PNG(`rf27/work/step87/alliance-before-after-*.png`)에서 찾는다(**v1 PNG 원본 위치 근거 미발견**).
- **Codex 가 검사할 곳**: Codex 자체 기록 `step87/Codex/results/handoffs/alliance/iter_1·iter_2/work_log.md`, `iter_2/audit_log.md`, `iter_2/repaint.py` · v1–v3 에 쓴 참고 이미지.

### 3.20 설치 이력 (Phase 27 전체)

모든 설치는 `Collection/tools/install_local.ps1` 로, 백업 먼저였다. 게임 폴더 쓰기는 패키지 폴더만이다(`!BugGrabber`·`BugSack` 등은 남김 — Step 52 이력 :25).

| 때 | 커밋 | stage | 백업 | 근거 |
|---|---|---|---|---|
| Step 52 | `c34716a3` | `claude-p27-stage-255f4725` | `claude-p27-backup-5b85dff4` | Step 52 이력 |
| Step 58 1·2·4회차 | `a2531127`·`5389bbf9`·`87e617fd` | `679e45f3`·`16cc495f`·`02eb8f3e` | `767a1dcc`·`a48b4467`·`65cdb3bf` | Step 58 이력 :29 |
| Step 59 | `e96261cb` | `6fe26361` | `77d4a273` | Step 59 이력 :32 |
| Step 60 | `e4b74671` | `125df0c0` | `98788f31` | Step 60 이력 |
| Step 61 | `2f2513c1` | `968fed33` | `608d134c` | Step 61 이력 |
| Step 62 | `adf8004a` | `2f30c961` | `bbd878f0` | Step 62 이력 |
| Step 63 | `7c64e649` | `4d8f225a` | `22f11ec7` | Step 63 이력 |
| Step 64–68 | `d3a8f50b` | `9dcf9f2d` | `fd219cb7` | Step 64 이력 |
| Step 64 Musca + 69 | `77b4e898` | `cbfab55b` | `fe55b18b` | Step 69 이력 :32 |
| Step 74 (Devil 6.1, 우리 것 이름 바꿔 보관) → R253 복원 | — | — | `claude-p27-devil61-backup-b3cc320e` | Step 74 이력 · R253 |
| Step 72 | `30060196` | **근거 미발견** | `a9d11069` | 커밋 `accb33c0` 메시지 |
| Step 79 | `f865225e` | **근거 미발견** | `09c1b7aa` | 커밋 `6453fec2` 메시지 |
| R352 | `b3614454` | `08731b2c` | `46555645` | R352 |
| R363 | `5023f7fa` | `8ae62908` | `f39cab28` | R363 |
| R386 | `d3bce81f` | `af339845` | `6684ee1c` | 대장 「R386 처리」 줄 |
| Step 85 | `7f250fbe` | `3db1d2bf` | `7deac060` | 대장 「Step 85 처리」 줄 |
| Step 86 (현재) | `9e0859a0` | `4633c2a0` | `16d4c177` | 대장 「Step 86 처리」 줄 · `installation.json` |

stage·백업 폴더 이름은 모두 `D:/Projects/Project_WF/_local_only/claude-p27-{stage,backup}-<8 hex>`. 지금 `_local_only` 에 stage 18개·backup 20개가 있다(Step 88 `ls` 셈). 정리는 사용자 결정(7장).

### 3.21 곁가지 — D: 드라이브 멈춤 (R368–R370)

- R368 진단: D: = Dev Drive ReFS(Storage Spaces mirror) 정상, ReFS 로그상 claude.exe 「Open file」 535,675 ms 대기, OneDrive.exe 초당 229,467 기타 IO, OneDrive 폴더의 junction 이 D: 의 다른 프로젝트 worktree 를 가리킴 → 원인 추정(증명 안 됨). R369 사용자 결정 "원드라이브 중지" → `OneDrive.exe /shutdown`. junction 은 손대지 않음. R370 확인.
- **남은 위험**: OneDrive 가 다시 켜지면 같은 일이 날 수 있다(추정). junction 은 이 프로젝트 밖이다.

### 3.22 곁가지 — Musca Auras 스킬 (R342·R364)

- R342 로 `~/.claude/skills/skill_LKS_custom_musca-auras` (SKILL.md + 참고 파일 8개 + `wa_codec.py`)를 만들었다(R364 처리 칸). 이 프로젝트 저장소 밖(사용자 홈)이다.

---

## ③ 미완료 항목

### ③-1 (첫 일) alliance 하단 HUD — 칼 빼고 자연스럽게 이어지는 한 덩어리 (R397·R405)

- **목표**: alliance 하단 HUD 통짜 그림에서 **칼 밖의 모든 곳** — 띠(band)·덱(deck)·Dominos 둘레 링·양 어깨의 틀 부분·레일·이음(join)·링과 바 개구부 사이 틈(1 px fhd/qhd · 2 px uhd, `handoffs/step86/work_log.md:112–114`) — 을 단절·단차 없이 자연스럽게 이어지는 한 덩어리로 만든다. 한 재질·한 빛 방향(brief 규칙 6).
- **칼**: 지금 설치본(커밋 `9e0859a0`, Step 87 이전)의 칼 픽셀을 **그대로** 둔다(R405 "칼 이미지는 기존이 맞아"). 칼을 다시 그리거나 다시 자르지 않는다. Step 87 v1–v4 의 칼은 쓰지 않는다.
- **규격 (그대로 지킴)**: 출력 크기 = 입력 캔버스(fhd 1920×338 · qhd 2560×392 · uhd 3840×536) · 대화창 1–3·미니맵·바 1–3 버튼 개구부 픽셀은 입력과 바이트 동일 · 링 띠(outer→inner)에서 입력이 불투명인 픽셀은 불투명 유지 · 대화창·Dominos·미니맵 규격(R397) · 문장은 대화창 배경 그대로(R398) · UHD 먼저, QHD·FHD 는 그다음(R361) (brief 규칙 1–5 · `alliance-input/spec.json`).
- **입력**: `Claude/results/handoffs/step87/alliance-input/whole-{fhd,qhd,uhd}.png`(Step 86 `--export`, 지금 설치본과 같은 그림 — 칼 포함), `frame-*.png`(틀 부품만), `spec.json`(캔버스·개구부·링·장식 상자·금지 규칙). 칼 마스크 만드는 법은 아래 「칼 마스크」.
- **칼 마스크 (다시 그리기 전에 먼저)**:
  1. alliance 칼 그림 = 장식 TGA `Collection/AddOns/DevilForever_Appearance/Themes/alliance/Ornaments/<preset>/end_left.tga`·`end_right.tga` (uhd: 320×131, offset {0,-131} / {-320,-131} — `OrnamentsData.lua:29–30`), 그리고 칼 일부를 담았을 수 있는 `join_left.tga`·`join_right.tga` (uhd: 97×131, offset {320,-131} / {-417,-131}, layer `join` — `OrnamentsData.lua:35–36`). fhd·qhd 는 같은 파일의 해당 해상도 줄.
  2. 이 TGA 들의 alpha 를 `spec.json` 의 장식 상자(설계 위치)에 놓아 해상도마다 칼 마스크를 만든다.
  3. 그 상자들에는 칼 말고 어깨 그림도 들어 있을 수 있다. 그래서 마스크를 지금 그림 위에 겹친 PNG(overlay)로 사용자에게 먼저 보여 확인받는다. **사용자가 마스크를 확인하기 전에는 마스크 안 픽셀을 하나도 바꾸지 않는다.**
  4. 확인된 마스크 안의 픽셀은 지금 통짜 그림(`alliance-input/whole-<preset>.png`)과 다시 그린 그림이 같아야 한다 — ingest 게이트와 별도로 이 픽셀 동일 검사를 필수 게이트로 둔다.
- **재사용**: Step 87 v1 의 칼 밖 수리(레일·금선·틈)는 칼 픽셀을 안 건드리는 조건에서만 다시 써도 된다(3.19).
- **완료 판정 제안**: ① `--ingest alliance <출력 폴더> --root <새 시험 폴더>` 의 크기·개구부·링 띠 게이트 PASS ② 확인된 칼 마스크 안 픽셀 동일(위 4 — ingest 게이트는 칼을 보지 않음) ③ 1:1·4배 확대로 이음매·단차를 눈으로 대조(R304·R346) ④ 사용자 채택 뒤에만 `--ship` → 커밋 → stage → 설치(4장). 그 뒤 `--build` 는 돌리지 않는다, `--check` 는 alliance 에서 일부 실패가 예상된다(4.4).
- **도구 과제 (아직 안 함)**: `hud_whole_art.py` 가 ingest 한 테마를 다룰 수 있게 바꾸는 일 — 예: `--build` 가 ingest 한 테마를 건너뜀, `--check` 가 그 테마는 출하된 통짜 그림을 기준으로 비교. Codex 가 설계하고 검수받는다(4.4).

### ③-2 그 밖

1. **Step 54 v0.1.5 릴리스** — 다시 빌드(두 번 같은 sha256), `catalog.py`, 태그 `v0.1.5`, ZIP 하나, 다시 받아 대조(세부계획 Step 54). FUF 코드 경로 제거(R364)와 `ReleaseCatalog.json` 의 Hekili 제거(Step 64 경미)가 먼저다. 설치기 재빌드(Step 56 이력 :23).
2. **Step 57 Phase 27 닫기** — Result(md+json), 대장 상태, 계획 이력, push, main 병합(허락 뒤). 세부계획 Step 57 행은 인계 파일 이름을 `HANDOVER_v0.1.1.md` 로 적었으나 이 인계는 Step 88 행대로 `HANDOVER_v0.1.5.md` 다 — 이름 정리 필요.
3. **세부계획 상태 칸** — Step 81(🔄)·Step 87(🔄 → R405 로 칼 변경 거절, ③-1 로 넘김)·Step 77(제출 대기)·Step 72(🔄 표기 남음) 실제 상태와 맞추기.
4. **Step 81·82·83·84·77·78·80·87 스텝 이력 파일 없음** — 기록 규칙상 미완(근거 = 이 문서 ② 표). 대장·work_log 에서 다시 만들 수 있다.
5. **R353 aux 버튼 겹침** — 권고안 A(Dominos 소유 프레임을 기본값일 때만 SetPoint) 보류.
6. **Musca 직업 팩** — 삭제·재발 방지(사용자 결정).
7. **재현성** — `build_wrap.py` 가 저장소 밖(`stage_build.py` 는 Step 88 에서 `Claude/results/handoffs/step88/` 로 들어옴 — `Collection/tools/` 로 옮길지는 결정) · R365 출하 alliance 둘레의 생성 스크립트가 git 밖(rf27 `work/`).
8. **rf27 작업 트리 238개 변경** — troll(R340 으로 안 씀)·alliance 기록. 커밋·폐기 결정.
9. **추적 안 된 파일** — `81-weapon-refs/*-1..4`(HTML 차단 페이지) 와 `alliance-r347` 스냅샷 2장.

---

## 4. 운영 방법 (D)

### 4.1 빌드·스테이징

1. 작업 가지에서 `Collection/` 에 커밋 안 된 변경이 없어야 한다(스테이징 도우미가 거절 — `Claude/results/handoffs/step88/stage_build.py:43–45`).
2. 스테이징 = Git Bash 에서 `python -B -X utf8 Claude/results/handoffs/step88/stage_build.py`(파일 docstring 의 사용법) — 이 도우미(3.2)가 `build.install_selection → install_sources → check_sources → plan_entries` 로 파일을 고르고 `D:/Projects/Project_WF/_local_only/claude-p27-stage-<8 hex>/AddOns` 로 복사, 파일마다 크기·sha256 대조, `receipt.json`(schema `devil-forever-local-staging/1`) 작성. 이 도우미는 프로세스 안에서 `os.devnull = "/dev/null"` 로 바꾼다 — `patches.py:140` 이 `os.devnull`(Windows 에선 `nul`)을 Git 의 `diff` 에 넘기면 "diff: nul: No such file or directory" 로 실패하기 때문이다(`handoffs/step85/work_log.md:64`).
3. 같은 이유로 `build.py --dry-run` 도 래퍼(`_local_only/rf27/work/step85/build_wrap.py`, `os.devnull` 만 바꿈 · 저장소 밖)로 돌렸다(`handoffs/step85/work_log.md:65`). 작업 서브들의 게이트 명령은 Git Bash 에서 저장소 루트 기준으로 돌렸다(`handoffs/step85/work_log.md:56`).
4. 빌드 전제: `Collection/upstream` 추출(`extract.py`) · GNU diff/patch (`Claude/docs/HANDOVER_v0.1.0.md` 「갱신 — 2026-11-20」).

### 4.2 게임 폴더 설치

게임을 끈 상태에서(PowerShell 7 또는 5.1):

```
pwsh -NoProfile -File Collection/tools/install_local.ps1 -StagedAddOns D:\Projects\Project_WF\_local_only\claude-p27-stage-<8 hex>\AddOns -BackupRoot D:\Projects\Project_WF\_local_only\claude-p27-backup-<새 8 hex>
```

- `-DryRun` = 쓰지 않고 계획만 · `-AllowRunningGame` = 게임 실행 중 거절만 건너뜀(쓰지 않는 것이 기본) (`install_local.ps1:36,37` · 사용법 줄 :26).
- 백업 이름은 `claude-p27-backup-<8 hex>` 이어야 한다(`install_local.ps1:131` — 어기면 rc=1, Step 69 이력 :32 사례).
- 설치 뒤 `<백업>/installation.json` 을 확인하고, 바뀐 대표 파일 해시가 stage 와 같은지 본다(R386·Step 85 처리 줄에서 쓴 방법).
- 되돌리기 = 백업의 `AddOns`·`WTF` 를 다시 복사(마스터 플랜 :605).

### 4.3 통짜 그림 넣기 (③-1 결과)

```
python -I Collection/tools/hud_whole_art.py --ingest alliance <whole-<preset>.png 가 든 폴더> [--root OUT | --ship]
```

`--root` 기본값 = `work/whole-r383/test-root`(저장소 기준 상대 경로), `--ship` = `Collection/AddOns/DevilForever_Appearance` 에 직접 씀. 크기·개구부 불변·링 띠 불투명 게이트가 전부 통과한 해상도만 쓴다(`Collection/tools/hud_whole_art.py:35–40`). 사용자 채택 전에는 `--root` 로만.

### 4.4 게이트 (작업 가지 루트, Git Bash)

| 명령 | 지금 기대 판정 | 근거 |
|---|---|---|
| `python -I Collection/tests/composition/parts.py` | `cases=23 passed=23 failed=0` (Step 86 뒤) | `handoffs/step86/work_log.md:54` |
| `python -I Collection/tests/composition/run.py` | `cases=9 passed=9 failed=0` | 같은 :55 |
| `python -I Collection/tools/luacheck.py Collection/AddOns/DevilForever_Appearance` | `checked=9 failed=0` | 같은 :56 |
| `python -I Collection/tools/hud_whole_art.py --check` | `whole checks=39 failed=0 spec checks=39 failed=0` (다시 그린 통짜를 ingest 하기 전 기준 — 뒤는 아래 주의) | 같은 :57·:108 |
| `python -I Collection/tools/ornaments_data.py --check` | `differing=4 stray joins=0` (alliance qhd/uhd join TGA 4개 — 원래 있던 차이로 분류) | 같은 :58 |
| `build.py --dry-run` (래퍼) | `dry-run folders=30 files=4244` | 같은 :59 |

**다시 그린 통짜를 넣은 뒤의 주의 (아직 도구가 대응하지 않음)**: `build()` 는 테마마다 새 `design()` 렌더(지금 부품 조립)를 잘라 쓰고(`Collection/tools/hud_whole_art.py:427–439`), `check()` 는 렌더가 `design()` 과 `ROUNDING` 안에서 같아야 하고 조각 재결합도 `design()` 그림과 비교한다(:450–473). 그래서 다시 그린 alliance 를 `--ingest … --ship` 으로 넣으면:
- `--build` 를 돌리면 안 된다 — 모든 테마를 부품에서 다시 만들어 다시 그린 그림을 지금 그림으로 덮어쓴다.
- `--check` 는 alliance 의 렌더 같음·조각 재결합 항목이 설계상 FAIL 한다. spec 게이트는 `design()` 그림을 보므로(`spec_gate` :302–308) 다시 그린 그림의 규격을 확인해 주지 않는다 — 다시 그린 그림의 규격 확인은 ingest 게이트(크기·개구부·링 띠·스테이징 재결합)와 칼 마스크 검사가 맡는다. 다른 12종은 지금처럼 PASS 해야 한다.
- 도구 변경(ingest 한 테마는 build 에서 빼고, check 는 출하 통짜 그림 기준)은 Codex 가 설계·검수받을 과제다. 아직 하지 않았다.

다른 코드를 고치면 그 영역 시험(layoutv2·firststart·core·chatsetup·statusstrip·pitbull4runtime·detailslayout 등 — 각 Step 이력 「게이트」 줄)도 돌린다. `ornaments_data.py` 는 쓰기 모드로 돌리지 않는다 — 그림 TGA 를 덮어쓴다(`handoffs/step85/work_log.md:39`).

### 4.5 게임 화면 확인

- PrintWindow 식 창 캡처는 UI 층을 놓친다(R389). 사용자 스크린샷(게임 폴더 `_forever_/Screenshots`)을 판독 서브로 읽는 것이 기록상 맞은 방법이다.
- 컴퓨터 사용으로 게임을 조작하는 경로는 Step 53·84 에서 성공하지 못했다(3.3·3.15).
- 게임 플레이는 하지 않는다(R154). 로그인 암호 입력도 하지 않는다(마스터 플랜 :613).

---

## 5. 늘 지킬 제약 (E)

| 제약 | 근거 |
|---|---|
| 게임 플레이 없음(전투·이동·파티 구성). 애드온 설정·시험 모드·`/reload` 는 됨 | R154 · 마스터 플랜 :613 |
| Hekili 코드·패치·기본값 손대지 않음, 설치 묶음에서 뺌 | R153 · R208 · Step 64 |
| troll 테마 제외 | R340 |
| 강제 push·이력 수정 없음 | 마스터 플랜 :582·:606 |
| `v0.1.4` 태그·릴리스 고치지 않음 | 마스터 플랜 :608 |
| 내려받은 EXE 실행 금지(Devil 설치기 포함) | Step 74 이력 :7 · `Claude/docs/HANDOVER_v0.1.0.md:92` |
| 다운로드는 사용자 직접 승인 | R232 · `HANDOVER_v0.1.0.md:94` |
| main 병합은 사용자 허락 뒤 | R351 |
| 그림은 사용자가 받아들인 뒤에만 설치 | 마스터 플랜 :627 · 세부계획 Step 87 |
| 설치는 게임을 끈 상태 + 백업 먼저 | 마스터 플랜 :605 · `install_local.ps1:58` |
| devil 기존 그림은 그대로, devil2 망치는 건드리지 않음 — 따로 결정하지 않는 한 덮지 않음 | R278 · R359 |
| alliance 칼은 지금 설치본 그대로 | R405 |
| Details·위협 미터 위치 그대로, 그림 위에 얹힘 | R394 |
| 모든 테마는 대화창·Dominos·미니맵 규격 필수 | R397 |
| 문장은 대화창 배경 | R398 |
| UHD 가 주, QHD·FHD 는 덤 | R361 |
| 사용자가 이미 정한 것을 다시 묻지 않음(R349 사례) | R351 |
| 숫자 게이트만으로 「처리됨」 이라 하지 않음 — 눈으로 나란히 대조한 뒤에만 보임 | R345 · R346 · R304 |
| 원화 = `References/codex-appearance/29-theme-decoration/faction-pilot/inputs/alliance/alliance-whole.png` (출하 렌더가 아님) | R378 |
| 무기는 다시 그리지 않음 | R285 · R286 · R402 · R405 |
| 사용자 결정 R394–R405 (① 표) | 대장 |

---

## ④ 다음 작업자 주의점

- 이 일의 사용자는 지시를 글자 그대로 따르기를 원한다. Phase 27 에서 가장 많이 화를 낸 원인은 **오독**과 **확인 없이 보여 준 결과**였다(6장 표).
- 사용자 말에서 대상이 애매하면(어느 테마·어느 쪽·어느 무기) 직전 대화의 대상을 이어받는 것이 기본이다 — R357(얼라 칼 이야기 중 「반대편」)·R323/R324(언데드 이야기 중 「데빌의 어깨」)에서 Claude 는 다른 대상으로 읽었다.
- 「높여」 가 배율일 수 있다(R296→R298). 「반반」 은 손잡이 중심선 기준 위/아래(R288).
- 질문에 답하느라 맡은 본 일을 놓치지 않는다 — Step 87 은 칼 질문(R399–R402)에 끌려가 본 일(불연속·단차 제거)이 남았다(3.19).
- 사용자에게 보이는 결과는 검수(구조 게이트 + 1:1 눈 대조)를 거친 것만 보낸다(R304·R346).
- 게임 상태 판단은 사용자 스크린샷 기준(R389).
- 게임 폴더에서 우리 것이 아닌 폴더(`!BugGrabber`·`BugSack`, `AddOns.BeforeDevilForever015-3434ca83`, Codex 백업 `live-015-pitbull-backup-3434ca83`)는 건드리지 않는다(마스터 플랜 :605 · Step 52 이력 :25).
- 작업 중 임시 폴더를 지우지 않는다. 정리는 끝에 한 번, 사용자 확인 뒤(stage 18·backup 20·OS temp `whole-selftest-*`·`whole-ingest-*` — `handoffs/step86/work_log.md:60,106`).
- `ornaments_data.py` 를 쓰기 모드로 돌리지 않는다(그림 TGA 덮어씀).
- 통짜 그림은 부품 그림을 바꾸면 `--build` 후 `--check` 를 다시 돌려야 한다(서명이 자리만 봄 — step82 work_log :181). 단 다시 그린 통짜를 ingest 한 뒤에는 `--build` 금지·`--check` alliance 실패 예상(4.4).

---

## 6. 반복된 문제 유형 (감사용 색인)

| 유형 | 사례 | 대장 |
|---|---|---|
| 지시 대상 오독 | 손잡이 중심 가로 자름 → 위아래 | R283 → R287 → R288 |
| | 「높여」 를 위치로 | R296 → R298 |
| | devil2 에도 반반 적용 | R284 → R305 |
| | 데빌 어깨를 devil2 로 | R323 → R324 |
| | 얼라 칼 「반대편」 을 devil2 망치로 | R357 → R358·R359 |
| | 칼 설명을 Codex 에게 쓰라고 전달 | R399 → R400 |
| | R173/R175 우선순위 | R175 → R187 |
| 본 일 대신 곁질문에 끌려감 | Step 87 칼 재작화 세 번 → 칼은 원래 것이 맞음 | R399–R402 → R405 |
| 확인 없이 보임 / 숫자만으로 완료 | 어깨 잘라 보기만 하고 검수 통과로 보냄 | R304 |
| | 숫자 게이트만으로 「처리됨」 | R345 · R346 |
| 잘못된 입력 | 출하 렌더를 원화로 넘김 | R378 |
| | 참고 폴더에 HTML 차단 페이지(이미지 아님)를 적음 | R399 줄 · `81-weapon-refs/SOURCE.md` (Step 88 발견) |
| 이미 정한 것을 다시 물음 | 올라온 상자 질문 | R349 → R350 · R351 |
| | 브리핑에서 정해진 배치·스킬 누락 | R364 |
| 승인 범위 좁게 해석 | Musca 선택 뒤 다운로드 보류 | R223 → R232 |
| 화면에 안 보인 글 | Codex 붙여 넣을 문장이 도구 호출 사이에만 있었음 | R262 |
| 사용자에게 명령을 치게 함 | `/dfp go` 안내 | Step 62 → R205 |
| 게임 확인 방식 실패 | computer use 막힘 | Step 53 |
| | PrintWindow 캡처가 UI 층 놓침 | R389 |
| 보고 범위 오해 | 「devil2 만」 으로 읽힌 보고 | R395 |
| 거절된 그림 | Codex 장식 | R263 |
| | Claude 코드 장식 | R264 |
| | alliance 80년대 줄무늬 | R314 |
| | alliance fix2 | R373 |
| | Codex 통짜 재작화 전부 | R383 · R384 |
| | Step 87 칼 v1–v4 | R405 |
| 재현 불가 산출 | 출하 alliance 둘레 24개 | R365 |
| 기록·커밋 불일치 | `d4f0219d` 메시지 「installed fix2」 vs R372·R373 | 3.14 |
| | R390 「qhd」 vs Step 84 진단 「uhd」 | 3.15 |
| | 세부계획 Step 86 「Dominos pinned」 vs work_log 「not moved」 | 3.18 |

---

## 7. 사용자 결정 대기 (F)

Step 87 v4 채택 여부는 R405 로 정해졌다(채택 안 함). 남은 것은 사용자만 정할 수 있다.

1. **③-1 결과 채택** — Codex 가 만든 alliance 칼 밖 한 덩어리 그림을 받아들일지(받으면 설치).
2. **main 병합** — 작업 가지 → main (R67 「Phase 끝마다 main」 vs R351 「merge needs permission」).
3. **v0.1.5 릴리스** — PitBull4판 하나, 언제.
4. **Phase 27 닫기** — Result·push 시점.
5. **임시·스크래치 정리** — `_local_only` stage 18·backup 20, `claude-p27-removed-*`(Hekili·Kaliel's), `claude-p27-devil61-backup-b3cc320e`, OS temp `whole-selftest-*`·`whole-ingest-*`, rf27 `work/`(`work/step87/test-root*` 포함).
6. **Musca 직업 팩** — 89개 오라 삭제 여부, 환영 창·팩 제공을 모음집 기본값으로 끌지.
7. **Dominos 재고정** — 통짜 그림일 때 바 1–3 을 설계 상자로 능동 고정할지(`handoffs/step86/work_log.md:73`).
8. **R353 aux 버튼 겹침** — 권고안 A 를 할지.
9. **Step 85 경미 5·Step 86 경미 6** — Step 85·86 이력의 「Review」 줄 목록. 특히 Step 86 중간 1(12종 그림 자체의 불연속).
10. **주시 대상 오라 규칙** — R182(소환수 크기) 유지 vs R259 적용(Step 79 이력 :26).
11. **rf27 미커밋 238개·추적 안 된 참고 파일** — 커밋·폐기.
12. **Blizzard 무기 그림 픽셀을 배포 애드온에 넣는 것** — R285 때 우려를 알렸음(R285 처리 칸). 공개 릴리스 전 다시 확인할지.

---

## 8. Codex 감사 체크리스트 (요약)

| # | 확인할 것 | 어떻게 | 관련 절 |
|---|---|---|---|
| 1 | 현재 설치본 = `9e0859a0` | `_local_only/claude-p27-backup-16d4c177/installation.json`, 게임 `Interface/AddOns/DevilForever_Appearance/Composition.lua` 해시 = stage 의 같은 파일 | 1 |
| 2 | 통짜 그림 게이트 | `hud_whole_art.py --check` 39/0 · spec 39/0 (ingest 전 기준 · ingest 뒤엔 4.4) | 3.14·3.18·4.4 |
| 3 | alliance 통짜가 거절된 fix2 부품인지 | `d4f0219d` 의 alliance Parts/Ornaments 45 파일과 R373 대조, 사용자 스크린샷 | 3.14 |
| 4 | 링과 버튼 정렬 | 사용자 스크린샷 · Presets DominosDB 공식 | 3.18 |
| 5 | Onyx 검출 실패 원인 | `Composition.lua` Onyx 판정 경로, 게임 측정 3 px | 3.15·3.17 |
| 6 | Step 84 해상도 기록 | `rf27/work/gamecheck-r388/a1/` 산출과 사용자 해상도 | 3.15 |
| 7 | ③-1 칼 보존 | 칼 마스크 overlay 사용자 확인 → ingest 게이트 + 마스크 안 픽셀 동일 | ③-1 |
| 8 | v1–v3 참고 이미지 | `step87/Codex/` 기록에 `81-weapon-refs/shalamayne-1..4`(HTML) 사용 흔적 | 3.19 |
| 9 | 패치 일치 | `patches.py verify` (래퍼 필요) | 3.9·4.1 |
| 10 | 재현성 | 스테이징 도우미·래퍼 위치, rf27 `work/` 의존 | 3.2·3.13 |
| 11 | Musca 팩 재발 | `WeakAuras.lua:663–717` | 3.16 |
| 12 | 자동 다시 적용 | `Presets.lua` `due` 처리, 경미 3건 | 3.7 |
| 13 | 릴리스 준비물 | FUF 코드 경로, `ReleaseCatalog.json` Hekili | 3.4 |
