# Step 78 조사 — Devil 밖 UI·애드온의 버프·디버프 배치

요청(R255): "버프 디버프 배열 배치를 어떻게 하는지 데빌 말고 다른 사람들 다른 애드온 케이스 조사좀 시켜볼래?"

- 조사일 2026-11-26 · 조사자 = Step 78 A1 분석 sub · 구현 없음.
- 근거 원칙: 애드온 **기본값 코드**(GitHub 원본)를 직접 내려받아 읽은 것만 「확정」. 커뮤니티 가이드는 「추정」, 찾았으나 없음은 「근거 미발견」, 안 봄은 「미검증」.
- 출처 표기: `저장소@커밋:경로:줄` (아래 「출처 기준 커밋」 표의 커밋). GitHub 주소 = `https://github.com/<저장소>/blob/<커밋>/<경로>#L<줄>`.
- 「가까운 블록」 = 유닛 프레임에 바로 붙는 블록. 「위·아래·좌·우」 = 프레임 기준.
- 내 판단(조사자 판단)은 문단 앞에 **[판단]** 으로 따로 표시했다.

## 출처 기준 커밋

| 대상 | 저장소 | 브랜치 | 커밋 | 커밋 날짜 |
|---|---|---|---|---|
| ElvUI | tukui-org/ElvUI | main | c68510d056 | 2026-11-25 |
| Shadowed Unit Frames (SUF) | Nevcairiel/ShadowedUnitFrames | master | dcd7fc4eb5 | 2025-12-03 |
| PitBull4 | nebularg/PitBull4 | master | d2e69f6fb5 | 2026-06-14 |
| Z-Perl | Resike/Z-Perl | master | c999f15aff | 2026-11-26 |
| oUF_Phanx | phanx-wow/oUF_Phanx | master | 47ea6a71a1 | 2018-08-11 (오래됨) |
| oUF_P3lim | p3lim-wow/oUF_P3lim | master | 36ea187c46 | 2024-05-10 |
| Cell | enderneko/Cell | master | 2fbdca82e7 | 2026-08-09 |
| Grid2 | michaelnpsp/Grid2 | main | c4d9ba5ae7 | 2026-11-24 |
| SpartanUI (SUI) | spartanui-wow/SpartanUI | master | 95c3072a7e | 2026-11-15 |
| Blizzard 기본 UI (Retail) | Gethe/wow-ui-source (게임 UI 소스 미러) | live | ab5cb850a3 | 2026-11-18 |
| Blizzard 기본 UI (Forever) | Gethe/wow-ui-source | forever | d9c22e32cb | 2026-11-25 (빌드 1.60.1) |
| Blizzard 기본 UI (Classic Era) | Gethe/wow-ui-source | classic_era | 4192ac6006 | 2026-10-26 |

## 1. 케이스별 표

### 1-1. 개인 프레임 계열 (플레이어·대상·주시·파티·소환수)

| 케이스 | 프레임 | 가까운 블록 | 다른 블록 | 내 오라 크게 | 해제 가능 표시 | 오른쪽 위 게임 버프창 | 출처 | 등급 |
|---|---|---|---|---|---|---|---|---|
| **ElvUI** 기본 프로필 | 플레이어 | 디버프 · 위(TOPLEFT, 위로 자람) | 버프 = 기본 꺼짐(켜면 디버프 위에 붙음 `attachTo='DEBUFFS'`) | 크기 차 없음(`sizeOverride=0`) · 남의 디버프 흑백(`desaturate=true` — 적 대상·남이 건 디버프만 흑백) | 체력바 **채움 색**(`debuffHighlighting='FILL'`) · **내가 해제 가능한 것만** | 게임 창 제거(`BuffFrame:Kill`) → ElvUI 자체 버프·디버프 헤더를 미니맵 왼쪽(오른쪽 위)에 둠 | Profile.lua:1628-1665(공통 오라 기본값) · :2081 · :2612-2616 · Auras.lua:752-797 · Profile.lua:3691-3692 · Private.lua:58-62 · UF Auras.lua:610 · AuraHighlight.lua:44-48 · oUF_AuraHighlight.lua:20-23 | 확정 |
| ElvUI | 대상 | **버프** · 위(TOPRIGHT, 왼쪽·위로 자람) | 디버프 = 버프 위(`debuffs.attachTo='BUFFS'`) · 별도 「auras」 칸 = 군중 제어 디버프만 프레임 **오른쪽**에 48 크기 4개 | 크기 차 없음 · 남의 디버프 흑백 | 체력바 채움 색 · 내가 해제 가능한 것만 | 위와 같음 | Profile.lua:2669-2690 | 확정 |
| ElvUI | 주시 | 디버프 · 위(TOPRIGHT) | 버프 = **기본 꺼짐**(공통 오라 기본값 `Profile.lua:1642` · 주시 절에 켜는 값 없음 — 켜면 아래 BOTTOMLEFT) | 없음 | 위와 같음 | — | Profile.lua 주시 절(`units.focus.buffs/debuffs`, grep 상대 125-138 → 절대 2772-2785) | 확정 |
| ElvUI | 파티 | 버프 왼쪽(`LEFT`)·디버프 오른쪽(`RIGHT`) — 양옆 | Retail 은 파티 버프 꺼짐(`enable = not E.Modern`) · 디버프 52 크기 | — | 위와 같음 | — | Profile.lua:3019-3031 | 확정 |
| ElvUI | 공격대(raid1) | 디버프 꺼짐 · 버프 3개 | — | — | 위와 같음 | — | Profile.lua:3079-3091 | 확정 |
| **SUF** 기본 레이아웃 | 플레이어 | 버프·디버프 **둘 다 꺼짐** | — | — | — | **게임 창 유지**(`hidden.buffs=false`) | defaultlayout.lua:104-106 · :367-370 · ShadowedUnitFrames.lua:771-772 | 확정 |
| SUF | 대상 | 둘 다 **아래 왼쪽**(`anchorPoint="BL"`) 같은 자리 · 먼저 = **버프**(`buffs.prioritize=true`) | 디버프 = 버프 뒤에 이어짐 | **내 디버프 ×1.30**(`debuffs.enlarge.SELF=true`, `selfScale=1.30`) · 버프는 확대 없음 | 오라 아이콘 테두리 = 디버프 종류 색(모든 종류) · 적의 훔치기·해제 가능 버프는 별색 · 프레임 강조(`highlight.debuff`) = **기본 꺼짐** · 켜면 내가 해제 가능한 종류만 | 유지 | defaultlayout.lua:238-241 · :817-841 · ShadowedUnitFrames.lua:315-318 · auras.lua:363-367 · :533-569 · :652-656 · highlight.lua:89 · :182-187 | 확정 |
| SUF | 파티 | 둘 다 켜짐 · 같은 「BL」 자리 · 버프 먼저 | 디버프 뒤 | 내 디버프 ×1.30 | 위와 같음 | — | defaultlayout.lua:383-405 | 확정 |
| **Z-Perl** | 플레이어 | **버프** · 아래(BOTTOM) | 디버프 = 버프 바깥(같은 아래쪽) | 「Big buffs」(내 것 2배·앞쪽) 선택지 있음 · **기본값 없음 = 꺼짐** | 프레임 **테두리 + 프레임 바탕** 색(`highlightDebuffs.border=1, frame=1`) · **해제 가능한 것만**(`class=1`, 옵션 이름 "Only curable") | **게임 창 숨김**(`buffs.hideBlizzard=1`) | ZPerl_Defaults.lua:83-88 · :357-375 · ZPerl_Unit.lua:905-933 · :1007-1020 · :1073 · ZPerl_SettingsList.lua:422 · ZPerl_Colors.lua:785-798 · :998-1026 | 확정 |
| Z-Perl | 대상 | 아래(BOTTOM) · 순서 `"reaction"` = **공격 가능한 대상이면 디버프 먼저, 아니면 버프 먼저** | 나머지 블록이 그 바깥 | 위와 같음(기본 꺼짐) | 전역 테두리 강조(위) · 대상 전용 강조는 도적만 기본 켜짐 | — | ZPerl_Defaults.lua:152-160 · :188-209 · :223 · ZPerl_Unit.lua:926-932 | 확정 |
| Z-Perl | 주시 | **위(TOP)** · 순서 reaction | — | — | — | — | ZPerl_Defaults.lua:223 | 확정 |
| Z-Perl | 파티 | 버프 아래 · 디버프 **오른쪽**(코드 주석: 원래 Z-Perl 배치대로 상태창 옆에서 바깥으로 자람) | — | — | — | — | ZPerl_Defaults.lua:280-283 | 확정 |
| Z-Perl | 공격대 | 프레임 **안쪽** — 디버프 오른쪽 끝, 버프 왼쪽 끝 · 줄당 4개 · 크기 10 | — | — | 전역 테두리 강조 | — | ZPerl_Defaults.lua:498-524 | 확정 |
| **PitBull4** 기본 | 모든 프레임 공통 | 둘 다 **아래** 나란히 — 버프 = 아래 왼쪽부터 오른쪽으로, 디버프 = 아래 오른쪽부터 왼쪽으로, 각 폭 50% | — | **크기 같음**(`size=16`, `my_size=16`) · 대신 테두리 색으로 구분(적에게 건 디버프: 내 것 초록·남의 것 빨강, `color_type='caster'`) | 프레임 **테두리**(`highlight=true`, `highlight_style="border"`) · 우선순위 1 = 「내가 해제 가능한 디버프」(종류 색) · 2 = 「내가 지울 수 있는 적 버프」(종류 색) · 3·4 = 적 버프·아군 디버프(빨강) | **게임 창 유지**(HideBlizzard `aura=false`) | Modules/Aura/Options.lua:22-35 · :37-127 · :128-167 · :1680-1719 · Highlight.lua(전체 165줄 중 1-120) · HideBlizzard.lua:13-25 | 확정 |
| **oUF_P3lim** | 플레이어 | 디버프만 · 프레임 **왼쪽**(왼쪽으로 자람) · 크기 22 | 버프 없음 | — | 해제 표시 코드 근거 미발견 | 처리 코드 없음 → 게임 창 유지(추정) | oUF_P3lim.lua:441-443 · :670-682 | 확정(창 유지는 추정) |
| oUF_P3lim | 대상 | **디버프 아래**(크기 19.4 · 내 것·아군 대상·시전자 없음만 보임) | 버프 = 프레임 **오른쪽**(크기 22) — 둘 다 프레임에 붙음, 다른 쪽 | 크기 차 없음 · **내 디버프는 종류 색 테두리, 남의 것은 흑백** | 근거 미발견 | — | oUF_P3lim.lua:255-285 · :456-476 | 확정 |
| oUF_P3lim | 주시 | 디버프 오른쪽 · 내 것만(`onlyShowPlayer`) | — | — | — | — | oUF_P3lim.lua:676-686 | 확정 |
| oUF_P3lim | 파티 | 디버프 왼쪽 · 특정 주문 1개만(ID 160029) | — | — | — | — | oUF_P3lim.lua:286-289 · :522-524 | 확정 |
| **oUF_Phanx** (2018년 이후 갱신 없음) | 플레이어 | 버프만 · **위**(필터) | 디버프 없음 | 크기 같음 | 프레임 **테두리** 색 · **해제 가능한 것만**(`dispelFilter=true`) | 근거 미발견 | Frames.lua:429-451 · :624-627 · Core.lua:39 · Functions.lua:536-545 | 확정 |
| oUF_Phanx | 대상 | **위** 나란히 · 역할별 — 탱커·딜러: 디버프 = 넓은 왼쪽 블록, 버프 = 좁은 오른쪽(줄당 2개) / 힐러: 둘이 자리를 바꿈 | — | 크기 같음 | 위와 같음 | — | Frames.lua:497-568 | 확정 |
| oUF_Phanx | 파티 | 오라 한 묶음 · 왼쪽 · 5개 | — | — | 위와 같음 | — | Frames.lua:474-495 | 확정 |
| **SpartanUI** (구 oUF 경로 `Buffs`/`Debuffs`) | 플레이어 | 버프 · **아래** (크기 24) | 디버프 · **위** (크기 28) — 둘 다 프레임에 붙음, 반대쪽 | 디버프가 더 큼(28 대 24) — 내 것 구분 아님 | 프레임 **테두리** + 종류 아이콘 + 디버프 아이콘 · **해제 가능한 것만**(`onlyShowDispellable=true`) | 게임 창 유지·이동 가능(MoveIt 목록에 BuffFrame·DebuffFrame) — 숨김 코드 근거 미발견 | Units/player.lua:13-18 · :142-179 · :227-229 · Elements/Dispel.lua:1292-1300 · :325 · Modules/MoveIt/BlizzardFrames.lua(검색 결과) | 확정(창 유지는 추정) |
| SpartanUI | 대상 | 버프 · 아래 (22) | 디버프 · 위 (26) · Retail 은 **내 디버프만**(`filterMode='player_debuffs'`) | 디버프가 더 큼 | 위와 같음 | — | Units/target.lua:109-152 | 확정 |
| SpartanUI (새 oUF 경로 `BuffContainer`/`DebuffContainer`) | 플레이어·대상 | 두 컨테이너 모두 `anchor='TOPLEFT'/'TOPRIGHT'`, `relativeTo='Frame'`, y=-2 로 적혀 있음 — 실제 위치(기준점의 짝)는 컨테이너 코드를 안 읽어 모름 | — | 디버프 28/26 · 버프 24/22 | 위와 같음 | — | Units/player.lua:109-140 · Units/target.lua:79-107 | 미검증 |

[판단] SpartanUI 가 어느 경로를 쓰는지는 `UF.IsModernOUF` 값에 달렸다(player.lua:15-18). 같은 저장소 Dispel.lua 주석에 "Forever is Classic content but has secret values" 라는 문장이 있어 Forever 를 따로 다루는 것은 확인되지만, Forever 에서 어느 경로가 도는지는 미검증이다.

### 1-2. Blizzard 기본 UI

| 케이스 | 프레임 | 가까운 블록 | 다른 블록 | 내 오라 크게 | 해제 가능 표시 | 오른쪽 위 게임 버프창 | 출처 | 등급 |
|---|---|---|---|---|---|---|---|---|
| **Retail (live)** | 플레이어 | 플레이어 프레임에 오라 없음 | — | — | 디버프 창에 종류 표시(`ShowDispelType=1`) | **사용** — 버프창 오른쪽 위(-255,-10) · 디버프창 그 아래(-270,-155) | Mainline/PlayerFrame.lua:571-572 · Blizzard_EditMode/Mainline/EditModePresetLayouts.lua:415-450 | 확정 |
| Retail | 대상 | 프레임 **아래**(기본 「버프 위에」 = 0) · **아군 대상이면 버프 먼저, 아니면 디버프 먼저** | 나머지가 새 줄로 그 아래 | **내 것(플레이어·탈것·소환수) 21, 남의 것 17**(≈1.24배) — 버프·디버프 모두 | 디버프 아이콘 **테두리 = 종류 색, 모든 종류**(`AuraUtil.SetAuraBorderColor(..., dispelName)`) · 적의 훔치기 가능 버프 테두리 | 위와 같음 | Shared/TargetFrameAuraShared.lua:6-29 · Shared/TargetFrameAuraContainer.lua:290-321 · :378-425 · :437-446 · Shared/TargetFrameAuraButton.lua:117-136 · Mainline/TargetFrame.lua:465-519 · EditModePresetLayouts.lua:245-249 | 확정 |
| Retail | 주시 | 대상과 같은 방식(기본 「버프 위에」 = 0) | — | — | — | — | EditModePresetLayouts.lua:259-263 | 확정 |
| Retail | 공격대형 프레임(파티·공격대) | 옵션 표 기본: 디버프 표시 · 해제 종류 아이콘 = **모두**(`DisplayAll`) · 해제 색 덮개 = **디버프 종류 색**(`UseDebuffColor`) | — | 역할별 큰 디버프(`displayLargerRoleSpecificDebuffs=true`) | 위 · 설정 화면에 「나만 해제 가능」·「모두」 선택지 있음 | — | Mainline/CompactUnitFrameOptions.lua:3-35 · Blizzard_SettingsDefinitions_Frame/Mainline/InterfaceOverrides.lua:106-128 | 확정(옵션 표) · 실제 CVar 기본값은 미검증 |
| **Forever (forever 브랜치)** | 대상 | Retail 과 **같은 파일**(대상 오라 컨테이너·공유값·버튼 3파일이 live 와 diff 0) → 아래 · 아군 버프 먼저 / 그 밖 디버프 먼저 · 21 대 17 | — | 21/17 | 종류 색 테두리(모든 종류) | Forever 의 Edit Mode 기본 배치(Mainline 계열 파일) = 버프창 오른쪽 위(-255,-10) · 「버프 위에」 = 0 | forever: Shared/TargetFrameAuraContainer.lua · Shared/TargetFrameAuraShared.lua · Shared/TargetFrameAuraButton.lua(live 와 diff 없음) · Blizzard_UnitFrame.toc:46-57 · Blizzard_EditMode/Mainline/EditModePresetLayouts.lua:265 · BuffFrame 앵커 줄 | 확정(파일 내용) · Forever 가 이 파일들을 싣는지는 추정 |
| **Classic Era** | 대상 | 프레임 아래 · **아군이거나 디버프가 없으면 버프 먼저 / 적이고 디버프 있으면 디버프 먼저**(코드 주석: "unit is friendly or there are no debuffs...buffs start on top") | — | 내 것 21 · 남의 것 17 (CVar `showDynamicBuffSize` 꺼지면 모두 21) | 디버프 테두리 종류 색 · 훔치기 가능 표시 | 미검증 | Classic/TargetFrame.lua:11-12 · :22-26 · :433-450 · :594-607 · :714-798 | 확정 |
| Classic Era | 플레이어 | 미검증 | — | — | — | 미검증 | — | 미검증 |

[판단] forever 브랜치 toc(Blizzard_UnitFrame.toc:46-57)에서 대상 오라 컨테이너 파일은 `[AllowLoadGameType mainline]` 로 실리고, Camelot 전용 TargetFrame.lua(118줄)에는 오라 코드가 없다. 그래서 Forever 클라이언트의 기본 대상 프레임은 Retail 방식과 같다고 본다 — 게임 유형 「camelot」이 mainline 계열이라는 점은 toc 의 `[ExcludeLoadGameType camelot]` 표기에서 읽은 추정이다. 우리 게임이 이 forever 브랜치 빌드인지는 확인하지 않았다(미검증).

### 1-3. 공격대·파티 프레임 애드온 (해제 강조 중심)

| 케이스 | 버프·디버프 자리 | 내 오라 크게 | 해제 가능 표시 | 출처 | 등급 |
|---|---|---|---|---|---|
| **Grid2** 「Modern」 템플릿 | 버프 아이콘 = 프레임 안 **위 왼쪽** · 디버프 아이콘 = 프레임 안 **아래 왼쪽**(22) | — | 프레임 **테두리** = 「내가 해제 가능한 디버프」(우선순위 51, 대상 선택 50 위) | Options/profiles/ProfileModern.lua:43-44 · :60-61 · :71-72 | 확정 |
| Grid2 「Classic」·「Blizzard」 템플릿 | — | — | 같은 테두리 연결(Blizzard 템플릿은 위협 51, 해제 52) | ProfileClassic.lua:47-48 · ProfileBlizzard.lua:39-40 | 확정 |
| Grid2 첫 실행 | 프로필 고르기 창을 띄움(정해진 하나 없음) · 「Empty」 템플릿은 테두리에 대상 선택만 | — | — | GridDefaults.lua:86-92 · GridDefaultsRetail.lua:17-18 | 확정 |
| **Cell** | 디버프 = 프레임 안 **아래 왼쪽**(13, 큰 디버프 17, 3개) | 큰 디버프 = 내 것 기준 아님 | 「Dispels」 표시: 아래 오른쪽 아이콘(12) + **프레임 절반 그라데이션 강조**(`highlightType="gradient-half"`) · **내가 해제 가능한 것만**(`dispellableByMe=true`) | Defaults/Layout_Defaults.lua:407-446 | 확정 |
| **HealBot Continued** | 디버프 아이콘 위치 = 「Icon Position」 선택지 | — | 체력바 색을 바꾸거나 프레임 테두리 · 해제 주문을 고르면 그 주문으로 지울 수 있는 디버프만 보임 | warcrafttavern.com HealBot 가이드(2차 자료 · 기본값 아님 · 페이지 앞 100,000자만 읽음) | 추정 |
| **VuhDo** | 근거 미발견 | 근거 미발견 | 근거 미발견(CurseForge 소개문에 없음 · 소스 저장소 = GitLab 이라는 검색 결과만) | curseforge.com/wow/addons/VuhDo | 근거 미발견 |

### 1-4. 그 밖 요청 대상

| 케이스 | 결과 | 등급 |
|---|---|---|
| Luxthos 등 WeakAuras 묶음 | 검색에서 배치 설명을 못 찾음(직업별 묶음이 있다는 소개 글만). 유닛 프레임 오라 배치와 다른 층(자원 바 주변 아이콘)이라 비교 대상이 아닐 수 있음 | 근거 미발견 |
| 인벤 등 한국 커뮤니티 UI(Devil 밖) | 인벤 게시판에서 Draddon UI·FRF UI·BLUE UI 게시판 질문 글만 나옴. 배치 기본값을 적은 글·코드는 못 찾음 | 근거 미발견 |
| Tukui·Unhalted Unit Frames·Danders Frames 등 | 조사하지 않음 | 미검증 |

## 2. 집계

집계는 위 표에서 「확정」 행만 센다. 같은 저장소의 여러 템플릿은 하나로 친다.

### 2-1. 플레이어 프레임 — 프레임에 바로 붙는 블록

| 가까운 블록 | 케이스 | 수 |
|---|---|---|
| 버프 | Z-Perl(아래, 디버프는 그 바깥) · oUF_Phanx(위, 버프만) | 2 |
| 디버프 | ElvUI(위, 버프 기본 꺼짐) · oUF_P3lim(왼쪽, 디버프만) | 2 |
| 둘 다 붙음(나란히·반대쪽) | PitBull4(아래 나란히) · SpartanUI(버프 아래·디버프 위) | 2 |
| 프레임에 오라 없음 | SUF(둘 다 꺼짐) · Blizzard Retail·Forever(오른쪽 위 창 사용) | 2 |

[판단] 플레이어 프레임은 정해진 다수 관행이 없다. 「버프를 프레임에 붙이고 그 위에 디버프를 겹쳐 쌓는」 우리 꼴과 같은 것은 없고, 가장 가까운 것은 Z-Perl(버프 먼저·디버프 바깥, 단 아래쪽)이다.

### 2-2. 대상 프레임 — 프레임에 바로 붙는 블록

| 가까운 블록 | 케이스 | 수 |
|---|---|---|
| 버프 | ElvUI(위) · SUF(아래, 버프 먼저) | 2 |
| 디버프 | — | 0 |
| 반응에 따라 바뀜(적 → 디버프 먼저, 아군 → 버프 먼저) | Blizzard Retail · Forever · Classic Era(아래) · Z-Perl(아래) | 2 (Blizzard 를 한 계열로) |
| 역할에 따라 바뀜 | oUF_Phanx(위 나란히 · 딜러·탱커 = 디버프 넓은 블록, 힐러 = 버프 넓은 블록) | 1 |
| 둘 다 붙음 | PitBull4(아래 나란히) · SpartanUI(버프 아래·디버프 위) · oUF_P3lim(디버프 아래·버프 오른쪽 — oUF_P3lim.lua:457 · :473) | 3 |

[판단] 「적 대상이면 디버프가 프레임 쪽」 이라는 결과는 Blizzard 3판·Z-Perl(적일 때)·oUF_Phanx(딜러) 가 내고, 「버프가 프레임 쪽」 을 늘 고정하는 것은 ElvUI·SUF 둘이다. 디버프를 늘 프레임 쪽에 두고 버프를 그 바깥에 쌓는 고정 꼴은 조사한 기본값에 없다. 우리 대상 배치(디버프가 프레임 쪽)는 적을 잡는 경우에 Blizzard 기본과 같은 결과다.

### 2-3. 위치(위·아래)

| 자리 | 플레이어 | 대상 |
|---|---|---|
| 위 | ElvUI · oUF_Phanx · SpartanUI 디버프 | ElvUI · oUF_Phanx · SpartanUI 디버프 |
| 아래 | Z-Perl · PitBull4 · SpartanUI 버프 | Blizzard(기본) · SUF · Z-Perl · PitBull4 · oUF_P3lim 디버프 · SpartanUI 버프 |
| 옆 | oUF_P3lim(왼쪽) | oUF_P3lim 버프(오른쪽) · ElvUI 군중 제어 칸(오른쪽) |

### 2-4. 내 오라 크기

| 방식 | 케이스 | 비율 |
|---|---|---|
| 내 것을 크게(기본 켜짐) | Blizzard(버프·디버프 모두) | 21/17 ≈ 1.24 |
| | SUF(대상·파티 디버프만) | 1.30 |
| 내 것을 크게(선택지, 기본 꺼짐) | Z-Perl 「Big buffs」 | 2.0 |
| 크기는 같고 색으로 구분 | ElvUI(남의 디버프 흑백) · oUF_P3lim(남의 디버프 흑백·내 것 종류 색) · PitBull4(테두리 내 것 초록·남의 것 빨강) | — |
| 내 것만 보여 줌 | SpartanUI Retail 대상 · oUF_P3lim 대상(아군·시전자 없음 포함) · oUF_P3lim 주시 | — |
| 디버프 블록 전체가 버프보다 큼(내 것 구분 아님) | SpartanUI(28/24·26/22) · Cell 큰 디버프(17/13) | — |

### 2-5. 해제 가능 디버프 강조

| 방식 | 내가 해제 가능한 것만 | 모든 종류 |
|---|---|---|
| 프레임 테두리 | PitBull4 · Z-Perl(테두리+바탕) · oUF_Phanx · SpartanUI(+아이콘) · Grid2 · SUF(기본 꺼짐) | — |
| 체력바 채움·덮개 | ElvUI(채움) · Cell(절반 그라데이션 + 아이콘) | Blizzard 공격대형(색 덮개 · 아이콘 「모두」 — 옵션 표 기준) |
| 오라 아이콘 테두리 색 | — | Blizzard 대상(모든 종류) · SUF 오라 아이콘 · oUF_P3lim(내 디버프만 색) |
| 없음 | oUF_P3lim(프레임 강조 코드 근거 미발견) | |

### 2-6. 오른쪽 위 게임 버프창

| 처리 | 케이스 |
|---|---|
| 숨김 | Z-Perl(플레이어 프레임에 버프를 싣고 숨김) · ElvUI(게임 창 제거, 자체 헤더로 같은 자리 대체) |
| 유지 | Blizzard · SUF · PitBull4 · SpartanUI(이동 가능, 숨김 근거 미발견) |
| 근거 미발견 | oUF_P3lim · oUF_Phanx |

## 3. 우리 배치와 맞춰 볼 점

우리 배치(발주문 기재): 플레이어 = 버프가 프레임 바로 위, 디버프는 그 위 · 대상 = 디버프가 프레임 바로 위, 버프는 그 위 · 내 디버프 64 대 40(4K 기준) · PitBull4 프레임과 Grid2 에 해제 테두리 · 오른쪽 위 게임 창 숨김.

1. **플레이어 버프를 프레임에 싣고 게임 창을 숨기는 조합**은 Z-Perl 과 같다(Z-Perl 은 아래쪽). ElvUI 는 게임 창을 숨기되 플레이어 프레임에 버프를 싣지 않고 자체 버프 헤더를 오른쪽 위에 다시 둔다. [판단] 게임 창을 숨긴 이상 플레이어 디버프·버프가 프레임 쪽에 다 나와야 하므로 우리 꼴은 Z-Perl 계열의 일관된 선택이다. Blizzard 게임 디버프창은 해제 종류 표시(`ShowDispelType=1`)를 켜고 있다. 우리 PitBull4 오라 레이아웃은 `borders` 키를 두지 않으므로(Collection/AddOns/!DevilForever_Core/Presets/uhd.lua:520-522) PitBull4 기본값이 걸린다 — 아군(플레이어 포함) 프레임의 디버프 아이콘 테두리 = 디버프 종류 색(내 것 `my_debuffs.friend`·남의 것 `other_debuffs.friend` 모두 `color_type='type'`, PitBull4 Options.lua:77-81 · :97-101), 적 대상의 디버프 아이콘 테두리 = 시전자 색(내 것 초록·남의 것 빨강, :82-85 · :102-105). 그래서 숨긴 창의 종류 표시는 플레이어 디버프 아이콘 테두리가 코드상 대신한다(게임 미확인).
2. **대상 디버프가 프레임 쪽**인 것은 Blizzard 기본(적 대상일 때)·Z-Perl(적일 때)과 같은 결과다. oUF_P3lim 은 디버프를 아래에, 버프를 오른쪽에 둬 둘 다 프레임에 붙이므로 「디버프 가까이·버프 그 바깥」 꼴과는 다르다. 버프를 늘 프레임 쪽에 두는 것은 ElvUI·SUF 다. Blizzard 와 Z-Perl 은 **아군을 잡으면 버프를 프레임 쪽으로 바꾼다**. [판단] 우리는 아군 대상에서도 디버프가 프레임 쪽인데, 이것이 의도인지(힐러가 아군 대상을 볼 때) 한 번 정할 거리다 — 결정 대기에 올림.
3. **내 디버프 64 대 40 = 1.6배**는 조사한 기본값 가운데 Blizzard 1.24배·SUF 1.30배보다 크고 Z-Perl 선택지 2.0배보다 작다. Blizzard 는 버프·디버프 모두, SUF 는 디버프만 키운다. 우리가 디버프만 키우는 것은 SUF 와 같은 범위다. ElvUI·oUF_P3lim·PitBull4 는 크기 대신 흑백·테두리 색으로 내 것을 구분한다.
4. **해제 테두리**는 PitBull4·Z-Perl·oUF_Phanx·SpartanUI·Grid2 가 모두 「프레임 테두리 + 내가 해제 가능한 것만」이 기본이다. Blizzard 대상 프레임만 아이콘 테두리로 모든 종류를 보인다. PitBull4 기본은 2·3·4순위로 적 버프·아군 디버프에도 테두리를 건다. 우리 프리셋은 강조 목록을 1순위 「내가 해제 가능한 디버프」 하나만 남기고 나머지를 비워 둔다(`highlight_filters={"!H","","",""}` — 보통·대상 레이아웃 Collection/AddOns/!DevilForever_Core/Presets/uhd.lua:521, 파티 :556). [판단] 그래서 우리 PitBull4 프레임 테두리는 조사한 다수 관행(프레임 테두리 + 내가 해제 가능한 것만)과 같고, PitBull4 기본의 빨간 테두리 항목은 꺼져 있다.
5. **버프·디버프 위치(위)**: 조사한 기본값은 대상 오라를 **아래**에 두는 쪽(Blizzard·SUF·Z-Perl·PitBull4·oUF_P3lim)이 위에 두는 쪽(ElvUI·oUF_Phanx·SpartanUI 디버프)보다 많다. [판단] 우리는 위에 쌓는 쪽이라 ElvUI·oUF_Phanx 와 같다. Blizzard 도 「버프 위에(BuffsOnTop)」 선택지를 두고 있어 위 배치가 비주류 설정은 아니다.

## 4. 한계

- 기본값 파일은 길어서(ElvUI Profile.lua 3861줄 등) **필요한 절을 검색으로 찾아 그 범위만 읽었다**. 뒤에서 같은 키를 덮어쓰는 줄이 있는지는 키 이름으로 파일 전체를 기계 검색해 확인했다(work_log 의 읽은 범위 참고). 읽은 범위 밖 줄의 동작은 주장하지 않는다.
- 모든 판정은 **애드온 기본값**이다. 사용자가 설치 뒤 바꾼 값·애드온 안의 다른 레이아웃 선택지는 다루지 않는다.
- 스크린샷·작성자 설명 글은 보지 않았다(코드 기본값만). 「밝힌 이유」 칸은 코드 주석에 적힌 것만 옮겼다: Blizzard Classic 대상("unit is friendly or there are no debuffs...buffs start on top"), Z-Perl 파티 디버프(원래 Z-Perl 배치), oUF_Phanx(역할에 따른 자리 바꿈 — 이유 문장은 없음).
