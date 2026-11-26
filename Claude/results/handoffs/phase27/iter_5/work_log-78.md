# work_log — Step 78 (A1 분석 sub · 버프·디버프 배치 조사)

- 산출: `Claude/results/handoffs/phase27/survey-78-auras.md`
- 이 파일과 위 산출 두 개만 썼다. Collection/·게임 폴더·다른 작업 파일은 건드리지 않았다. 커밋 없음. 삭제 없음.
- helper 서브는 띄우지 않았다(검색·내려받기를 직접 함 — 원문을 직접 읽어야 해서 넘길 일이 적었음).
- 스크래치 = `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/s78.sb8K/` (`mktemp -d` 로 새로 만듦 · 텍스트 소스 파일만 내려받음 · 실행 파일·압축 파일 없음 · 아무것도 실행하지 않음).

## 먼저 읽은 규범·발주문

| 파일 | 범위 |
|---|---|
| `Claude/results/handoffs/phase27/brief-78.md` | 1-29 (전문) |
| `C:/Users/lksz1/.claude/BADA_HUB/feedback_confirmed_items_policy.md` | 1-63 (전문) |
| `C:/Users/lksz1/.claude/BADA_HUB/feedback_full_file_read_required.md` | 1-58 (전문) |
| `C:/Users/lksz1/.claude/tools/banned_lexicon.json` | 기계 대조만(산출 글과 낱말 일치 0건) |

## 검색 실행

| 도구 | 질의 | 쓸모 |
|---|---|---|
| GitHub API `repos/<r>` · `git/trees/<b>?recursive=1` | ElvUI · SUF · PitBull4 · Z-Perl · oUF_Phanx · oUF_P3lim · Cell · Grid2 · wow-ui-source · SpartanUI | 저장소·파일 위치 확정 |
| `gh search code` | `TargetFrameAuraContainerDefaults` · `SetTargetIsFriendly` · `BuffsOnTop` · `TargetFrameDebuffButtonMixin` · `displayOnlyDispellableDebuffs` · `DispelOverlay` · `SetStealableBorderEnabled` (wow-ui-source) · `auraOrder` · `highlightDebuffs.class` (Z-Perl) · `BuffFrame` (SpartanUI) | 정의 위치 찾기 |
| WebSearch | "SpartanUI github Wutname1 unit frames buffs debuffs" | 저장소 org(spartanui-wow) 찾음 |
| WebSearch | "VuhDo debuff highlight "only dispellable" border options" | VuhDo 근거 미발견 |
| WebSearch | "인벤 UI 공유 유닛프레임 버프 디버프 위치 대상 디버프 위 아래" | 한국 팩 근거 미발견 |
| WebSearch | "VuhDo source code repository github VuhDoDefaults.lua" | GitLab 이라는 것만 |
| WebSearch | "HealBot Continued github repository debuff highlight ..." | warcrafttavern 가이드 |
| WebSearch | "Luxthos WeakAuras class pack layout ..." | 근거 미발견 |
| WebSearch | "와우 UI 대상 프레임 디버프 위 버프 아래 내 디버프 크게 설정 인벤" | 근거 미발견 |
| WebFetch | warcrafttavern.com/wow/guides/healbot-continued-addon-guide | 앞 100,000자(전체 122,341자) — 인용 문장만 사용 · 「추정」 |
| WebFetch | curseforge.com/wow/addons/VuhDo | 관련 문장 없음 |
| WebFetch | curseforge.com/wow/addons/ddingui-unitframe | 404 |

## 읽은 파일·줄 범위 (스크래치 사본 · 출처 커밋은 산출 문서 「출처 기준 커밋」 표)

기본값 파일은 길어서 키 이름으로 파일 전체를 기계 검색해 자리를 찾은 뒤 그 범위를 읽었다(덮어쓰는 줄 확인도 전체 검색으로). 아래 「전문」 표시가 없는 것은 부분 읽기다.

| 원본 경로 | 읽은 범위 |
|---|---|
| ElvUI `ElvUI/Game/Shared/Defaults/Profile.lua` (3861줄) | 1620-1670 · 2076-2090 · 2245-2260 · 2260-2604 단위 머리줄 · 2648-2700 · 3005-3048 · 3079-3112 · 3680-3690 · 3755-3770 · 3830-3861 · 전체 검색(`units.player.buffs`·`debuffs`·`attachTo`·`anchorPoint`·`debuffHighlight`·각 유닛 aura 키) |
| ElvUI `Defaults/Private.lua` | 55-70 |
| ElvUI `Modules/UnitFrames/Elements/AuraHighlight.lua` | 1-138 (전문) |
| ElvUI `ElvUI_Libraries/.../oUF_Plugins/oUF_AuraHighlight.lua` | 1-146 (전문) |
| ElvUI `Modules/UnitFrames/Elements/Auras.lua` | 검색 482 · 610 · 703-724 · 779-831 줄 |
| ElvUI `Modules/Auras/Auras.lua` | 검색 752-802 줄 |
| wow-ui-source live `Blizzard_UnitFrame/Mainline/TargetFrame.lua` (1182줄) | 420-560 · 검색(aura 관련 줄) |
| live `Shared/TargetFrameAuraShared.lua` | 1-45 (전문) |
| live `Shared/TargetFrameAuraContainer.lua` | 1-459 (전문) |
| live `Shared/TargetFrameAuraButton.lua` | 1-136 (전문) |
| live `Mainline/CompactUnitFrameOptions.lua` | 1-120 |
| live `Blizzard_SettingsDefinitions_Frame/Mainline/InterfaceOverrides.lua` | 검색 106-128 줄 |
| live `Blizzard_EditMode/Mainline/EditModePresetLayouts.lua` | 236-265 · 415-450 · 검색(BuffsOnTop) |
| live `Mainline/PlayerFrame.lua` | 검색(aura·buff) |
| forever 동일 3파일·`TargetFrame.lua`·`CompactUnitFrameOptions.lua` | live 와 `diff` (오라 3파일 차이 0) |
| forever `Blizzard_UnitFrame/Blizzard_UnitFrame.toc` | 1-80 |
| forever `Camelot/TargetFrame.lua`(118줄) · `Camelot/PlayerFrame.lua` | 검색(aura·buff) — 0건 |
| forever `Blizzard_EditMode/Mainline/EditModePresetLayouts.lua` | 검색(BuffsOnTop) · BuffFrame 앵커 줄 · `Blizzard_EditMode.toc` 8-10 |
| classic_era `Blizzard_UnitFrame/Classic/TargetFrame.lua` (1211줄) | 20-30 · 430-460 · 585-800 · 검색 |
| SUF `modules/defaultlayout.lua` (967줄) | 1-110 · 234-242 · 336-372 · 단위 머리줄 330-967 · 383-405 · 415-440 · 468-500 · 550-570 · 633-660 · 817-850 |
| SUF `ShadowedUnitFrames.lua` | 300-330 · 검색 771-772 |
| SUF `modules/auras.lua` (672줄) | 20-60 · 296-420 · 500-570 · 640-672 |
| SUF `modules/highlight.lua` | 검색 89 · 118-137 · 177-187 |
| PitBull4 `Modules/Aura/Aura.lua` | 1-80 (전문) |
| PitBull4 `Modules/Aura/Options.lua` (3043줄) | 1-200 · 1660-1730 |
| PitBull4 `Modules/Aura/Highlight.lua` | 1-165 (빈 줄 뺀 앞 120줄 출력) |
| PitBull4 `Modules/HideBlizzard/HideBlizzard.lua` | 13-33 · 검색 209-210 |
| Z-Perl `ZPerl/ZPerl_Defaults.lua` (606줄) | 40-130 · 152-160 · 180-310 · 330-425 · 425-450 · 490-530 · 241-250 |
| Z-Perl `ZPerl/ZPerl_Unit.lua` | 905-950 · 1005-1030 · 검색 1073 |
| Z-Perl `ZPerl/ZPerl_Colors.lua` | 740-800 · 검색 998-1026 |
| Z-Perl `ZPerl_Options/ZPerl_SettingsList.lua` | 검색 95-104 · 125 · 147 · 166 · 422 |
| oUF_P3lim `oUF_P3lim.lua` (734줄) | 60-100 · 255-292 · 430-530 · 665-734 · 검색 |
| oUF_Phanx `Frames.lua` (745줄) | 420-575 · 615-635 |
| oUF_Phanx `Core.lua` | 30-45 |
| oUF_Phanx `Functions.lua` | 536-546 |
| oUF_Phanx `Config/Main.lua` | 검색 321-330 · 416 |
| Grid2 `GridDefaults.lua` | 검색 · 68-92 |
| Grid2 `GridDefaultsRetail.lua` | 1-41 (전문) |
| Grid2 `Options/profiles/ProfileModern.lua` | 25-82 |
| Grid2 `ProfileClassic.lua` · `ProfileBlizzard.lua` | 검색(border·icon·이름 줄) |
| Cell `Defaults/Layout_Defaults.lua` (551줄) | 405-470 |
| SpartanUI `Modules/UnitFrames/Units/player.lua` (239줄) | 1-30 · 100-180 · 225-239 |
| SpartanUI `Units/target.lua` (199줄) | 72-155 |
| SpartanUI `Elements/Dispel.lua` (1330줄) | 1-60 · 318-330 · 1292-1330 |

## 판단·결정 (조사자 판단)

1. 「ElvUI 기본 프로필」 = Profile.lua 의 `P.unitframe` 기본값 + 이동 위치 `ALL` 묶음(3680·3691줄)으로 봤다. 3755줄 이후 두 번째 위치 묶음은 다른 레이아웃용으로 보고 쓰지 않았다(그 묶음의 이름 줄은 읽지 않음 — 미검증).
2. SUF 대상 순서: defaultlayout 의 `parentUnit` 에는 `prioritize` 가 없지만 `mergeToChild(child, profile, true)` 는 덮어쓰기만 하고 지우지 않으므로(defaultlayout.lua:8-17, :46) 프로필 기본 `buffs.prioritize=true`(ShadowedUnitFrames.lua:316)가 남는다고 판정 → 버프 먼저.
3. Blizzard Forever: 대상 오라 3파일이 live 와 같고 toc 에서 mainline 계열로 실린다는 점까지 확정, Forever 게임 유형이 그 계열을 싣는다는 것은 toc 표기에서 읽은 추정으로 둠.
4. HealBot 은 2차 가이드라 기본값이 아닌 「선택지 설명」으로만 「추정」 처리.
5. 플레이어·대상 집계는 「확정」 행만 셈. Blizzard 3판은 한 계열로 셈.

## Decision Queue (master 에게 · 내용만, 처리는 master)

- PQ-WF-78-1: 우리 대상 프레임은 아군 대상에서도 디버프가 프레임 쪽이다. Blizzard 기본과 Z-Perl 은 아군이면 버프를 프레임 쪽으로 바꾼다. 아군 대상 순서를 그대로 둘지 사용자가 정할 거리(조사 산출 3절 2항).
- ~~PQ-WF-78-2~~ 종결(Fix round 1): 우리 레이아웃은 `borders` 키가 없어 PitBull4 기본값(아군 디버프 아이콘 테두리 = 종류 색)이 걸린다 — 코드로 답이 나와 사용자 질문이 아님(게임 미확인). 근거 아래 Fix round 1.
- ~~PQ-WF-78-3~~ 종결(Fix round 1): 우리 프리셋이 `highlight_filters={"!H","","",""}` 로 빨간 테두리 항목을 이미 끔. 근거 아래 Fix round 1.
- 발견(범위 밖, 손대지 않음): wow-ui-source 미러에 `forever` 브랜치(빌드 1.60.1)가 있고, SpartanUI 코드 주석에 Forever 를 따로 다루는 문장이 있다. 우리 게임 빌드와 같은지 확인되면 Blizzard 기본값 비교의 기준을 이 브랜치로 둘 수 있다.

## 정리 대상 (master 가 끝에)

- 스크래치 폴더 `.../scratchpad/s78.sb8K/` (텍스트 소스 사본 약 70개 · 저장소 밖).

## Fix round 1 (검수 B 중간 M1 + master 추가 지시)

읽은 범위(이번 판): `Collection/AddOns/!DevilForever_Core/Presets/uhd.lua` 500-570 · 검색(`borders`·`highlight_filters`·`Aura.layouts` — 493 · 520-521 · 555-556 · 589-592 · 617 줄, 다른 `borders` 줄 없음) · 스크래치 PitBull4 `Modules/Aura/Options.lua` 66-104 · 산출 `survey-78-auras.md` 108-167. Collection/ 은 읽기만 했다.

영향 지도

| 자리 | 판정 | 처리 |
|---|---|---|
| survey 2-2 표 「디버프」 행 · 「둘 다 붙음」 행 | 함께 고침 | oUF_P3lim 을 「둘 다 붙음」 으로 옮김(근거 oUF_P3lim.lua:457 버프 프레임 오른쪽 · :473 디버프 아래) → 디버프 0 · 둘 다 붙음 3 |
| survey 2-2 [판단] | 함께 고침 | P3lim 을 「적 대상 디버프 가까이」 목록에서 뺌 · 「디버프 고정 가까이 + 버프 바깥」 꼴은 조사 기본값에 없음을 적음 |
| survey 3절 2항 | 함께 고침 | P3lim 을 우리 꼴과 같다고 적지 않음 · 다른 이유(둘 다 붙음) 명시 |
| survey 3절 1항(옛 PQ-WF-78-2 내용) | 함께 고침 | 우리 레이아웃 `borders` 키 없음(uhd.lua:520-522) → PitBull4 기본(아군 디버프 아이콘 테두리 = 종류 색, Options.lua:77-81 · :97-101 · 적 대상 = 시전자 색 :82-85 · :102-105) 적용 · 「게임 미확인」 표기 |
| survey 3절 4항(옛 PQ-WF-78-3 내용) | 함께 고침 | 우리 프리셋 `highlight_filters={"!H","","",""}`(uhd.lua:521 · 파티 :556) → 빨간 항목 꺼짐으로 확정 |
| work_log Decision Queue PQ-WF-78-2 · 78-3 | 함께 고침 | 종결 표시 |
| survey 2-1 플레이어 표 P3lim(디버프만) | 확인만 | 플레이어는 버프 없음(oUF_P3lim.lua:441-443) — 그대로 맞음 |
| survey 2-3 위치 표 · 3절 5항 P3lim(대상 디버프 아래) | 확인만 | 위치 집계라 맞음 — 고치지 않음 |
| survey 1-1 PitBull4 행(기본값의 3·4순위 빨간 테두리) | 확인만 | PitBull4 기본값 서술이라 맞음 |
| ElvUI 주시 줄 번호(경미) | 영향 없음 | master 지시대로 그대로 둠 |
| 위 「판단·결정」 · 앞 기록 | 영향 없음(기록) | 고치지 않음 |

금지 낱말 대조를 고친 두 파일 전체에 다시 돌림 — 일치 0건.
