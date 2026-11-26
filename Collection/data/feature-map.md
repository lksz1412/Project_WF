# Devil Forever 기능 트리

```text
Devil Forever
├─ 공통 설정     해상도 프리셋 · 테마 · 설정 저장과 복원
├─ 하단 조작     행동·소환수 단축바 · 미니맵 · 상태띠
├─ 대화          공개 · 그룹 · 파티 찾기
├─ 전투          유닛 · 시전 · 이름표 · 조건 알림 · 쿨다운
├─ 그룹·기록     파티 · 공격대 · 데미지와 위협
└─ 성장·퀘스트   경험치 · 평판 · 목표 추적
```

**해상도 프리셋** · [FHD 1920×1080](../AddOns/!DevilForever_Core/Presets/fhd.lua) · [QHD 2560×1440](../AddOns/!DevilForever_Core/Presets/qhd.lua) · [4K 3840×2160](../AddOns/!DevilForever_Core/Presets/uhd.lua)

**테마** · [진영 2종·종족 10종·데빌 1종](../../References/codex-appearance/24/racial-appearance/index.md) · [기능 좌표표](../../References/codex-appearance/24/feature-positions.json)

## 공통 설정

| 기능 | 담당 | 적용 경로 |
|---|---|---|
| 해상도와 초기 배치 | `!DevilForever_Core` | 최초 사용 시 화면에 맞는 프리셋 선택. `/dfp status`에서 활성 프리셋 확인. `/dfp preset <이름>`으로 배치 복원 예약 |
| 테마와 공통 패널 | `DevilForever_Appearance` | `/dfp theme <번호>`. 기본값은 `0` 데빌이며 단축바와 하단 채팅·미니맵 외곽에 선택한 그림 적용 |
| 설정 관리 | `!DevilForever_Core` · `ProfileManager` | Core의 등록 범위는 `/dfp save`·`restore`. 키와 게임 설정은 ProfileManager 경로를 호출하는 `/dfp keys`·`/dfp game` |

## 하단 조작

| 기능 | 담당 | 적용 경로 |
|---|---|---|
| 행동 단축바·태세·토템·메뉴·가방·대기열 | `Dominos` · `Dominos_Config` | 프리셋의 직업별 초기 배치. 슬롯과 키 할당은 Dominos와 게임 키 설정 |
| 단축바 및 소환수 버튼 테두리 | `Masque` · `Masque_Onyx` · `Masque_Dominos` · `DevilForever_Skin_Dominos` | Onyx 기본 외곽과 테마별 소환수 테두리. 소환수 스킨은 해당 기술 버튼 표시와 연동 |
| 미니맵 | `SexyMap` | 사각 미니맵 초기 기본값과 해상도별 크기 192 / 224 / 304px. 기존 미니맵 프로필은 SexyMap에서 설정 |
| 골드·가방·내구도·시계·지연·초당 프레임 | `DevilForever_StatusStrip` · `DevilForever_Skin_StatusStrip` | 프리셋 하단 띠와 테마. 표시 항목은 `/dfstatus` |
| 테마 선택 | `DevilForever_Skin_StatusStrip` · `DevilForever_Core` | 상태띠 오른쪽 화살표로 13종을 순환한다. `/dfp theme`의 번호, 현재 테마와 저장을 공유한다. |

## 대화

| 기능 | 담당 | 적용 경로 |
|---|---|---|
| 수신·송신·한글 입력 | `Chattynator` | 게임 채널을 그대로 쓰고 입력은 게임 기본 입력창. Chattynator 를 끄면 게임 기본 채팅 |
| 공개·그룹·파티 찾기 초기 세 창 | `DevilForever_ChatSetup` · `Chattynator` | Chattynator 설정이 처음 그대로인 프로필에 한 번: 1번 공개 대화·채널 1–3·시스템, 2번 귓속말·길드·파티·공격대, 3번 파티 찾기 채널(나중에 들어가도 3번으로). [해상도별 실제 창 좌표](../AddOns/DevilForever_ChatSetup/ChatLayout.lua). 사용자가 움직이지 않은 창은 프리셋·화면 배율을 따라간다. 이미 설정해 쓰던 Chattynator 프로필과 사용자가 바꾼 창은 유지. Chattynator 를 끄면 게임 기본 채팅으로 공개·그룹·시스템 세 창 |
| 채팅 배경·글꼴·문양 | `Chattynator` 「Devil Forever」 스킨 · `DevilForever_Appearance` | 선택 테마 색의 탭 글자·입력창 테두리, 투명한 본문, 단추와 탭은 마우스를 올릴 때만. 글꼴 크기는 공통 프리셋. Chattynator 를 끄면 `DevilForever_Skin_NativeChat` |

## 전투

| 기능 | 담당 | 적용 경로 |
|---|---|---|
| 플레이어·대상·소환수·주시·파티 유닛 | `PitBull4` 초기 시험판 | Core 초기 프리셋. 아군 우측·적군 좌측 배치. 오라: 플레이어·아군 대상은 강화 효과가 프레임 바로 위(내 것 큼) · 그 위 약화 효과(모두 큼), 적 대상은 약화 효과가 바로 위(내 것 큼) · 그 위 강화 효과(모두 큼), 주시 대상은 같은 순서를 소환수 크기 하나로(R182) — 위 블록은 아래 블록이 실제로 쓴 줄 위(전투 중은 게임이 두 칸을 이어 붙임 · 게임 확인 전, 확인표 §20) · 파티는 프레임 아래 나란히. 게임 기본 강화·약화 효과 창(오른쪽 위) 숨김 · 무기 강화는 플레이어 프레임 강화 효과 맨 앞 줄(포에버의 `C_Item.GetWeaponEnchantInfo` · 전투 중에도 그 줄 — 게임 확인 전, 확인표 §20). 해제 가능한 약화 효과 테두리(플레이어·대상·파티, 종류 색 — 기본 강조 필터에서는 게임 클라이언트의 「내가 해제할 수 있는 약화 효과」 칸이 그림(전투 밖에 만들고 설정), 전투 중 동작은 게임 확인 전(`codex-briefs/phase27-game-check.md` §18). 강조 필터를 기본값과 다르게 바꾸면 PitBull4 가 읽은 약화 효과로 그려 전투 밖에서만). 오라 필터와 세부 설정은 PitBull4 |
| 유닛 프레임 대체판 | `ForeverUnitFrames` · `DevilForever_FUFDefaults` · `DevilForever_Castbars` | 해당 해상도의 별도 비교 프로필에서 `/dffuf layout fhd`, `qhd`, `uhd` 중 하나로 좌표를 적용한다. 최종 판은 [같은 접속의 실제 비교](../../References/codex-verify/one-session-review.md) 뒤 결정 |
| 플레이어·대상·주시·소환수 시전 | `Quartz` | Core 초기 프리셋의 위치와 크기. 시전 동작 옵션은 Quartz |
| 이름표·이름표 시전 | 게임 기본 이름표 · `DevilForever_Skin_Nameplates` | [해상도별 이름표 크기](../AddOns/DevilForever_Skin_Nameplates/NameplateProfiles.lua). 실제 쓰기 가능한 이름표 요소에 적용 |
| 조건 알림(발동 효과·중첩·버프 남은 시간 — EventAlert 처럼 조건이 맞으면 알림) | Musca Auras 1.22.0(`WeakAuras` · `WeakAurasOptions` · `WeakAurasTemplates` · `WeakAurasModelPaths` · `WeakAurasArchive`, 포에버용 WeakAuras 포트) — 직업 행동 추천(Hekili)은 Phase 27 에서 뺐다(R223) | 오라·직업 HUD 는 Musca Auras(`/wa`). 처음 설치 때 오라 소리 끔: [Core 기본값](../AddOns/!DevilForever_Core/Defaults/WeakAuras.lua)(`/wa mute` 로 켬). 예전 근거 기록: [hekili-current.md](hekili-current.md) |
| 기본 쿨다운 관리자 | 게임 기본 Cooldown Manager | [네 표시 구역의 해상도별 목표 좌표](../../References/codex-appearance/8/report.md). 게임의 편집 모드에서 실제 프레임과 좌표 확인 |

## 그룹·기록

| 기능 | 담당 | 적용 경로 |
|---|---|---|
| 파티와 공격대 | `Grid2` · `Grid2Options` · `Grid2LDB`(파티·공격대, 오른쪽 적 대상 프레임 바로 위) 와 유닛 프레임 파티(`PitBull4` 파티 그룹 — 왼쪽 위 세로, 공격대에서는 내 소그룹, 또는 FUF 파티)가 함께. 유닛 프레임 파티 켜기/끄기는 `/dfp party on`·`/dfp party off`(접속 때 되돌리지 않음) | Core 초기 프리셋. Grid2 틀은 Modern 자동(고르기 창 없음). Grid2 세부 지표는 Grid2 프로필 |
| 데미지와 위협 | `Details` · `Details_TinyThreat` · `DevilForever_DetailsLayout` | 창 1 하나뿐인 프로필은 첫 접속 때 창 2(Tiny Threat, 창 1 스킨)를 만들고, 3번 대화창 위 오른쪽(행동단축바 끝 ~ 화면 오른쪽 끝)에 위협 창(위)·데미지 창(아래)으로 [해상도별 위치·글자 크기](../AddOns/DevilForever_DetailsLayout/Layout.lua)에 놓는다(프로필마다 한 번 · 이전 판에서 모음집이 만든 창은 한 번 옮김 · 직접 만든 창은 그대로). 기존 창 1·2는 `/dfdetails apply`로 같은 자리. 모드와 세부 표시 설정은 Details |

## 성장·퀘스트

| 기능 | 담당 | 적용 경로 |
|---|---|---|
| 경험치·평판·소환수 경험치 | `ExperienceForever` | 설치본은 세로 막대를 사용한다. 프리셋은 질감과 글꼴을 등록하고 표시 설정은 `/ef`에서 관리한다. [가로 공간 대안](../../References/codex-appearance/19/report.md)은 목업의 제안 값이다 |
| 퀘스트 추적 | 게임 기본 목표 추적기 | 실제 창 경계 측정용 `/dfcheck quest` 는 기본으로 불러오지 않음(진단 파일을 TOC 에 넣을 때만). [4K 가독성과 배치 확인](../../References/codex-verify/one-session-review.md) |

## 설정을 둘 위치

| 설정 | 권장 관리 위치 |
|---|---|
| 해상도별 전체 배치, 테마, 모음집 백업·복원, 유닛 프레임 파티 켜기/끄기(`/dfp party on|off`) | Core의 `/dfp`. 게임 재확인용 `/dfcheck` 는 기본으로 불러오지 않음 |
| 키·오라·필터·추천·미터기 모드 | 해당 애드온의 기존 설정. 공통 배치는 초기값으로 제공 |
| 기본 쿨다운 창과 기본 퀘스트 추적기 | 게임 설정. 프리셋의 목표 좌표를 접속 때 대조 |

공통 배치를 바꾸는 화면이 필요해지면 해상도·테마·배치 복원부터 붙인다. 기능별 옵션이 어디에 있는지는 이 트리에서 찾아간다.

[설치와 복원](../install/설치안내.md) · [설치 목록](../install.json) · [한 번의 접속 검증](../../References/codex-verify/one-session-review.md)
