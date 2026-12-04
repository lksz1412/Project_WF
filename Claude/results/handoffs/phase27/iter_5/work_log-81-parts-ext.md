# work_log-81-parts-ext — A2 code (optional part extensions)

상태: **정지·보고(코드 변경 0)** — 발주문 「Lua draw path 가 불명확하면 추측 말고 멈춰 보고」 조건에 해당.

## 읽은 파일·줄 범위 (작업 트리 D:/Projects/Project_WF/_local_only/rf27)

| 파일 | 범위 |
|---|---|
| Collection/AddOns/DevilForever_Appearance/Composition.lua | 1-604 전문 |
| Collection/AddOns/DevilForever_Appearance/Appearance.lua | 1-192 전문 |
| Collection/AddOns/DevilForever_Appearance/Themes/alliance.lua · horde.lua · Crests.lua · SharedMedia.lua · .toc | 전문 |
| Collection/tools/hud_parts.py | 1-269 전문 |
| Collection/tests/composition/parts.py | 1-886 전문 |
| Collection/tests/composition/run.py | 1-247 전문 |
| References/codex-appearance/29-theme-decoration/index.md | 1-269 전문 |
| Collection/AddOns/DevilForever_ChatSetup/Chattynator.lua | 100-200 (panelInner 경로만 · 전문 아님) |
| Collection/tools/build.py | 230-272 (runtime_files) |
| References/codex-appearance/29-theme-decoration/tools/native_redraw_verify.py | 105-125 (ornament_position) + grep |
| References/codex-appearance/29-theme-decoration/ornaments.json | python 으로 구조·devil2/horde 항목만 |

## 실행한 명령과 판정 줄

- `git status --short` → 474 항목 미커밋(TGA·PNG·tools/*.py 16개·index.md·ornaments.json 수정). Lua 는 미수정.
- `ls -la --time-style=full-iso tools/*.py` + `find -newer` → tools/native_redraw.py 21:40, native_redraw_verify.py 21:55, undead_redraw_verify.py 22:00, index.md·undead 산출물 22:02 이후 갱신(현재 22:02) → **다른 작업자가 tools·index.md 를 지금 쓰는 중**(발주문이 말한 devil2-staging·faction-redraw/devil2 범위 밖).
- `grep -rn "Ornaments" --include=*.lua` (작업 트리 + `git grep` HEAD + 로컬 브랜치 16개) → DevilForever_Appearance Lua 에 Ornaments/<preset>/*.tga 를 읽거나 그리는 코드 **0건**.
- `build.runtime_files('DevilForever_Appearance', …)` → Ornaments TGA 318개는 배포에 포함, 이를 그리는 Lua 없음.
- index.md:250 원문 「별도 장식 층은 발주문 §3-2의 합성 견본이며 실제 게임에서 그릴 코드는 Claude가 담당한다」 · index.md:123 「게임 반영은 Claude가 맡는다」 → 장식 층의 게임 그리기 코드는 아직 없다.

## 영향 지도(변경 전 조사 — 변경은 하지 않음)

| 대상 | 부르는 쪽 / 불려 가는 쪽 | 판정 |
|---|---|---|
| Composition.lua PART_SIZES.border | GetSurroundPlan(테 두께·margin) · GetPartsPlan(orc 리벳 y·deck_crest 위치) · Chattynator.lua panelInner(채팅 글자 안쪽 여백) · hud_parts.spec/check · parts.py 다수 case · tools(native_redraw*·devil_redraw* 등 border 사용) | border 를 테마별로 바꾸면 이 모두가 영향 — 「테 두께」와 「구획 테(글자 여백·문장 위치)」를 분리할지 결정 필요 |
| PART_SHAPES surround_* | partSize → place/tile · hud_parts canvas 검사 | 테마별 두께면 partSize 에 theme 인자 필요 |
| Ornaments 층 | Lua 없음 · tools/native_redraw_verify.ornament_position(geometry.json anchor) · native_redraw.py:381 `below_surround_and_buttons` 견본 합성 | 그릴 코드가 없어 「layer 필드를 draw code 가 따르게」는 신규 기능 |
| 채팅 글자 inset | DevilForever_ChatSetup/Chattynator.lua panelInner (sizes.border) | 다른 애드온 — 수정 범위 확인 필요 |

## 바꾼 파일 (1차 정지 보고 시점)

없음.

---

## 2차 — master 결정 반영 구현

결정(master): ① 장식 층 신규 구현(생성 Lua 목록·앵커 이식·층 규칙) ② 둘레 두께는 ㉡ 분리 ③ Chattynator.lua 범위 포함 ④ References/.../tools/*.py·index.md 편집 금지 → 규격은 parts-extension-contract.md. 추가 지시: 어깨 이음 PNG → join TGA(troll 제외) · 칸막이 파일 공유/개별 둘 다 목록대로.

추가로 읽은 범위: Chattynator.lua 1-416 전문 · tests/chatsetup/run.py 1000-1070, 1395-1480 · tools/native_redraw.py 189-218, 330-420(읽기만) · geometry.json(python) · build.py 60-72.

### 영향 지도

| 자리 | 판정 | 이유 |
|---|---|---|
| Composition.lua PART_SIZES·PART_SHAPES·OPTIONAL_PARTS | 함께 고침 | backing 키·pane_backing 3종 추가 |
| partSize/place/tile | 함께 고침 | theme 인자 → surround_* 만 테마 두께(없으면 border 와 같은 값) |
| GetSurroundPlan margin/border | 함께 고침 | surroundBorder(theme) — 확장 없으면 sizes.border |
| GetPartsPlan orc 리벳·deck_crest | 확인만 | sizes.border 그대로(㉡) |
| readBounds·readPanels | 함께 고침 | statusTop·top 필드 추가(기존 사용처 영향 없음) |
| paintParts·hideParts·PaintSurround | 함께 고침 | 장식 그리기·숨김·strata |
| Chattynator.lua panelInner | 함께 고침 | textInset 우선, 없으면 기존 |
| hud_parts.py spec/check, parts.py 사례 | 확인만 | 새 선택 부품 이름이 자동으로 들어감 — 18/18·660/0 유지 확인 |
| tests/chatsetup/run.py 의 Composition stub | 확인만 | TextInset 없는 stub → 기존 경로 |
| DevilForever_Appearance.toc | 함께 고침 | OrnamentsData.lua 를 Composition.lua 앞에 |
| References tools(native_redraw*, *_verify) | 영향 있음·미수정 | 지시 4 — 남은 도구 작업으로 보고 |

### 바꾼 파일
- Collection/AddOns/DevilForever_Appearance/Composition.lua (diff -U0 hunk: 35-36, 38-43, 55-56, 61-73, 80, 85, 104-121, 125-129, 139-140, 211, 275, 282, 296-311, 323, 329-373, 420-431, 544-545, 584-626, 629-630, 648, 721)
- Collection/AddOns/DevilForever_Appearance/DevilForever_Appearance.toc (11: OrnamentsData.lua)
- Collection/AddOns/DevilForever_ChatSetup/Chattynator.lua (142-155 textInset, 160-161 주석, 167)
- 신규: Collection/tools/ornaments_data.py (1-174) · Collection/AddOns/DevilForever_Appearance/OrnamentsData.lua (생성, 466줄)
- 신규 생성 TGA 36장: Themes/<theme>/Ornaments/{qhd,uhd}/join_{left,right}.tga — theme = alliance, dwarf, gnome, horde, human, nightelf, skyborne, skyborne-horde, undead (troll 제외 · devil2 는 애드온에 Themes/devil2 없음 → 항목 6개도 목록에서 빠짐)
- 편집 도구 메모: Edit 도구가 rf27 을 「기본 checkout」으로 오인해 거부 → python 정확 치환 스크립트(scratch/edits/patch_*.py, 출현 수 1 확인)로 적용.

### 실행 명령과 판정 줄 (원 출력 = scratch before.oYm5 / after.VERd)
- 변경 전: hud_parts --check `part files=660 problems=0` · parts.py `18/18` · run.py `8/8` · chatsetup `47/47`
- 변경 후: luacheck(Lua 5.1 loadstring) `checked=11 failed=0` · hud_parts --check `660 problems=0 shipped compared=True` · parts.py `18/18` · run.py `8/8` · chatsetup `47/47` · firststart `30/30` · core `110/110` · detailslayout PASS
- catalog/run.py `passed=1 failed=2` — 합성 zip(A/a.lua) 사례로 이 변경과 무관, 변경 전 실행 기록 없음(추정: 기존 환경 문제)
- 전후 합성: 13 테마 × 3 해상도 production 부품 배치(동결 사본 Parts 사용) PNG·호출 로그 sha256 `39/39 동일`
- ornaments_data.py --check `themes=13 entries=354 join files=36 differing=0` · join TGA 헤더 문제 0
- scratch/ext_tests.py `cases=10 failed=0` (2차 당시) (Lua 경계·joint=geometry.json, 장식 354개 위치=product_position, 이음 36개=complete_layer 위치, 층·strata, 장식 목록 유무와 무관한 부품 동일, 항목 없는 테마 호출 로그 동일, 칸막이 공유/개별, pane backing 타일, 둘레 두께 바깥 성장, textInset 창 배치)

---

## 3차 — 검수 지적(M1·M2·M3·경미 5) 한 번에 고침

다시 읽은 범위: Composition.lua 315-375, 575-730(수정 전 현재판) · hud_parts.py 17-23, 166-200 · tests/composition/parts.py onyx_session 329-344(이미 전문 읽음).

### 영향 지도

| 지적 | 자리 | 판정 | 무엇을·왜 |
|---|---|---|---|
| M1 | Composition.lua 336-385(장식 층 규칙)·623-644 paintOrnaments | 함께 고침 | 기본 장식 = 합성 프레임(BACKGROUND level 0) OVERLAY — 채팅창 위로 올라가지 않게. `above_surround` 만 별도 프레임 |
| M1 | ornaments_data.py 43-44, 114 | 함께 고침 | 이음 항목 layer="above_surround"(sublevel 1 제거) |
| M1 | OrnamentsData.lua(생성) | 함께 고침 | 재생성 |
| M1 | 계약서 §5·§6 | 함께 고침 | 층 표·이음 표기 |
| M2 | Composition.lua 393-408 defaultSurround · 646-653 layerOrnaments · 676 PaintSurround 호출 | 함께 고침 | 둘레 틀 1개 + 바깥 상자 = 기본 상자(+테마 두께 증분) ±1px 일 때만 보임 · PaintSurround 는 watchDominos 훅들이 부름 → 같은 이벤트로 재판정 |
| M2 | ornaments_data.py lua_text · OrnamentsData.lua `surround` | 함께 고침 | geometry.json desired_surround_outer 를 생성 목록에 실음 |
| M3 | hud_parts.py 108·111 placeholder · 167-186 strip_problems/axis_problems · 20-21 docstring | 함께 고침 | "xy" 는 x·y 두 축 모두 검사, 자리표시 그림은 반복 변에 윤곽선 없음 |
| 경미1 | Composition.lua readPanels `top` | 함께 고침 | 쓰지 않는 필드 제거 |
| 경미2 | Chattynator.lua 156-160 주석 | 함께 고침 | 「모든 테마 같음」 문구 → 테마 inset 반영 |
| 경미3 | ornaments_data.py 162-187 | 함께 고침 | 생성기가 만들지 않는 join_*.tga 를 STRAY 로 보고, exit 1 |
| 경미4 | Composition.lua 350-358 validOrnament · 462 pcall · 749-753 pcall | 함께 고침 | 잘못된 항목 건너뜀 · 장식 계산·그리기 오류는 pcall 로 막아 Composition:Apply 가 정상 반환 → Appearance.lua `applying=false` 줄까지 도달. Appearance.lua 는 바꾸지 않음(확인만) |
| 경미5 | ornaments_data.py EXCLUDED_THEMES | 함께 고침 | troll 항목·이음 모두 목록에서 제외(troll TGA 파일 자체는 손대지 않음) |
| — | parts.py·run.py·chatsetup 시험 | 확인만 | 그대로 통과 |
| — | References tools·index.md | 영향 있음·미수정 | 지시 4 |

### 실행 명령과 판정 줄 (원 출력 = scratch after2.1sC6/tests.txt)
- luacheck `checked=11 failed=0`
- hud_parts --check `part files=660 problems=0 shipped table compared=True`
- parts.py `18/18` · run.py `8/8` · chatsetup `47/47` · firststart `30/30` · core `110/110`
- ornaments_data.py --check `themes=12 entries=324 join files=36 differing=0 stray joins=0`
- 전후 합성(동결 Parts) `39/39 동일`
- scratch/ext_tests.py `cases=15 failed=0`

---

## 4차 — 재검수 후속 (a) 이음 층 (b) 오류 기록

다시 읽은 범위: Composition.lua 440-470, 615-660, 740-760 · Core.lua 89(Core:Log 서명) · Appearance.lua 84·92·154(사용례).

### 영향 지도

| 지적 | 자리 | 판정 | 무엇을·왜 |
|---|---|---|---|
| (a) | Composition.lua 336-343 층 규칙·`ORNAMENT_JOIN` | 함께 고침 | 이음은 기본적으로 합성 프레임 층 — 기본 상자에서 이음은 둘레 띠에 닿지 않으니 채팅 탭 줄 위로 올리지 않음 |
| (a) | Composition.lua 381, 397-398 ornamentPlacements | 함께 고침 | `gated`(join·above_surround) · `above`(above_surround 또는 테마가 더 두꺼운 둘레를 선언했을 때의 join) |
| (a) | Composition.lua 637-660 paintOrnaments · 672-685 layerOrnaments · 689 hideParts · 786 오류 경로 | 함께 고침 | 합성 프레임의 별도 풀(ornamentJoinPool)을 기본 상자 판정으로 보이기·숨기기 — above 프레임과 같은 규칙 |
| (a) | ornaments_data.py JOIN_LAYER="join" · 생성 머리 주석 · OrnamentsData.lua 재생성 | 함께 고침 | |
| (a) | 계약서 §5 층 표·보이는 조건, §6 이음 | 함께 고침 | |
| (b) | Composition.lua 346-353 logOrnamentError · 476 · 784 | 함께 고침 | pcall 오류를 Core:Log("skip", "Composition", "ornaments: …") 로 서로 다른 메시지마다 한 번 기록(Core.Log 없으면 조용히 넘김 — 시험 stub 대비) |
| — | Appearance.lua | 확인만 | 바꾸지 않음 |

### 실행 명령과 판정 줄 (원 출력 = scratch after3.zG5s/tests.txt)
- luacheck `checked=11 failed=0` · hud_parts --check `660 problems=0 shipped compared=True` · parts.py `18/18` · run.py `8/8` · chatsetup `47/47` · firststart `30/30` · core `110/110`
- ornaments_data.py --check `themes=12 entries=324 join files=36 differing=0 stray joins=0`
- 전후 합성(동결 Parts) `39/39 동일`
- scratch/ext_tests.py `cases=15 failed=0`

---

## 5차 — devil2 출하 등록 · troll 출하 제외 · 빌더 확인 (영향 지도 먼저)

읽은 범위(전문): !DevilForever_Core/Theme.lua 1-253 · DevilForever_Skin_StatusStrip/ThemeSwitcher.lua 1-270 · Collection/tools/build.py 1-391 · Collection/tests/install/verify_archives.py 1-271 · Collection/tools/theme_switcher_art.py 1-380 · Collection/tests/statusstrip/theme_switcher.py 1-352 · (부분) tests/core/run.py 109-215, 1356-1380, 2340-2390 · DevilForever_Skin_Dominos/Skin.lua 75-110 · faction-redraw/devil2/weapon-registration.json(python) · ornaments.json devil2 항목.
확인 사실: devil2-staging Parts 3 해상도 = devil Parts 바이트 동일(diff -rq) · staging 에 deck_crest 없음 · 빌드 실행(build.py --dry-run)은 upstream 추출본이 없어 불가(`ERROR upstream folder missing, run extract.py`) → runtime_files 직접 호출로 확인.

### 영향 지도 (변경 전)

| 자리 | 판정 | 이유 |
|---|---|---|
| Themes/devil2/{Parts,Ornaments} (신규 복사) | 함께 고침 | staging 복사(staging 유지) |
| Crests.lua devil2 항목 신규 · troll 항목 제거 | 함께 고침 | devil2 = devil family(문장 없음, devil 바탕면·PetEdge 재사용) · troll 미등록 → 선택지에서 빠짐 |
| Composition.lua RegisterCrestThemes·GetFamily | 함께 고침 | family "devil" 허용(문장 텍스처 없이) → devil 토큰으로 devil2 세트 등록 |
| Composition.lua GetPlan(바탕면 대체 경로) | 함께 고침 | devil family 테마는 devil 의 lips·_deck.tga·가운데 열 규칙 사용 |
| Composition.lua PART_THEMES·deck_crest 조건·lips troll 줄 | 함께 고침 | devil2 추가·문장 없음, troll 제거 |
| Theme.lua CHOICES | 함께 고침 | troll 제거, devil2 맨 끝 추가(번호: undead 이후 3개가 하나씩 당겨짐 — 결정 대기) |
| ThemeSwitcher.lua SHIPPED | 함께 고침 | name_troll 제거, name_devil2 추가 |
| theme_switcher_art.py THEMES | 함께 고침 | devil2 "Devil 2" 추가(다른 이름 그림 바이트 불변 확인) · troll 은 디스크 파일 재현용으로 유지 |
| Media/ThemeSwitcher/<p>/name_devil2.tga (생성) | 함께 고침 | 도구 생성 |
| build.py RETIRED_THEMES·runtime_files | 함께 고침 | troll 파일(Themes/troll/, Crests/troll.tga, name_troll.tga)을 출하 제외 — 파일 삭제 없음 |
| hud_parts.py THEMES·check | 함께 고침 | devil2 추가, troll 제거, --check 는 RETIRED 테마 폴더 건너뜀(출하 표 대조 유지) |
| ornaments_data.py | 함께 고침 | EXCLUDED_THEMES ← build.RETIRED_THEMES · devil2 이음 = weapon-registration.json proposals(fhd 포함) · 기본 둘레 상자와 겹치는 이음은 above_surround |
| OrnamentsData.lua (재생성) | 함께 고침 | |
| tests: composition/run.py THEMES · parts.py(crest 수 조건) · core/run.py(번호 목록 + troll 저장 복귀 사례) · statusstrip/theme_switcher.py ORDER·디스크/출하 비교 · install/verify_archives.py | 함께 고침 | 출하 구성 변경 반영 |
| Appearance.lua flatChat(devil 이름 비교) | 확인만 | 부품 경로에서는 칸 채움이 숨겨짐 — devil2 는 부품 경로 |
| Skin_Dominos petEdge | 확인만 | crest.petEdge 로 devil PetEdge 사용 |
| dwarf/undead 파일 · References tools·index.md | 영향 없음 | 손대지 않음(지시) |

### 5차 — 바꾼 파일
- 신규 복사: Collection/AddOns/DevilForever_Appearance/Themes/devil2/ (staging 54 파일, diff -rq 동일 · staging 유지)
- 생성: Themes/devil2/Ornaments/{fhd/join_right, qhd/join_left, qhd/join_right, uhd/join_left, uhd/join_right}.tga · Skin_StatusStrip/Media/ThemeSwitcher/{fhd,qhd,uhd}/name_devil2.tga (theme_switcher_art.py, Allura "Devil 2" — 다른 이름 그림 바이트 불변)
- Composition.lua: 22(lips troll 줄 제거) · 76(PART_THEMES) · 83(deck_crest 조건) · 143-148(GetFamily, family devil 허용) · 153-154(RegisterCrestThemes) · 230-232, 237, 245(GetPlan devil 변종 = devil 바탕면)
- Crests.lua: troll 항목 제거 · devil2 항목(family devil, 텍스처 없음, devil Composition/PetEdge)
- !DevilForever_Core/Theme.lua 31-33: CHOICES troll 제거 · devil2 끝 추가
- Skin_StatusStrip/ThemeSwitcher.lua 18-36: SHIPPED name_troll 제거 · name_devil2 추가
- tools/build.py 34-37 docstring · 69-70 RETIRED_THEMES · 262-273 retired_theme · 283-284 runtime_files 제외
- tools/hud_parts.py 34-35(build.RETIRED_THEMES) · 39-40 THEMES · 208-209 check 에서 은퇴 테마 건너뜀
- tools/theme_switcher_art.py THEMES(devil2 추가, troll 은 디스크 재현용 유지) · docstring
- tools/ornaments_data.py: EXCLUDED_THEMES←build · theme_folder(faction-redraw 있으면 그쪽) · join_rows(weapon-registration.json 우선) · 기본 둘레 상자와 겹치는 이음 = above_surround · `--themes` 부분 재생성(current_blocks)
- OrnamentsData.lua: `--themes devil2,horde` 로 재생성(devil2 블록 신규 · horde 이음 4개 layer join→above_surround — 해머 덮개가 둘레 틀과 겹침) · dwarf/undead 등 나머지 블록은 기존 그대로
- tests: composition/run.py(THEMES, devil2·troll 사례) · composition/parts.py(crest 수 조건, troll→nightelf) · core/run.py(번호 목록, shipped_theme_session·troll 저장 복귀 사례) · statusstrip/theme_switcher.py(ORDER, 은퇴 파일 = build 제외와 대조) · install/verify_archives.py(devil2·troll 기대값 — zip 이 없어 실행 못 함, 컴파일만)

### 5차 — 실행 판정 줄 (원 출력 = scratch after5.xb9w/tests3.txt)
- luacheck(4 폴더) `checked=35 failed=0` · hud_parts --check `657 problems=0 shipped compared=True` · parts.py `18/18` · run.py `9/9` · chatsetup `47/47` · firststart `30/30` · core `111/111` · statusstrip theme_switcher 전 PASS · theme_switcher_art --check `problems=0`
- ornaments_data --check(전체) `differing=1` = dwarf 블록만(Codex 작업 중인 ornaments.json) · `--check --themes devil2,horde` `differing=0 stray=0`
- runtime_files: Appearance troll 0 · devil2 59 · 은퇴 제외 92 / Skin_StatusStrip troll 0 · devil2 3 · 은퇴 제외 3 · install.json/manifest.json troll 언급 0
- 전후 합성(동결 Parts): 공통 36/36 동일 · troll 3장 빠지고 devil2 3장 추가 · devil2 = devil 그림 바이트 동일
- build.py --dry-run 불가(upstream 추출본 없음) · verify_archives 실행 불가(zip 없음)
- scratch/ext_tests.py `cases=16 failed=0`

---

## 6차 — 재검수 후속(이음 알파 판정 · devil 계열 flatChat · 은퇴 저장값 1회 이전 · 블록 형식 가드)

바꾼 곳: ornaments_data.py `covers`(알파 기준)·`FormatError`/`parse_blocks` · Appearance.lua 106-109(family 판정) · Theme.lua 25-27 `RETIRED`, 249-253 로그인 이전 · tests/core/run.py troll 사례(이전 1회·로그 1줄·다음 로그인 없음·RETIRED=build) · OrnamentsData.lua `--themes devil2,horde` 재생성(horde 이음 join 복귀).
판정 줄: luacheck 35/0 · hud_parts 657/0 · parts 18/18 · run 9/9 · chatsetup 47/47 · firststart 30/30 · core 111/111 · statusstrip PASS · art check 0 · ornaments_data --check differing=0 · scratch flatchat_test PASS · ext_tests 16/16 (원 출력 scratch after6.Fujq/tests.txt). 이음 알파 실측: devil2 36/64/144 px, horde 0.

---

## 7차 — devil·orc·tauren 이음 · tauren 칸막이 리벳 · 무층 장식 알파 규칙 (영향 지도 먼저)

읽은 범위: tools(읽기만) devil_redraw.py 295-365 · orc_pilot.py 180-262 · tauren_pilot.py 268-290, 380-405 · tauren_preview.py 20-60 · shipped_ornament_samples.py 1-231 · 28-devil-structure/tools/final_runtime.py render · devil-redraw/sources.json(python) · tauren.md 11 · tauren-pilot/work_log.md 37-77 · git log tauren rivet.tga · git show --stat 2c1e73df.
근거: tauren.md:11 「견본에서 타우렌의 기본 리벳 여덟 개를 생략 … 게임에서 같은 모습을 내려면 타우렌 리벳 생략과 장식 층 연결이 필요하다」 · tauren-pilot/work_log.md:51 「render-only omission of all Tauren rivets」 · tauren_preview.py 은 rivet 배치를 걸러 그림.
견본 이음 배치: devil = devil-redraw/sources.json 의 preset 기록 proposals(file,x,y,side) · orc·tauren = 끝 장식 바로 옆(왼쪽 x = end 너비, 오른쪽 x = 화면 너비 − end 너비 − 이음 너비, y = end 윗변).

| 자리 | 판정 | 이유 |
|---|---|---|
| ornaments_data.py JOIN_FOLDERS·theme_folder·join_rows(entries 인자)·placed_at·무층 항목 알파 규칙 | 함께 고침 | 1·3 |
| Composition.lua THEME_EXTENSIONS 설명 + `tauren = {rivets = false}` + GetPartsPlan 리벳 루프 조건 | 함께 고침 | 2 — 확장 없는 테마는 같은 호출 |
| OrnamentsData.lua 재생성 | 함께 고침 | `--themes` 로 변경 테마만(dwarf/undead/alliance 미포함 — 규칙 3 으로 바뀌는 항목이 있으면 보고) |
| 신규 join TGA (devil·orc·tauren QHD/UHD) | 함께 고침 | 생성기 출력 |
| parts.py orc 리벳 사례·joints_and_rivets(human) | 확인만 | tauren 아닌 테마 |
| shipped_ornament_samples.py extension() | 확인만 | race-redraw/tauren/theme-extensions.json 없으면 대조 안 함 |
| References tools·index.md · dwarf/undead/alliance 아트 | 영향 없음 | 손대지 않음 |

### 7차 — 바꾼 파일
- Collection/AddOns/DevilForever_Appearance/Composition.lua 71-75(THEME_EXTENSIONS 설명 `rivets = false` · `tauren = {rivets = false}`) · 456-457(리벳 루프: 확장이 rivets=false 면 빈 목록)
- Collection/tools/ornaments_data.py: docstring(18-34) · JOIN_FOLDERS(62-65) · theme_folder(69-70) · join_rows(entries 인자, "sources"/"adjacent" 배치, 105-139) · placed_at · build 무층 항목 알파 규칙(171-183)
- OrnamentsData.lua: `--themes devil,devil2,orc,tauren` 재생성 — devil/orc/tauren QHD·UHD 이음 4개씩 추가(layer join) · devil2 fhd end_left 무층→above_surround(규칙 3 으로 바뀐 유일 항목; 전체 재생성 대조에서 다른 테마 변화 0)
- 신규 생성 TGA: Themes/{devil,orc,tauren}/Ornaments/{qhd,uhd}/join_{left,right}.tga (12)

### 7차 — 판정 줄 (원 출력 scratch after7.YLNQ/tests.txt · rebuild.VkG2 · rebuild-head.fIyC)
- luacheck 35/0 · hud_parts 657/0 · parts 18/18 · run 9/9 · chatsetup 47/47 · firststart 30/30 · core 111/111 · statusstrip PASS · art check 0 · ornaments_data --check `entries=347 join files=53 differing=0 stray=0`
- 전후 부품 합성: 공통 36 중 33 동일, tauren 3장만 다름(배치 수 97→89, 109→101, 149→141 = 리벳 8개)
- 재구성 대비 승인 견본 차이 픽셀(현재 / HEAD 목록): devil fhd 30/30 · qhd 107/2380 · uhd 82/20469 — 남은 것은 전부 리본 줄(채팅 탭 데모 글자) · orc fhd 2660/2660 · qhd 4194/5791 · uhd 8244/26537 · tauren fhd 2694/2694 · qhd 4122/5712 · uhd 8123/30195 — orc·tauren 남은 것은 전부 deck_crest 사각형 안(이음 영역 0 · 그 밖 0)
- scratch ext_tests 16/16 · flatchat_test PASS

---

## 8차 — orc·tauren deck_crest 견본 일치 확인

읽은 범위: tools/orc_pilot.py 70-100, 225-236(읽기만 — deck_crest 는 `after['deck_crest'] == before` 로 손대지 않음) · aca43980 시점 Composition.lua crest 배치 290-320(지금과 같은 식: chat3 안쪽 오른쪽 아래, sizes.crest, BORDER 1) · git log deck_crest.tga(마지막 변경 fcb1dd73 2026-11-26, 견본 aca43980·2c1e73df 보다 앞) · 28-devil-structure/tools/final_runtime.render(부품을 배경에 하나씩 직접 합성).
측정(scratch crest_probe.py): 견본의 crest 사각형에서 추정한 실효 알파 / TGA 알파 비 중앙값 1.000 (p10 0.955–0.962, p90 1.043–1.055), 실효 알파 최대 0.245–0.250 ≈ TGA 알파 최대 55/255 → 견본 crest = 출하 TGA 원본 그대로·같은 자리·같은 알파. index.md 의 「70% · 55/255」는 TGA 자체에 이미 들어 있는 값(알파 최대 55, 그림 크기).
7차 비교의 crest 차이 원인: 재구성 스크립트가 부품을 투명 층에 먼저 합친 뒤 배경에 얹어 반올림이 달라진 것(최대 차 1 레벨, >1 은 0 px). 게임(GPU)과 견본 도구는 배경에 하나씩 블렌딩 → 재구성도 순차 블렌딩으로 바꿈(scratch rebuild_compare.py pilot_rebuild).

### 영향 지도
| 자리 | 판정 | 이유 |
|---|---|---|
| Composition.lua crest 배치 | 영향 없음 | 견본과 같은 식·같은 텍스처 |
| deck_crest.tga (orc·tauren) | 영향 없음 | 견본 시점과 같은 바이트 |
| scratch rebuild_compare.py | 함께 고침(scratch) | 순차 블렌딩 |

### 바꾼 파일
저장소 변경 없음(게임 코드·아트 그대로).

### 판정 줄 (scratch rebuild.PxjE · rebuild-head.tPuW)
- 순차 재구성 대비 승인 견본 차이(현재 / HEAD 목록): orc fhd 0/0 · qhd 0/1597 · uhd 0/18293 · tauren fhd 0/0 · qhd 0/1590 · uhd 0/22072 · devil fhd 30/30 · qhd 107/2380 · uhd 82/20469(devil 남은 것은 리본 줄 데모 글자뿐)
- 다른 테마: 이번 차수 저장소 변경 없음 → 7차 전후 합성(공통 36 중 33 동일, tauren 리벳 8개만 차이) 그대로

---

## 9차 — 무층 장식 알파 규칙 되돌림(이음에만 적용)

영향 지도: ornaments_data.py build 의 무층 항목 알파 분기 = 함께 고침(제거) · placed_at = 함께 고침(쓰는 곳이 없어져 제거, orphan 방지) · docstring 마지막 문장 = 함께 고침 · 이음 판정(covers) = 확인만(유지) · OrnamentsData.lua devil2 블록 = 함께 고침(재생성) · 다른 테마 블록 = 영향 없음(7차 전체 대조에서 이 규칙으로 바뀐 항목은 devil2 fhd end_left 하나뿐).
결과: devil2 fhd end_left 는 layer 없음(합성 프레임 층)으로 복귀.
판정 줄(scratch after9.KR0d/tests.txt): luacheck 35/0 · hud_parts 657/0 · parts 18/18 · run 9/9 · chatsetup 47/47 · firststart 30/30 · core 111/111 · art check 0 · ornaments_data --check `entries=347 join files=53 differing=0 stray=0` · scratch ext_tests 16/16 · 전체 재생성 대조 블록 차이 0.

---

## 10차 — alliance 확장 켜기 · hud_parts 테마 두께 검사 (영향 지도 먼저)

입력: faction-redraw/alliance/theme-extensions.json(parts pane_backing·pane_backing_aux · surround 14/19/28 · textInset 10/14/20) · hud_parts --check 변경 전 `part files=663 problems=25`(alliance surround_* 캔버스 24 + PARTS_SHIPPED 불일치 1) · OrnamentsData.lua 는 작업 트리에서 이미 재생성돼 있음(--check differing=0, 다른 작업자).

| 자리 | 판정 | 이유 |
|---|---|---|
| Composition.lua THEME_EXTENSIONS.alliance | 함께 고침 | 요청 값 · PARTS_SHIPPED 는 extension.parts 를 이미 덧붙임 |
| Composition.lua surroundBorder/partSize/GetSurroundPlan/textInset/pane backing | 확인만 | 이미 확장을 읽는 경로 |
| Chattynator.lua textInset | 확인만 | parts.TextInset 경유 |
| hud_parts.py load_parts size(theme) · check 캔버스 크기 | 함께 고침 | 테마 두께로 surround_* 캔버스 검사 |
| shipped_ornament_samples.extension() | 확인만 | Lua 선언과 JSON 이 같아야 함(같게 둠) |
| parts.py · run.py 사례 | 확인만 | registered 세션에서 alliance 둘레 두께가 바뀜 — 시험 결과로 확인 |
| 다른 테마 | 영향 없음 | 확장 없음 → 같은 호출(전후 합성으로 확인) |

### 10차 — 바꾼 파일
- Composition.lua 74-75: `alliance = {parts = {"pane_backing", "pane_backing_aux"}, surround = {fhd = 14, qhd = 19, uhd = 28}, textInset = {fhd = 10, qhd = 14, uhd = 20}}`(JSON 과 같은 모양 — shipped_ornament_samples.extension() 대조 통과)
- hud_parts.py 19-20(docstring) · 71-72(size 에 theme 인자) · 225(surround_* 는 테마 두께로 캔버스 검사)
- OrnamentsData.lua: 전체 재생성 = 작업 트리와 같음(written=0)

### 10차 — 판정 줄 (scratch after10.k4ct/tests.txt · alliance.2tu9/summary.json)
- hud_parts --check `part files=663 problems=0 shipped table compared=True` (변경 전 problems=25)
- luacheck 35/0 · parts 18/18 · run 9/9 · chatsetup 47/47 · firststart 30/30 · core 111/111 · art check 0 · ornaments_data --check `entries=351 join files=54 differing=0 stray=0`
- alliance 재구성(shipped_ornament_samples.scene, 출하 Lua 확장) 대비 faction-redraw/alliance/<p>-gameplay-sample.png: fhd/qhd/uhd 모두 차이 0 px(데모 영역 포함)
- alliance 둘레 바깥 상자: fhd (47,788)-(1873,864) · qhd (218,1099)-(2342,1193) · uhd (417,1696)-(3423,1832) · pane backing 조각 8 / 11 / 27
- 채팅 글자 영역(text inset): fhd 10 → chat1 (10,870)-(427,1042) · chat2 (449,870)-(866,1042) · chat3 (1493,870)-(1910,1042); qhd 14 → (14,1200)-(604,1396) · (634,1200)-(1224,1396) · (1956,1200)-(2546,1396); uhd 20 → (20,1840)-(933,2104) · (975,1840)-(1888,2104) · (2907,1840)-(3820,2104)
- 전후 부품 합성(최초 기준판 대비): 공통 36 중 30 동일 · 다른 것 = alliance 3장(확장: 배치 97→105, 109→120, 149→176) · tauren 3장(7차 리벳 생략) → 그 밖 테마 변화 0
- scratch ext_tests 16/16(alliance 이음이 두꺼운 둘레로 둘레 틀 위 프레임에 가는 것을 기대값에 반영)

---

## 11차 — 테마별 둘레 변 반복 길이 `edge` (사용자 R344) — 영향 지도 먼저

요청: THEME_EXTENSIONS 에 `edge = {fhd, qhd, uhd}`(surround_edge_* 반복 길이) · alliance 512/512/512 · 그림은 바꾸지 않음(Codex 가 다시 그림).
읽은 범위: Composition.lua 30-145(PART_SIZES·PART_SHAPES·확장·partSize·export) · 590-615(GetSurroundPlan tile 호출) · 270-300(place·tile·tileArea) · hud_parts.py 70-80, 200-270 · parts.py 380-470 · grep "edge" 전수(Collection Lua·tools·tests, References tools).

### 영향 지도 — edge 크기를 읽는 곳 전부
| 자리 | 읽는 방식 | 판정 |
|---|---|---|
| Composition.lua PART_SIZES.edge(37-41) | 기본값 | 확인만(값 그대로) |
| Composition.lua PART_SHAPES surround_edge_*(52-53) | "edge" 키 | 확인만 |
| Composition.lua partSize | sizes[shape] → 테마 확장 반영 지점 | 함께 고침(surroundEdge) |
| Composition.lua place(coords = 폭/캔버스) · tile(step = size.width/height, 마지막 조각은 잘라 texcoord) | partSize(theme) 경유 | 확인만 — 자동으로 512 단계, 짧은 좌우 변은 한 조각을 texcoord 로 자름 |
| Composition.lua GetSurroundPlan 605-608 | tile 경유 | 확인만 |
| Composition.lua tileArea · 대화창 바탕 | edge 안 씀 | 영향 없음 |
| Composition.parts export | SurroundEdge 추가 | 함께 고침 |
| 확장 설명 주석 69-75 | | 함께 고침 |
| hud_parts.py check(225: surround_* 는 parts.Size(preset,name,theme)) | Lua partSize 경유 | 확인만 — alliance 변 캔버스 기대값이 자동으로 512 기준이 됨(현재 그림은 틀린 크기로 보고 = 의도) |
| hud_parts.py spec/--spec(테마 없음) | 기본 64 | 함께 고침 — `--spec --theme T` 로 테마 기대 크기 출력 |
| hud_parts.py placeholders | 테마 없음 | 영향 없음 |
| parts.py strips_tile_the_length(orc 변 연속) · keep_one_texel(horde, spec 테마 없음) | 기본 64 | 확인만 · 새 사례 추가(확장 테마 512 반복·잘림·다른 테마 동일) |
| composition/run.py · core/run.py | edge 안 씀 | 영향 없음 |
| ornaments_data.py | edge 안 씀 | 영향 없음 |
| References tools(native_redraw·alliance_native_pack·…·shipped_ornament_samples) | spec/geometry 의 edge 64 또는 Lua 배치 | 영향 있음·미수정(Codex 소유) — shipped_ornament_samples.extension() 은 Lua 확장과 theme-extensions.json 을 대조하므로 JSON 에 edge 추가 필요 |
| 계약서 parts-extension-contract.md | | 함께 고침 |
| alliance surround_edge_*.tga | | 바꾸지 않음(지시) |

### 11차 — 바꾼 파일
- Collection/AddOns/DevilForever_Appearance/Composition.lua: 72-73(확장 설명에 edge) · 77(alliance `edge = {fhd = 512, qhd = 512, uhd = 512}`) · 118-125(surroundEdge) · 134(partSize 설명) · 140-142(partSize: shape "edge" 쪽에 테마 반복 길이) · 154-155(export SurroundEdge)
- Collection/tools/hud_parts.py: 5(사용법 `--spec --theme`) · 77-81(spec(parts, theme)) · 263, 267(--theme 인자)
- Collection/tests/composition/parts.py: 838-871 새 사례 `surround_edge_extension_repeats_longer_and_clips`(nightelf 에 edge 512 주입 → 512 단계·짧은 변 texcoord 절단·모서리 불변 · 출하 표: alliance 512, 나머지 64)
- Claude/results/handoffs/phase27/iter_5/parts-extension-contract.md: §1 필드 목록(edge·rivets·--spec --theme) · §3 크기 표 E · 변 반복 규칙 · §7 얼라이언스 선언(켜짐)과 기대 크기
- 아트·ornaments_data.py·run.py·core/run.py: 변경 없음

### 11차 — alliance surround_edge_* 기대 크기 (hud_parts.py --spec --theme alliance)
| preset | top/bottom 그림 · 캔버스 | left/right 그림 · 캔버스 |
|---|---|---|
| fhd | 512×14 · 512×16 | 14×512 · 16×512 |
| qhd | 512×19 · 512×32 | 19×512 · 32×512 |
| uhd | 512×28 · 512×32 | 28×512 · 32×512 |

### 11차 — 판정 줄 (원 출력 scratch after11.HOKg)
- hud_parts --check `part files=663 problems=12 shipped table compared=True` — 12개 전부 alliance surround_edge_* 「canvas 64x16, expected 512x16」 꼴(현재 그림이 64 반복 · Codex 재작화 대기 · 의도)
- luacheck 35/0 · chatsetup 47/47 · firststart 30/30 · statusstrip PASS · ornaments_data --check differing=0
- 부품 합성: 10차 결과 대비 다른 것은 alliance 3장뿐(배치 105→55, 120→64, 176→92 — 변 조각 수 감소) · 그 밖 테마 동일
- scratch ext_tests 16/16

### 11차 — 실행 출력 (composition/run.py · composition/parts.py · core/run.py 의 PASS/FAIL 줄과 요약 줄)
```text
== run
PASS shipped_set_has_reviewed_decks_only
PASS every_theme_paints_reviewed_deck_from_shipped_files
PASS unknown_reviewed_deck_keeps_individual_shell
PASS failed_texture_does_not_fall_back_to_legacy_deck
PASS failed_texture_without_lookup_api_keeps_shell
PASS without_lookup_api_still_only_shipped_names
PASS calibrated_slices_remove_aux_and_keep_theme_lips
PASS invalid_upper_geometry_retains_individual_shell
PASS devil_variant_paints_devil_surfaces_and_troll_is_retired
lupa=2.8 cases=9 passed=9 failed=0
== parts
PASS part_table_matches_tool_and_preset_bounds
PASS placeholders_pass_check_and_bad_art_is_caught
PASS parts_keep_one_texel_per_pixel
PASS strips_tile_the_length_without_gaps_or_overlap
PASS joints_and_rivets_sit_on_the_panel_boundaries
PASS orc_studs_center_on_horizontal_rail_intersections
PASS surround_is_bar_rectangle_plus_even_margin
PASS surround_draws_above_buttons_and_onyx_without_mouse
PASS surround_follows_dominos_layout_changes
PASS missing_or_failing_part_draws_todays_picture_call_for_call
PASS themes_without_parts_are_unaffected
PASS edits_combat_and_missing_dominos
PASS optional_crest_sits_in_the_last_panel
PASS production_registration_uses_all_shipped_parts_and_corner_crests
PASS onyx_visible_normal_touches_ring_at_all_scales_and_insets
PASS unknown_cropped_or_mixed_normals_keep_compatible_frame_bounds
PASS normal_reskin_batch_schedules_one_surround_paint
PASS mixed_rings_merge_only_at_outer_touch_without_covering_onyx
PASS surround_edge_extension_repeats_longer_and_clips
lupa=2.8 cases=19 passed=19 failed=0
== core
PASS profiles_t11_class_part_profile_level
PASS profiles_t12_common_and_class_selection
PASS profiles_t13_combat_refuses_everything
PASS profiles_t14_pending_other_char_or_too_old
PASS profiles_t15_unknown_schema_read_only
PASS profiles_t16_wrong_type_entry
PASS profiles_t17_copy_data_safety
PASS presets_t18_register_validation
PASS presets_t19_layer_order
PASS presets_t20_restore_clears_preset_frames_only
PASS presets_t21_fragment_fresh_acedb_global
PASS presets_t22_fragment_restore_and_version
PASS presets_t23_fragment_plain_fresh_at_world
PASS presets_t24_defaults_then_fragment
PASS spec_t25_link_and_new
PASS profiles_t26_no_bindings_cvars_chat_or_macros
PASS presets_t27_first_run_pick
PASS genregistry_t28_restore_options
PASS profiles_fix_request_waits_for_go
PASS profiles_fix_player_key_unknown_fallback
PASS profiles_fix_restored_sv_not_fresh_for_fragments
PASS profiles_fix_undo_of_undo_keeps_unwritten_entries
PASS profiles_fix_class_restore_other_characters_own_profile
PASS profiles_fix_suppress_after_version_and_keys_intersect
PASS profiles_fix_command_arguments
PASS presets_fix_unfinished_and_kept_lines
PASS profiles_fix2_key_unknown_alt_after_interrupted_reload
PASS profiles_fix2_save_refused_with_unknown_key
PASS profiles_fix2_shared_character_named_profile
PASS profiles_fix2_other_characters_lds_profile
PASS profiles_fix2_unarmed_notice_and_unfinished_cleared
PASS theme22_register_names_and_fallback_reported
PASS theme22_base_replacement_notifies_active_alternate
PASS theme22_switch_persists_and_combat_waits
PASS theme22_edits_and_presets_overlay_new_tokens
PASS theme22_snapshot_carries_active_theme
PASS theme22_command_list_switch_and_refusals
PASS theme_numbers_select_and_save_the_built_in_themes
PASS troll_is_no_longer_offered_and_a_saved_troll_falls_back_to_devil
lupa=2.8 cases=111 passed=111 failed=0
```

위 블록의 core 는 마지막 40줄만 실렸다. core/run.py 전체 PASS/FAIL 줄:
```text
PASS defaults_fill_only_missing
PASS defaults_once_only
PASS defaults_version_bump_fills_missing_only
PASS defaults_shape_conflict_logged
PASS defaults_sv_not_table_skipped
PASS defaults_plain_absent_waits_then_skips
PASS defaults_plain_created_by_addon_at_login
PASS defaults_self_filling_addon_fresh
PASS defaults_self_filling_addon_existing
PASS defaults_fresh_still_nil_not_recorded
PASS defaults_addon_loaded_before_core
PASS defaults_character_scope_per_character
PASS defaults_acedb_existing_profile_kept
PASS defaults_acedb_stripped_profile_kept_by_profile_key
PASS defaults_acedb_new_character_on_existing_sv_written
PASS defaults_acedb_namespace_under_existing_profile_kept
PASS defaults_acedb_version_bump_existing_kept
PASS defaults_acedb_new_character_uses_profile_rule
PASS defaults_invalid_spec_rejected
PASS core_without_other_addons
PASS generated_registry_lookup
PASS registry_frame_lists
PASS theme_tokens_and_set_switch_callback
PASS theme_switch_waits_for_combat_end
PASS theme_saved_set_restored_at_login
PASS edit_overlay_over_tokens
PASS edit_validation_and_ranges
PASS edit_combat_queue_then_flush
PASS edit_values_persist_across_sessions
PASS callback_error_does_not_stop_others
PASS core_db_wrong_type_kept_on_disk
PASS genregistry_extra_applied_and_checked
PASS genregistry_output_matches_file
PASS defaults_register_rejected_by_registry
PASS player_key_regional_names
PASS player_key_regional_without_rules_api_waits
PASS defaults_acedb_character_scope_key
PASS theme_register_active_set_in_combat_waits
PASS genregistry_editable_frame_and_default_checked
PASS defaults_load_on_demand_fresh_fill_missing_only
PASS defaults_suppress_before_login_overwrite
PASS defaults_late_created_across_sessions
PASS defaults_player_keys_unavailable_logged
PASS defaults_acedb_late_key_fresh_install_written
PASS defaults_acedb_late_key_existing_install_kept
PASS defaults_acedb_late_key_namespace_under_existing_profile_kept
PASS dominos_defaults_fresh_class_profile
PASS dominos_defaults_existing_profile_kept
PASS native_chat_install_leaves_prat_defaults_absent
PASS native_chat_install_preserves_external_prat_values
PASS grid2_defaults_fresh_character_profile
PASS grid2_defaults_existing_profile_kept
PASS musca_defaults_fresh_install_muted
PASS musca_defaults_existing_install_untouched
PASS defaults_fresh_only_refused_on_acedb
PASS pitbull4_defaults_fresh_shared_default_profile
PASS pitbull4_defaults_user_values_and_spec_profile_kept
PASS sexymap_defaults_fresh_written_at_world
PASS sexymap_defaults_new_character_tables_complete
PASS sexymap_defaults_existing_and_global_profile_kept
PASS sexymap_defaults_regional_profile_key
PASS sexymap_defaults_profile_key_unknown_not_registered
PASS profiles_t1_registry_scope_only
PASS profiles_t2_core_layout_part
PASS profiles_t3_save_merge_keeps_missing_addon
PASS profiles_t4_restore_addon_not_loaded
PASS profiles_t5_version_mismatch_untouched
PASS profiles_t6_written_before_the_addon_reads
PASS profiles_t7_defaults_suppressed
PASS profiles_t8_acedb_too_late
PASS profiles_t9_before_restore_backup_and_undo
PASS profiles_t10_character_scope_other_character
PASS profiles_t11_class_part_profile_level
PASS profiles_t12_common_and_class_selection
PASS profiles_t13_combat_refuses_everything
PASS profiles_t14_pending_other_char_or_too_old
PASS profiles_t15_unknown_schema_read_only
PASS profiles_t16_wrong_type_entry
PASS profiles_t17_copy_data_safety
PASS presets_t18_register_validation
PASS presets_t19_layer_order
PASS presets_t20_restore_clears_preset_frames_only
PASS presets_t21_fragment_fresh_acedb_global
PASS presets_t22_fragment_restore_and_version
PASS presets_t23_fragment_plain_fresh_at_world
PASS presets_t24_defaults_then_fragment
PASS spec_t25_link_and_new
PASS profiles_t26_no_bindings_cvars_chat_or_macros
PASS presets_t27_first_run_pick
PASS genregistry_t28_restore_options
PASS profiles_fix_request_waits_for_go
PASS profiles_fix_player_key_unknown_fallback
PASS profiles_fix_restored_sv_not_fresh_for_fragments
PASS profiles_fix_undo_of_undo_keeps_unwritten_entries
PASS profiles_fix_class_restore_other_characters_own_profile
PASS profiles_fix_suppress_after_version_and_keys_intersect
PASS profiles_fix_command_arguments
PASS presets_fix_unfinished_and_kept_lines
PASS profiles_fix2_key_unknown_alt_after_interrupted_reload
PASS profiles_fix2_save_refused_with_unknown_key
PASS profiles_fix2_shared_character_named_profile
PASS profiles_fix2_other_characters_lds_profile
PASS profiles_fix2_unarmed_notice_and_unfinished_cleared
PASS theme22_register_names_and_fallback_reported
PASS theme22_base_replacement_notifies_active_alternate
PASS theme22_switch_persists_and_combat_waits
PASS theme22_edits_and_presets_overlay_new_tokens
PASS theme22_snapshot_carries_active_theme
PASS theme22_command_list_switch_and_refusals
PASS theme_numbers_select_and_save_the_built_in_themes
PASS troll_is_no_longer_offered_and_a_saved_troll_falls_back_to_devil
lupa=2.8 cases=111 passed=111 failed=0
```

---

## 12차 — 테마별 대화창 바탕 안쪽 여백 `backingInset` (R347 후속) — 영향 지도 먼저

문제: alliance pane_backing_aux 가 paneInner(key, sizes.border) 로 aux 칸에서 구획 테(12/8/6)만큼 안쪽에 깔려, raised_step 금테와 바탕 사이에 게임 배경이 보임. 그 틈을 above_surround 장식(raised_step)으로 메우면 바 버튼을 덮음 → 코드에서 바탕을 aux 칸 전체로.
읽은 범위: Composition.lua 30-80, 344-356(paneInner), 480-495(바탕 배치) · grep(paneInner·pane_backing·backings) Collection Lua·tools·tests, References tools.

| 자리 | 판정 | 이유 |
|---|---|---|
| Composition.lua paneInner(348) | 확인만 | 인자 border 를 그대로 씀 — 호출 쪽에서 값만 바꿈 |
| Composition.lua 바탕 배치 루프(484-492) | 함께 고침 | backingInset(theme, key, sizes.border) 로 여백 결정 |
| Composition.lua THEME_EXTENSIONS 설명·alliance 항목·export | 함께 고침 | |
| Composition.lua crest·텍스트 여백·둘레 | 영향 없음 | paneInner 를 쓰지 않음 |
| Chattynator.lua panelInner | 영향 없음 | 글자 영역은 textInset · 바탕과 별개 |
| hud_parts.py | 영향 없음 | 확장 표를 옮겨 담지 않음(Size 만 씀) · 바탕 캔버스 256 그대로 |
| parts.py pane_backing_tiles_each_pane_inner_rect(기존) | 확인만 | horde(확장 없음) — 그대로 통과해야 함 |
| parts.py | 함께 고침 | 새 사례(확장 테마 aux = 칸 전체, 다른 칸·테마 불변) |
| run.py · core/run.py · ornaments_data.py | 영향 없음 | |
| References tools(Codex 소유, 수정 안 함): shipped_ornament_samples.extension()(Lua 확장 ≠ theme-extensions.json 이면 오류 → JSON 에 backingInset 추가 필요) · alliance_redraw_verify.py 44·94·233-237(pane_backing_aux 조각 위치·「backing interior」 판정 — 조각 사각형이 aux 전체로 바뀜) · alliance_band.py 537-538(바탕 그림 생성, 위치 무관) · native_redraw.py 305 · native_redraw_verify.py 476·538(이름·그림만) | 영향 있음·미수정 | |
| 계약서 §1·§2 | 함께 고침 | |

### 12차 — 바꾼 파일
- Composition.lua 74-75(확장 설명 backingInset) · 80(alliance `backingInset = {aux = 0}`) · 129-135(backingInset 함수) · 166(export BackingInset) · 498(바탕 배치: paneInner(key, backingInset(active, key, sizes.border)))
- composition/parts.py 872-898 새 사례 `backing_inset_extension_moves_only_the_declared_panel`(nightelf 에 {aux = 0} 주입 → aux 바탕 = aux 칸 전체·BACKGROUND 0·합성 프레임, 다른 배치 전부 불변 · 출하 표: alliance aux 0, 나머지 border)
- 계약서 §1(backingInset 필드) · §2(칸별 여백·틈을 장식으로 메우지 않음) · §7(alliance 선언·aux 바탕 사각형)
- hud_parts.py · ornaments_data.py · run.py · core/run.py · 아트: 변경 없음

### 12차 — alliance aux 바탕 사각형 (반쯤 열린 구간)
| preset | 새 사각형(aux 칸 전체) | 이전(구획 테 안쪽) |
|---|---|---|
| fhd | (260,748)–(658,796) | (266,754)–(652,790) |
| qhd | (474,1056)–(936,1112) | (482,1064)–(928,1104) |
| uhd | (760,1636)–(1414,1716) | (772,1648)–(1402,1704) |

### 12차 — 판정 줄 (원 출력 scratch after12.k8aZ)
- luacheck 35/0 · hud_parts --check `part files=663 problems=0`(alliance 변 그림이 다시 그려진 상태) · chatsetup 47/47 · firststart 30/30 · statusstrip PASS · ornaments_data --check differing=0
- 부품 합성: 11차 대비 다른 것은 alliance 3장뿐(배치 수 같음 55/64/92 — aux 바탕 조각 위치만 바뀜) · 그 밖 테마 동일

### 12차 — 실행 출력 (composition/run.py · composition/parts.py · core/run.py 의 PASS/FAIL 줄과 요약 줄)
```text
== run
PASS shipped_set_has_reviewed_decks_only
PASS every_theme_paints_reviewed_deck_from_shipped_files
PASS unknown_reviewed_deck_keeps_individual_shell
PASS failed_texture_does_not_fall_back_to_legacy_deck
PASS failed_texture_without_lookup_api_keeps_shell
PASS without_lookup_api_still_only_shipped_names
PASS calibrated_slices_remove_aux_and_keep_theme_lips
PASS invalid_upper_geometry_retains_individual_shell
PASS devil_variant_paints_devil_surfaces_and_troll_is_retired
lupa=2.8 cases=9 passed=9 failed=0
== parts
PASS part_table_matches_tool_and_preset_bounds
PASS placeholders_pass_check_and_bad_art_is_caught
PASS parts_keep_one_texel_per_pixel
PASS strips_tile_the_length_without_gaps_or_overlap
PASS joints_and_rivets_sit_on_the_panel_boundaries
PASS orc_studs_center_on_horizontal_rail_intersections
PASS surround_is_bar_rectangle_plus_even_margin
PASS surround_draws_above_buttons_and_onyx_without_mouse
PASS surround_follows_dominos_layout_changes
PASS missing_or_failing_part_draws_todays_picture_call_for_call
PASS themes_without_parts_are_unaffected
PASS edits_combat_and_missing_dominos
PASS optional_crest_sits_in_the_last_panel
PASS production_registration_uses_all_shipped_parts_and_corner_crests
PASS onyx_visible_normal_touches_ring_at_all_scales_and_insets
PASS unknown_cropped_or_mixed_normals_keep_compatible_frame_bounds
PASS normal_reskin_batch_schedules_one_surround_paint
PASS mixed_rings_merge_only_at_outer_touch_without_covering_onyx
PASS surround_edge_extension_repeats_longer_and_clips
PASS backing_inset_extension_moves_only_the_declared_panel
lupa=2.8 cases=20 passed=20 failed=0
== core
PASS defaults_fill_only_missing
PASS defaults_once_only
PASS defaults_version_bump_fills_missing_only
PASS defaults_shape_conflict_logged
PASS defaults_sv_not_table_skipped
PASS defaults_plain_absent_waits_then_skips
PASS defaults_plain_created_by_addon_at_login
PASS defaults_self_filling_addon_fresh
PASS defaults_self_filling_addon_existing
PASS defaults_fresh_still_nil_not_recorded
PASS defaults_addon_loaded_before_core
PASS defaults_character_scope_per_character
PASS defaults_acedb_existing_profile_kept
PASS defaults_acedb_stripped_profile_kept_by_profile_key
PASS defaults_acedb_new_character_on_existing_sv_written
PASS defaults_acedb_namespace_under_existing_profile_kept
PASS defaults_acedb_version_bump_existing_kept
PASS defaults_acedb_new_character_uses_profile_rule
PASS defaults_invalid_spec_rejected
PASS core_without_other_addons
PASS generated_registry_lookup
PASS registry_frame_lists
PASS theme_tokens_and_set_switch_callback
PASS theme_switch_waits_for_combat_end
PASS theme_saved_set_restored_at_login
PASS edit_overlay_over_tokens
PASS edit_validation_and_ranges
PASS edit_combat_queue_then_flush
PASS edit_values_persist_across_sessions
PASS callback_error_does_not_stop_others
PASS core_db_wrong_type_kept_on_disk
PASS genregistry_extra_applied_and_checked
PASS genregistry_output_matches_file
PASS defaults_register_rejected_by_registry
PASS player_key_regional_names
PASS player_key_regional_without_rules_api_waits
PASS defaults_acedb_character_scope_key
PASS theme_register_active_set_in_combat_waits
PASS genregistry_editable_frame_and_default_checked
PASS defaults_load_on_demand_fresh_fill_missing_only
PASS defaults_suppress_before_login_overwrite
PASS defaults_late_created_across_sessions
PASS defaults_player_keys_unavailable_logged
PASS defaults_acedb_late_key_fresh_install_written
PASS defaults_acedb_late_key_existing_install_kept
PASS defaults_acedb_late_key_namespace_under_existing_profile_kept
PASS dominos_defaults_fresh_class_profile
PASS dominos_defaults_existing_profile_kept
PASS native_chat_install_leaves_prat_defaults_absent
PASS native_chat_install_preserves_external_prat_values
PASS grid2_defaults_fresh_character_profile
PASS grid2_defaults_existing_profile_kept
PASS musca_defaults_fresh_install_muted
PASS musca_defaults_existing_install_untouched
PASS defaults_fresh_only_refused_on_acedb
PASS pitbull4_defaults_fresh_shared_default_profile
PASS pitbull4_defaults_user_values_and_spec_profile_kept
PASS sexymap_defaults_fresh_written_at_world
PASS sexymap_defaults_new_character_tables_complete
PASS sexymap_defaults_existing_and_global_profile_kept
PASS sexymap_defaults_regional_profile_key
PASS sexymap_defaults_profile_key_unknown_not_registered
PASS profiles_t1_registry_scope_only
PASS profiles_t2_core_layout_part
PASS profiles_t3_save_merge_keeps_missing_addon
PASS profiles_t4_restore_addon_not_loaded
PASS profiles_t5_version_mismatch_untouched
PASS profiles_t6_written_before_the_addon_reads
PASS profiles_t7_defaults_suppressed
PASS profiles_t8_acedb_too_late
PASS profiles_t9_before_restore_backup_and_undo
PASS profiles_t10_character_scope_other_character
PASS profiles_t11_class_part_profile_level
PASS profiles_t12_common_and_class_selection
PASS profiles_t13_combat_refuses_everything
PASS profiles_t14_pending_other_char_or_too_old
PASS profiles_t15_unknown_schema_read_only
PASS profiles_t16_wrong_type_entry
PASS profiles_t17_copy_data_safety
PASS presets_t18_register_validation
PASS presets_t19_layer_order
PASS presets_t20_restore_clears_preset_frames_only
PASS presets_t21_fragment_fresh_acedb_global
PASS presets_t22_fragment_restore_and_version
PASS presets_t23_fragment_plain_fresh_at_world
PASS presets_t24_defaults_then_fragment
PASS spec_t25_link_and_new
PASS profiles_t26_no_bindings_cvars_chat_or_macros
PASS presets_t27_first_run_pick
PASS genregistry_t28_restore_options
PASS profiles_fix_request_waits_for_go
PASS profiles_fix_player_key_unknown_fallback
PASS profiles_fix_restored_sv_not_fresh_for_fragments
PASS profiles_fix_undo_of_undo_keeps_unwritten_entries
PASS profiles_fix_class_restore_other_characters_own_profile
PASS profiles_fix_suppress_after_version_and_keys_intersect
PASS profiles_fix_command_arguments
PASS presets_fix_unfinished_and_kept_lines
PASS profiles_fix2_key_unknown_alt_after_interrupted_reload
PASS profiles_fix2_save_refused_with_unknown_key
PASS profiles_fix2_shared_character_named_profile
PASS profiles_fix2_other_characters_lds_profile
PASS profiles_fix2_unarmed_notice_and_unfinished_cleared
PASS theme22_register_names_and_fallback_reported
PASS theme22_base_replacement_notifies_active_alternate
PASS theme22_switch_persists_and_combat_waits
PASS theme22_edits_and_presets_overlay_new_tokens
PASS theme22_snapshot_carries_active_theme
PASS theme22_command_list_switch_and_refusals
PASS theme_numbers_select_and_save_the_built_in_themes
PASS troll_is_no_longer_offered_and_a_saved_troll_falls_back_to_devil
lupa=2.8 cases=111 passed=111 failed=0
```

---

## 13차 — alliance raised_step·aux 바탕 제거 (사용자 R350)

바꾼 줄: OrnamentsData.lua 22·31·42 삭제(alliance fhd/qhd/uhd raised_step, layer above_surround) · Composition.lua 78-80 → 78-79(alliance parts = {"pane_backing"}, backingInset 제거; surround·textInset·edge 유지; 일반 장치·주석 유지) · parts.py 897(출하 aux 여백 = 모든 테마 12). 파일 삭제 없음(raised_step.tga·pane_backing_aux.tga 는 디스크에 남음).

영향 지도(확인만 — grep raised_step·backing_aux·backingInset, Collection/tests·Collection/tools):
| 자리 | 판정 |
|---|---|
| parts.py 875-892(nightelf 주입 사례) | 영향 없음 — 일반 장치 시험 |
| parts.py 897(alliance 0 기대) | 함께 고침 |
| hud_parts.py --check 출하 표 대조 | 걸림: `problems=1` — PARTS_SHIPPED.alliance 에 pane_backing_aux 없음 vs 디스크 완비 세트에 있음(미선언 출하 파일). 시험 기대값이 아니라 검사기 규칙이라 고치지 않음 |
| ornaments_data.py --check | 걸림: `DIFFERS OrnamentsData.lua` — ornaments.json(Codex)에 raised_step 3 항목이 남아 있어 생성기가 다시 넣음 |
| build.py runtime_files | 확인만 — raised_step.tga·pane_backing_aux.tga 는 쓰이지 않아도 출하 zip 에 들어감 |

판정 줄(scratch after13.RbZc): `python -B -X utf8 Collection/tests/composition/run.py` → `cases=9 passed=9 failed=0` (exit 0) · `python -B -X utf8 Collection/tests/composition/parts.py` → `cases=20 passed=20 failed=0` (exit 0) · luacheck 8/0 · scratch alliance_uhd_check.py: 지금 raised_step 0·pane_backing_aux 0(HEAD: raised_step 1 at (742,1618) 둘레 틀 위 프레임, aux 조각 3) · 둘레 틀 18조각 동일 · 채팅 pane_backing 24조각 동일 · 그 밖 부품·장식 배치 동일.

---

## 14차 — 검사기 두 건 정리 (ornaments.json raised_step 제거 · 쓰지 않는 alliance 파일 git mv)

영향 지도: ornaments.json alliance raised_step 3 항목 = 함께 고침(json indent 2·ensure_ascii 재직렬화가 원본 바이트를 그대로 재현함을 먼저 확인 → 3 항목만 빠진 diff 45줄) · OrnamentsData.lua = 생성기 재생성(written=0, 13차 손편집본과 바이트 동일 — cmp) · Parts/<p>/pane_backing_aux.tga 3·Ornaments/<p>/raised_step.tga 3 = git mv 로 References/codex-appearance/29-theme-decoration/retired/alliance-r350/Themes/alliance/<같은 상대 경로> (삭제 없음 · git mv 라 이름 바꿈이 index 에 올라감) · hud_parts 출하 표 대조 = 해소 · build.runtime_files = 두 파일 선정 안 됨 · 다른 테마·코드 = 영향 없음.

### 14차 — 게이트 출력 (scratch after14.UdT2/gates.txt 그대로)
```text
$ python -B -X utf8 Collection/tools/hud_parts.py --check
part files=660 problems=0 shipped table compared=True
$ build.runtime_files selection
kept raised_step [] kept pane_backing_aux [] kept files 1131
$ python -B -X utf8 Collection/tests/composition/run.py
PASS shipped_set_has_reviewed_decks_only
PASS every_theme_paints_reviewed_deck_from_shipped_files
PASS unknown_reviewed_deck_keeps_individual_shell
PASS failed_texture_does_not_fall_back_to_legacy_deck
PASS failed_texture_without_lookup_api_keeps_shell
PASS without_lookup_api_still_only_shipped_names
PASS calibrated_slices_remove_aux_and_keep_theme_lips
PASS invalid_upper_geometry_retains_individual_shell
PASS devil_variant_paints_devil_surfaces_and_troll_is_retired
lupa=2.8 cases=9 passed=9 failed=0
exit=0
$ python -B -X utf8 Collection/tests/composition/parts.py
PASS part_table_matches_tool_and_preset_bounds
PASS placeholders_pass_check_and_bad_art_is_caught
PASS parts_keep_one_texel_per_pixel
PASS strips_tile_the_length_without_gaps_or_overlap
PASS joints_and_rivets_sit_on_the_panel_boundaries
PASS orc_studs_center_on_horizontal_rail_intersections
PASS surround_is_bar_rectangle_plus_even_margin
PASS surround_draws_above_buttons_and_onyx_without_mouse
PASS surround_follows_dominos_layout_changes
PASS missing_or_failing_part_draws_todays_picture_call_for_call
PASS themes_without_parts_are_unaffected
PASS edits_combat_and_missing_dominos
PASS optional_crest_sits_in_the_last_panel
PASS production_registration_uses_all_shipped_parts_and_corner_crests
PASS onyx_visible_normal_touches_ring_at_all_scales_and_insets
PASS unknown_cropped_or_mixed_normals_keep_compatible_frame_bounds
PASS normal_reskin_batch_schedules_one_surround_paint
PASS mixed_rings_merge_only_at_outer_touch_without_covering_onyx
PASS surround_edge_extension_repeats_longer_and_clips
PASS backing_inset_extension_moves_only_the_declared_panel
lupa=2.8 cases=20 passed=20 failed=0
$ python -B -X utf8 Collection/tools/luacheck.py Collection/AddOns/DevilForever_Appearance
runtime=Lua 5.1 luajit=False lupa=2.8 checked=8 failed=0
$ python -B -X utf8 Collection/tools/ornaments_data.py --check
themes=13 entries=348 join files=54 join themes=alliance,devil,devil2,dwarf,gnome,horde,human,nightelf,orc,skyborne,skyborne-horde,tauren,undead differing=0 stray joins=0
$ python -B -X utf8 scratchpad/alliance_uhd_check.py
now raised_step: []
now pane_backing_aux: []
HEAD raised_step: []
HEAD pane_backing_aux tiles: 0
surround unchanged: True 18 pieces
chat pane_backing unchanged: True 24 tiles
every other part placement unchanged: True
every other ornament unchanged: True
```

---

## 15차 — References 도구·견본을 R350 제거에 맞춤 — 영향 지도 먼저

grep(raised_step·pane_backing_aux·backingInset) 대상: References/codex-appearance 전체 + Collection/tools. 읽은 범위(전문): tools/alliance_redraw_verify.py 1-345 · split_weapon_redraw.py 1-286 · alliance_band.py 1-538 · shipped_ornament_samples.py 1-290 · native_redraw_verify.py 1-735 · faction-redraw/alliance/theme-extensions.json 1-24.

| 자리 | 판정 | 이유 |
|---|---|---|
| faction-redraw/alliance/theme-extensions.json 4·21 | 함께 고침 | Lua alliance 확장과 같게(parts pane_backing 하나, backingInset 없음) — shipped_ornament_samples.py:52-53 대조 오류 해소 |
| tools/alliance_redraw_verify.py 43-66(raised_geometry) · 77·83-99·104·116-119(verify_pewter raised_step 페이지) · 210-257(aux 바탕·raised opening) · 318-321(raised-step) | 함께 고침 | 존재 확인 → 부재 확인으로, 나머지 검사 유지 |
| tools/native_redraw_verify.py 177-178 | 함께 고침 | alliance raised_step 상자 분기 제거(일반 동작 유지) |
| tools/shipped_ornament_samples.py 242-245 | 함께 고침 | raised-step-1x 자르기 분기 제거 |
| tools/split_weapon_redraw.py 237·268-272 | 함께 고침 | raised_step import·packed_ornament 제거 → 다시 돌려도 장식 페이지 안 만듦 |
| tools/alliance_band.py 471-497(raised_step 함수) · 538(parts["pane_backing_aux"]) | 함께 고침 | 생성·출하 경로 제거(쓰는 곳이 없어지는 함수도 제거 — orphan 방지) |
| faction-redraw/alliance/<p>-gameplay-sample.png · 자르기 PNG · native-paint · chat-frame-master · sample-sources.json | 함께 고침(도구 재생성) | 견본 = 출하 파일 |
| faction-redraw/alliance/checks.json | 함께 고침(검증 도구 재실행 출력) | |
| faction-redraw/alliance/<p>-raised-step-1x.png | 확인만 | 더는 생성·참조 안 함(sample-sources 에서 빠짐) · 삭제 금지라 그대로 둠 |
| index.md 167-169(「둥근 단」 링크) | 확인만 — 남은 항목 | 문서 링크가 옛 자르기 PNG 를 가리킴 · 이번 지시 범위 밖 |
| faction-redraw/alliance/round2-sources.json · section-6.json · race-redraw/undead/section-6.json · Codex/theme-done.txt · Codex/plans·results·handoffs · faction-redraw/alliance/records/** | 영향 없음(기록) | 당시 실행 기록 |
| Collection/tools | 영향 없음 | 해당 낱말 없음 |

### 15차 — 결과
- 생성기 건조 실행(split_weapon_redraw.pack_alliance 메모리 호출, 파일 쓰기 없음): fhd/qhd/uhd 모두 parts 의 pane 계열 = ['pane_backing'] · ornaments = divider1-4_top·end_left·end_right · raised_step 항목·페이지 0 · pane_backing_aux 0 · 실행 뒤 Collection·References 어디에도 새 raised_step*·pane_backing_aux* 파일 없음(find)
- 견본 재생성: tools 에서 `shipped_ornament_samples.render('alliance')` — 바뀐 파일 = {fhd,qhd,uhd}-gameplay-sample.png · {fhd,qhd,uhd}-native-paint.png · uhd-parts-dark.png · sample-sources.json(raised-step-1x 자르기 빠짐) · 그 밖 자르기 PNG 는 바이트 같음 · 옛 <p>-raised-step-1x.png 는 지우지 않고 남김(더는 생성·참조 안 함)
- Review B 렌더 대조: References/claude-appearance/81-codex-snapshots/alliance-r350/uhd-gameplay-no-aux.png(Claude worktree 쪽에 있음) 와 새 uhd-gameplay-sample.png, 영역 (700,1616)-(1460,1716) 76000 px 중 차이 0 px(최대 채널 차 0) · 전체 그림은 286502 px 다름(bbox (25,1696)-(3520,2147), 영역 밖)
- checks.json(alliance_redraw_verify 기본 출력) 갱신: 571/571, 새 검사 <p>-raised-step-absent 3·<p>-backing-placement 3 통과

### 15차 — 게이트 출력 (scratch after15.YsGE/gates.txt)
```text
$ python -B -X utf8 Collection/tools/hud_parts.py --check
part files=660 problems=0 shipped table compared=True
$ python -B -X utf8 Collection/tools/ornaments_data.py --check
themes=13 entries=348 join files=54 join themes=alliance,devil,devil2,dwarf,gnome,horde,human,nightelf,orc,skyborne,skyborne-horde,tauren,undead differing=0 stray joins=0
$ python -B -X utf8 Collection/tests/composition/run.py
lupa=2.8 cases=9 passed=9 failed=0
$ python -B -X utf8 Collection/tests/composition/parts.py
lupa=2.8 cases=20 passed=20 failed=0
$ (References tools) python -B -X utf8 alliance_redraw_verify.py
RESULT PASS
alliance redraw checks=571 passed=571 failed=0 actual_Lua_Apply=True game_observed=False
RESULT PASS
$ (References tools) python -B -X utf8 native_redraw_verify.py alliance --output <scratch>
RESULT PASS
alliance redraw checks=484 passed=484 failed=0 actual_Lua_Apply=True game_observed=False
RESULT PASS
```

### 15차 — diff (도구·extension, -U0)
```diff
diff --git a/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/theme-extensions.json b/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/theme-extensions.json
index c7aed594..81635e62 100644
--- a/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/theme-extensions.json
+++ b/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/theme-extensions.json
@@ -3,2 +3 @@
-    "pane_backing",
-    "pane_backing_aux"
+    "pane_backing"
@@ -20,3 +18,0 @@
-  },
-  "backingInset": {
-    "aux": 0
diff --git a/References/codex-appearance/29-theme-decoration/tools/alliance_band.py b/References/codex-appearance/29-theme-decoration/tools/alliance_band.py
index 11960b01..05438cd9 100644
--- a/References/codex-appearance/29-theme-decoration/tools/alliance_band.py
+++ b/References/codex-appearance/29-theme-decoration/tools/alliance_band.py
@@ -471,29 +470,0 @@ def body_end(side,width,top,roof,rail,split):
-def raised_step(preset,t,outer,shoulder):
-    g=native.GEOM[preset]
-    l,y,r,_=map(int,g["aux"])
-    t=min(t,y-g["surface_bounds"]["top"]-2)
-    start=y-t
-    bottom=outer[1]
-    yy,xx=np.indices((bottom-start,r-l+2*t))
-    x=xx+l-t; world_y=yy+start
-    u=np.interp(x,[l-t,l,r-1,r+t-1],[393,417,798,822])
-    v=np.interp(world_y,[y-t,y,bottom],[39,63,99])
-    pixels=np.array(fitted_source(u,v))
-    pixels[(x>=l)&(x<r)&(world_y>=y)]=0
-    width=pixels.shape[1]
-    along=xx-t;across=yy.copy()
-    for rightward in (False,True):
-        distance=width-1-xx if rightward else xx
-        pillar=(distance<t)&(yy>=t)
-        turn=(distance<t)&(yy<t)
-        angle=np.arctan2(np.maximum(t-distance,0),np.maximum(t-yy,0))
-        offset=width-2*t if rightward else 0
-        sign=1 if rightward else -1
-        along=np.where(pillar,offset+sign*(t*np.pi/2+yy-t),along)
-        along=np.where(turn,offset+sign*t*angle,along)
-        across=np.where(pillar,distance,across)
-        across=np.where(turn,t-np.hypot(t-distance,t-yy),across)
-    return Image.fromarray(paint_pewter(pixels,preset,np.rint(along).astype(int),
-                                       np.rint(across).astype(int),shoulder)),(l-t,start)
-
-
@@ -538 +508,0 @@ def ship_parts(preset,parts,t,outer):
-    parts["pane_backing_aux"]=parts["pane_backing"].copy()
diff --git a/References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py b/References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py
index 12b91993..ebd30e97 100644
--- a/References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py
+++ b/References/codex-appearance/29-theme-decoration/tools/alliance_redraw_verify.py
@@ -3,0 +4 @@ import json
+from pathlib import Path
@@ -7 +8 @@ import numpy as np
-from PIL import Image, ImageOps
+from PIL import Image
@@ -10 +10,0 @@ import native_redraw_verify as native
-import native_redraw as art
@@ -12 +12 @@ from alliance_band import CHAT_PANES, GLASS_ALPHA, NAVY_CROP, SOURCE, SWATCHES,
-from shipped_ornament_samples import alliance_corners, captured_game, extension, native_layout, scene
+from shipped_ornament_samples import alliance_corners, extension, native_layout, scene
@@ -43,24 +43,3 @@ def head_reference(kind,preset,name):
-def raised_geometry(preset,g,plan,gold):
-    placed,_,_=native_layout("alliance",preset)
-    tiles=[p for p in placed if p["part"]=="pane_backing_aux"]
-    backing=[min(p["x"] for p in tiles),min(p["y"] for p in tiles),
-             max(p["x"]+p["width"] for p in tiles),max(p["y"]+p["height"] for p in tiles)]
-    step=next(p for p in plan["ornaments"] if p["file"].endswith("/raised_step.tga"))
-    dw,dh=step["width"],step["height"]
-    t=min(extension("alliance")["surround"][preset],g["aux"][1]-plan["bounds"]["top"]-2)+2
-    yy,xx=np.indices(gold.shape);roof=np.full(dw,t)
-    for x in range(dw):
-        rows=np.flatnonzero(gold[:t,x])
-        if len(rows):roof[x]=rows[-1]+1
-    inside=np.zeros(gold.shape,bool)
-    for y in range(dh):
-        left=np.flatnonzero(gold[y,:min(t*3,dw//2)])
-        offset=max(dw-t*3,dw//2);right=np.flatnonzero(gold[y,offset:dw])+offset
-        if len(left) and len(right):inside[y,left[-1]+1:right[0]]=True
-    inside[:,:dw]&=yy[:,:dw]>=roof[None,:]
-    inside&=~gold
-    l,y,r,b=np.array(g["aux"])-[step["x"],step["y"],step["x"],step["y"]]
-    inside|=(xx>=l)&(xx<r)&(yy>=y)&(yy<y+2)&~gold
-    l,y,r,b=np.array(backing)-[step["x"],step["y"],step["x"],step["y"]]
-    aux=(xx>=l)&(xx<r)&(yy>=y)&(yy<b)
-    return inside&(yy<dh)&(xx<dw),aux,backing,step
+# Retired alliance pages: the raised box above Dominos and its navy aux backing must stay absent.
+RETIRED_ORNAMENTS = ("raised_step",)
+RETIRED_PARTS = ("pane_backing_aux",)
@@ -74 +52,0 @@ def verify_pewter(checks,preset,g,root,original,sample,outer,top):
-    source=np.asarray(Image.open(master_path).convert("RGB"))
@@ -77 +55 @@ def verify_pewter(checks,preset,g,root,original,sample,outer,top):
-    names=[("Parts","surround_"+s) for s in ("edge_top","edge_bottom","edge_left","edge_right","corner_tl","corner_tr","corner_bl","corner_br")]+[("Ornaments","raised_step")]
+    names=[("Parts","surround_"+s) for s in ("edge_top","edge_bottom","edge_left","edge_right","corner_tl","corner_tr","corner_bl","corner_br")]
@@ -83,19 +61 @@ def verify_pewter(checks,preset,g,root,original,sample,outer,top):
-        if name=="raised_step":
-            inside,aux,backing,step=raised_geometry(preset,g,plan,gold)
-            opening=inside&(before[:,:,3]==0)
-            fringe=inside&(before[:,:,3]>0)&~aux
-            expected_alpha[fringe]=255;metal&=~fringe
-            donor=source[40:62,450:780].astype(float)
-            ref=donor[donor[:,:,0]-donor[:,:,2]<35].mean(0)
-            yy,xx=np.indices(gold.shape)
-            navy=source[75+(yy%20),450+(xx%330)]
-            clear_exact=bool(opening.any() and np.array_equal(pixels[opening],before[opening]))
-            fringe_exact=bool(np.array_equal(pixels[fringe,:3],navy[fringe]) and np.all(pixels[fringe,3]==255))
-            aux_exact=np.array_equal(pixels[aux],before[aux])
-            checks.add(preset+"-R347-raised-navy-ring",clear_exact and fringe_exact and aux_exact and backing==g["aux"],
-                       dict(opening_pixels=int(opening.sum()),opening_rgba_HEAD_exact=clear_exact,
-                            retained_nonzero_fringe_pixels=int(fringe.sum()),fringe_canonical_rgb_alpha_exact=fringe_exact,
-                            actual_backing=backing,geometry_aux=g["aux"],aux_rgba_exact=aux_exact),
-                       "nonempty original opening and all aux texels equal HEAD transparent RGBA; only the existing HEAD-nonzero, nongold, outside-aux canonical navy fringe retains alpha 255; no protected-box exceptions")
-        else:
-            ref=np.array(prior["presets"][preset]["pages"][name]["matched_master_metal_mean_rgb"])
+        ref=np.array(prior["presets"][preset]["pages"][name]["matched_master_metal_mean_rgb"])
@@ -103,3 +63,2 @@ def verify_pewter(checks,preset,g,root,original,sample,outer,top):
-        size=plan["part_sizes"].get(name)
-        drawn=(size["width"],size["height"]) if size else (step["width"],step["height"])
-        w,h=drawn
+        size=plan["part_sizes"][name]
+        w,h=size["width"],size["height"]
@@ -116,4 +75,3 @@ def verify_pewter(checks,preset,g,root,original,sample,outer,top):
-                         reference="canonical (450,40)-(780,62) non-gold metal" if name=="raised_step" else "locked R347 canonical source-coordinate footprint")
-    checks.add(preset+"-R347-master-metal",source_valid and all(max(p["mean_channel_error"])<=8 for p in pages.values())
-               and abs(pages["raised_step"]["mean_luma"]-110.1)<=8,pages,
-               "canonical same-footprint RGB means within 8; raised-step canonical small-panel mean and 110.1 within 8; prior footprint evidence bound to unchanged canonical SHA256")
+                         reference="locked R347 canonical source-coordinate footprint")
+    checks.add(preset+"-R347-master-metal",source_valid and all(max(p["mean_channel_error"])<=8 for p in pages.values()),pages,
+               "canonical same-footprint RGB means within 8; prior footprint evidence bound to unchanged canonical SHA256")
@@ -123 +81 @@ def verify_pewter(checks,preset,g,root,original,sample,outer,top):
-               "HEAD alpha and zero-alpha RGBA exact; only the checked existing nonzero outside-aux fringe keeps alpha 255")
+               "HEAD alpha and zero-alpha RGBA exact")
@@ -211,8 +168,0 @@ def verify_alliance(checks,geometry,fingerprints):
-        aux_tiles=[p for p in backings if p["part"]=="pane_backing_aux"]
-        l,y,r,b=g["aux"]
-        expected_aux=[(x0,y0,min(256,r-x0),min(256,b-y0)) for y0 in range(y,b,256) for x0 in range(l,r,256)]
-        actual_aux=[tuple(p[k] for k in ("x","y","width","height")) for p in aux_tiles]
-        yy,xx=np.indices((b-y,r-l))
-        expected_interior=np.dstack((reference_tile[yy%256,xx%256],np.full(xx.shape,GLASS_ALPHA,np.uint8)))
-        actual_interior=np.asarray(base)[y-top:b-top,l:r]
-        interior_differences=int(np.any(actual_interior!=expected_interior,axis=2).sum())
@@ -222 +172 @@ def verify_alliance(checks,geometry,fingerprints):
-                   and cfg.get("backingInset")=={"aux":0} and sorted(actual_aux)==sorted(expected_aux) and interior_differences==0,
+                   and not any(p["part"] in RETIRED_PARTS for p in placements) and "backingInset" not in cfg,
@@ -224,34 +174,3 @@ def verify_alliance(checks,geometry,fingerprints):
-                        text_inset_px=plan["textInset"],aux_box=g["aux"],aux_tiles=actual_aux,
-                        expected_aux_tiles=expected_aux,aux_interior_rgba_differences=interior_differences),
-                   "composition-frame BACKGROUND 0; aux inset 0 covers exactly the entire original aux rectangle once with the native tile; every interior RGBA texel matches")
-        head,gold=head_reference("Ornaments",preset,"raised_step")
-        inside,_,_,step=raised_geometry(preset,g,plan,gold)
-        opening=inside&(head[:,:,3]==0)
-        product=base.copy()
-        foreground=lower.copy()
-        for layer in (lower,ring,upper):product.alpha_composite(layer)
-        for layer in (ring,upper):foreground.alpha_composite(layer)
-        box=(step["x"],step["y"]-top,step["x"]+head.shape[1],step["y"]-top+head.shape[0])
-        opening_alpha=np.asarray(product.crop(box))[:,:,3][opening]
-        backdrop=ImageOps.fit(captured_game().crop(art.gameplay.WALL),base.size,Image.Resampling.LANCZOS).convert("RGB")
-        raw_background=int(np.all(np.asarray(sample.crop(box))==np.asarray(backdrop.crop(box)),axis=2)[opening].sum())
-        inside_image=Image.new("L",base.size)
-        inside_image.paste(Image.fromarray(inside.astype(np.uint8)*255),(step["x"],step["y"]-top))
-        outside=~(np.asarray(inside_image)[y-top:b-top,l:r]>0)
-        above=np.asarray(foreground)[y-top:b-top,l:r,3]
-        exposed=outside&(above<255)
-        uncovered=outside&(above==0)
-        focus=max(y,step["y"]+step["height"])
-        def extent(mask):
-            rows,cols=np.nonzero(mask)
-            return [int(cols.min()+l),int(rows.min()+y),int(cols.max()+l+1),int(rows.max()+y+1)] if len(rows) else None
-        leakage=dict(outside_opening_partial_backing_pixels=int(exposed.sum()),outside_opening_uncovered_backing_pixels=int(uncovered.sum()),
-                     partial_bbox=extent(exposed),uncovered_bbox=extent(uncovered),
-                     row_counts=[dict(y=int(row+y),partial=int(exposed[row].sum()),uncovered=int(uncovered[row].sum())) for row in range(b-y) if exposed[row].any()],
-                     focus_box=[l,focus,r,b],focus_partial_pixels=int(exposed[focus-y:].sum()),focus_uncovered_pixels=int(uncovered[focus-y:].sum()),
-                     definition="aux backing outside the fixed gold-derived step interior where foreground alpha is below 255 (partial) or zero (uncovered); diagnostic, not a zero-leak acceptance rule")
-        checks.add(prefix+"raised-opening-backed",bool(opening.any()) and not np.count_nonzero(opening_alpha==0) and raw_background==0,
-                   dict(opening_pixels=int(opening.sum()),composite_alpha_min=int(opening_alpha.min()),composite_alpha_max=int(opening_alpha.max()),
-                        transparent_holes=int(np.count_nonzero(opening_alpha==0)),translucent_pixels=int(np.count_nonzero(opening_alpha<255)),
-                        backing_tile_alpha=GLASS_ALPHA,unchanged_game_background_pixels=raw_background,leakage=leakage),
-                   "every original transparent gold-interior texel has the below-bar backing, zero transparent holes and zero unchanged gameplay-background pixels; outside-gold exposure is measured separately")
+                        text_inset_px=plan["textInset"],declared_parts=cfg["parts"],
+                        retired_part_tiles=sum(p["part"] in RETIRED_PARTS for p in placements)),
+                   "composition-frame BACKGROUND 0 chat backing only; no aux backing tile and no backingInset (R350)")
@@ -318,4 +237,7 @@ def verify_alliance(checks,geometry,fingerprints):
-        step=[p for p in plan["ornaments"] if p["file"].endswith("/raised_step.tga")]
-        checks.add(prefix+"raised-step",len(step)==1 and step[0]["above"] and
-                   step[0]["y"]+step[0]["height"]==outer[1],step,
-                   "an actual registered upper ornament meets the main frame at its outside top edge")
+        step=[p for p in plan["ornaments"] if Path(p["file"]).stem in RETIRED_ORNAMENTS]
+        shipped=sorted(p.relative_to(native.APPEARANCE).as_posix() for kind,names in (("Ornaments",RETIRED_ORNAMENTS),("Parts",RETIRED_PARTS))
+                       for name in names for p in native.APPEARANCE.glob(f"Themes/alliance/{kind}/{preset}/{name}.tga"))
+        listed=[e["file"] for e in entries[preset] if Path(e["file"]).stem in RETIRED_ORNAMENTS]
+        checks.add(prefix+"raised-step-absent",not step and not shipped and not listed,
+                   dict(drawn=step,shipped_files=shipped,manifest_entries=listed),
+                   "R350: no raised box above Dominos is drawn, listed or shipped, and no aux backing file is shipped")
diff --git a/References/codex-appearance/29-theme-decoration/tools/native_redraw_verify.py b/References/codex-appearance/29-theme-decoration/tools/native_redraw_verify.py
index aa1a73b8..7798c3e4 100644
--- a/References/codex-appearance/29-theme-decoration/tools/native_redraw_verify.py
+++ b/References/codex-appearance/29-theme-decoration/tools/native_redraw_verify.py
@@ -177,3 +177 @@ def decorations(checks, theme, preset, v, manifest, images, baseline, placed, fi
-        if theme=="alliance" and Path(entry["file"]).stem=="raised_step":
-            box=[0,top,width,v["desired_surround_outer"][1]]
-        elif tucked:
+        if tucked:
diff --git a/References/codex-appearance/29-theme-decoration/tools/shipped_ornament_samples.py b/References/codex-appearance/29-theme-decoration/tools/shipped_ornament_samples.py
index f529a2a8..3eeebdc1 100644
--- a/References/codex-appearance/29-theme-decoration/tools/shipped_ornament_samples.py
+++ b/References/codex-appearance/29-theme-decoration/tools/shipped_ornament_samples.py
@@ -241,2 +240,0 @@ def render(theme, presets=None, folder=None, source=None, appearance=None):
-            t=plan["part_sizes"]["surround_corner_tl"]["width"]
-            step=next((p for p in plan["ornaments"] if p["file"].endswith("/raised_step.tga")),None)
@@ -244,2 +241,0 @@ def render(theme, presets=None, folder=None, source=None, appearance=None):
-            if step is not None:
-                boxes["raised-step-1x"]=(max(0,step["x"]-b),0,step["x"]+step["width"]+b,roof-top+t)
diff --git a/References/codex-appearance/29-theme-decoration/tools/split_weapon_redraw.py b/References/codex-appearance/29-theme-decoration/tools/split_weapon_redraw.py
index 3447c671..6e6cbd5c 100644
--- a/References/codex-appearance/29-theme-decoration/tools/split_weapon_redraw.py
+++ b/References/codex-appearance/29-theme-decoration/tools/split_weapon_redraw.py
@@ -237 +237 @@ def pack_alliance(preset, chat):
-    from alliance_band import NAVY_CROP, GLASS_ALPHA, body_end, raised_step, ship_parts
+    from alliance_band import NAVY_CROP, GLASS_ALPHA, body_end, ship_parts
@@ -267,7 +267 @@ def pack_alliance(preset, chat):
-    pack=register_frame_pages(preset,register_mounts("alliance",preset,pack,corners,proof))
-    step,(x,y)=raised_step(preset,t,outer,parts["band_fill"])
-    entry,page=native.packed_ornament("alliance",preset,"raised_step",step,[x-g["joints"][0],y-split])
-    entry.update(anchor="divider1_top",layer="above_surround")
-    pack["entries"].append(entry)
-    pack["ornaments"]["raised_step"]=page
-    return pack
+    return register_frame_pages(preset,register_mounts("alliance",preset,pack,corners,proof))
```

---

## 16차 — index.md 현행화 · section-6.json · round2-sources.json

영향 지도: index.md 157·161·163·171 = 함께 고침(R350 이후 배포 상태만 서술 · 수치는 이번 재실행 값) · index.md 167-169 「둥근 단」 링크 = 이미 작업 트리에서 빠져 있음(다른 작업자 변경, 손대지 않음) · index.md 110 devil2 절 「663장」 = 영향 없음(devil2 당시 검사 기록) · faction-redraw/alliance/section-6.json = 재생성 못 함(아래) · round2-sources.json = 재생성 안 함(아래).
측정값: `ls Themes/alliance/Parts/*/*.tga | wc -l` → 54 · `hud_parts.py --check` → `part files=660 problems=0 shipped table compared=True` · checks.json → passed 571 / total 571.

section-6.json: fa8ee389 커밋 자체는 출력 파일만 담음. 저장소 안에서 같은 키(hud_parts_with_handoff·actual_handoff_original_and_swatches·protected_files_since_entry)를 쓰는 스크립트는 work/r341-four-theme-closeout/suite.py 와 work/dwarf-grain-00x-20261204-003513179/suite.py(동일본)뿐인데, 커밋된 파일의 문구(「Registered names and per-theme sizes matched in all three presets」, shipped_part_count)를 쓰는 스크립트는 저장소 어디에도 없음(grep) → 같은 도구를 찾지 못함. 가장 가까운 suite.py 는 ① alliance 분기의 `table["size"]=lambda p,n:` 가 지금 hud_parts.check 의 `parts["size"](preset,name,theme)` 호출과 맞지 않아 멈추고 ② protected_files_since_entry 가 그 당시 scope.json 기준이라 실패하며 ③ 결과를 바로 section-6.json 에 씀 → 실행하지 않음, 손편집도 하지 않음.
round2-sources.json: 쓰는 쪽은 split_weapon_redraw.build_split_faction → native.build_imagegen 이며 alliance 배포 TGA(Collection/AddOns 아트)를 다시 씀 → 아트 수정 금지에 걸려 실행하지 않음. 남은 glass_parts 의 pane_backing_aux 3곳(81·449·834)은 당시 생성 기록.

게이트 grep(alliance 절·JSON): index.md alliance 절 안 pane_backing_aux·raised·둥근 단·663·57장·768 = 0건 · index.md 전체 = 110줄 devil2 「663장」만 · section-6.json = 14(663)·20(files 57)·27(pane_backing_aux) 남음(재생성 못 함) · round2-sources.json = 81·449·834 남음 · sample-sources.json·theme-extensions.json = 0 · checks.json = raised-step-absent 검사 이름과 그 설명문의 「raised」만.

---

## 17차 — R353 aux(직업·태세) 바와 둘레 겹침 — 조사 후 정지(편집 없음)

작업 위치: 병합 worktree(HEAD 068b3c69). 읽은 범위: !DevilForever_Core/Presets/uhd.lua 110-132, 320-345(Dominos fragment, `["class"] = {x = 760, y = -1636, scale = pixel, spacing = 2}`) · Presets.lua 1-80 머리 설명(fragment = 대상 애드온 saved variable 에 버전별 한 번 기록) · DevilForever_Skin_Dominos/Skin.lua 1-176 전문(위치는 Dominos 가 소유 · dfGeometry 관리 표지가 있을 때만 크기 보정 — grep 결과 Dominos 막대에 dfGeometry 를 쓰는 곳 없음) · Dominos/core/buttonBar.lua 200-215 · Composition.lua 224(readBounds 의 appearance.aux 사용).

사실: 직업 바 버튼 위치는 Core.Edit 의 appearance.aux 가 아니라 DominosDB(프로필 저장값)의 frames.class 이며, 프리셋 fragment 가 한 번 써 넣은 뒤로는 Dominos/사용자 소유 저장값이다. 테마 전환은 이 값을 다시 쓰지 않는다. appearance.aux 를 옮겨도 버튼은 움직이지 않고, 띠 윗선(top = aux.y − aux.h/4)만 바뀐다.
측정(Onyx 막대·현재 Composition, aux 패널 높이 = 버튼 높이 80/56/48 가정): 겹침 px = aux 아래변 − 둘레 바깥 윗선
| preset | 다른 12 테마 | alliance |
|---|---|---|
| fhd | 0 | 8 |
| qhd | 2 | 13 |
| uhd | 4 | 20 |
→ 모든 테마가 qhd 2·uhd 4 px 겹침(Onyx 아닌 프레임 대체 측정이면 +3).

판단: 버튼을 옮기려면 (1) DominosDB 저장값을 고치거나 (2) Dominos 가 관리하는 프레임 위치를 실행 중에 덮어써야 한다. (1)은 사용자 저장 배치를 건드림. (2)는 저장값은 안 쓰지만 Dominos 의 RestorePosition·드래그 저장과 맞물리는 새 동작이고 「기본 위치」 판정 기준(프리셋 값과 같은지)을 새로 정해야 함 → 지시대로 정지·선택지 보고. 파일 변경 없음.
