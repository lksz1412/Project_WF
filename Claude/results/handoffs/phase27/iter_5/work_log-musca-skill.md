# work_log — Musca Auras 스킬 저작 (A2 writer, 사이드 작업)

날짜: 2026-12-03 · 산출 위치: `C:/Users/lksz1/.claude/skills/skill_LKS_custom_musca-auras/` (새 폴더, git 밖 — 새 파일 생성만) · 커밋 없음.

## 1. 만든 파일

| 파일 | 줄 |
|---|---|
| `SKILL.md` | 68 |
| `references/data-model.md` | 127 |
| `references/triggers.md` | 920 (앞 약 160줄 수기 + 부록 A 기계 추출 prototype 표) |
| `references/conditions-actions.md` | 82 |
| `references/custom-code.md` | 113 |
| `references/forever-differences.md` | 81 |
| `references/import-export.md` | 101 |
| `references/recipes.md` | 541 (recipe 15개) |
| `scripts/wa_codec.py` | 1352 (encode/decode/lint/packs/selftest) |
| `scripts/__pycache__/wa_codec.cpython-312.pyc` | 테스트 중 import 로 생긴 부산물. 작업 중 삭제 금지 규칙에 따라 남김 — 정리는 master 판단 |

기존 파일 수정 없음. 저장소 안에서는 이 work log 하나만 새로 만듦.

## 2. 원천 확보

- zip: `References/forever-addons/MuscaAuras/Musca-Auras-v1.22.0.zip` → 새 임시 폴더 `C:/Users/lksz1/AppData/Local/Temp/claude/5062790c2658c14f/8388d4ac-c731-4687-8ba3-ef876e4d04e3/scratchpad/musca.uXT1/` 에 압축 해제(실행 파일 실행 없음). `SOURCE.txt` 전문 읽음(SHA256·버전·라이선스).
- 프로젝트 사본 대조: `diff -rq` zip 의 `WeakAuras`·`WeakAurasOptions`·`WeakAurasTemplates` vs `Collection/AddOns/` 동명 폴더 → 차이 없음.
- `Collection/AddOns/!DevilForever_Core/Defaults/WeakAuras.lua:1-27` 전문 — 새 설치 시 `WeakAurasSaved.soundsMuted = true`.
- upstream: `https://raw.githubusercontent.com/WeakAuras/WeakAuras2/5.22.0/WeakAuras/<file>` 로 core Lua 63개(트리 API `https://api.github.com/repos/WeakAuras/WeakAuras2/git/trees/5.22.0?recursive=1`, Libs·Locales 제외) → `scratchpad/upstream.QpGM/`.
- wiki raw markdown: `https://raw.githubusercontent.com/wiki/WeakAuras/WeakAuras2/<Page>.md` — Custom-Triggers, Trigger-State-Updater-(TSU), Custom-Code-Blocks, Text-Replacements, API-Documentation, Home, Useful-Snippets, aura_env, Trigger-Types, Dynamic-Information, Custom-Actions, Custom-Dynamic-Group, Triggers-and-Untriggers, Aura-Activation-and-Deactivation, Useful-variables-and-functions-within-WeakAuras, Custom-Options, _Sidebar → `scratchpad/wiki.UXqJ/`. (Aura-Environment, Conditions, Custom-Activation, Custom-Code 페이지 이름은 404.)

## 3. 판단 근거로 읽은 파일·범위 (포트 = `musca.uXT1/`)

전문: `WeakAuras/WeakAuras.toc`, `WeakAuras/CHANGELOG.md`(1-1099), `WeakAuras/Transmission.lua`(1-877), `Libs/LibSerialize/LibSerialize.lua`(1-1233), `WeakAuras/TSUHelpers.lua`(1-187), `WeakAuras/SecretAuraTrigger.lua`(1-369), `WeakAurasOptions/SecretAuraTriggerOptions.lua`(1-450), `WeakAuras/BlizzardAuraDisplay.lua`(1-138), `WeakAuras/BlizzardAuraDisplayTrigger.lua`(1-220), `WeakAuras/ForeverTutorial.lua`(12-45 본문), wiki Custom-Triggers·aura_env·Text-Replacements·TSU 전문.

구간: `Libs/LibDeflate/LibDeflate.lua` 3060-3430 · `Libs/AceSerializer-3.0/AceSerializer-3.0.lua` 1-287(주석 제외 출력) · `WeakAuras.lua` 1-20, 100-120, 870-915, 1395-1460, 3835-3900, 4680-4790, 6340-6600 · `Modernize.lua` 1-30, 2280-2457 · `Types.lua` 50-87, 247-700(포맷 옵션 grep), 1132-1163, 1441, 1484-1493, 1866-1881, 2608-2682, 2758-2770, 3012-3038, 3091-3108, 3363-3367, 3640-3760, 4006-4011, 4101-4106 · `GenericTrigger.lua` 180-346, 538-830, 1835-2080, 3418-3480 · `AuraEnvironment.lua` 160-300, 435-445, 560-712 · `SecretRestrictions.lua` 1-60 · `SecretAuraSingle.lua` 90-150 · `SecretAuraSingleFallback.lua` 25-95 · `SecretAuraSingleGates.lua` 70-95 · `SecretAuraConditions.lua` 470-580 · `BlizzardAuraDisplaySounds.lua` 1-60, 110-160 · `Conditions.lua` 60-160, 225-360, 709-760 · `RegionTypes/RegionPrototype.lua` 60-260 · `Prototypes.lua` 1223-1370, 1985-2060, 3296-3355, 9720-9760 · `PlayerSpecialization.lua` 1-57 · `ClassicEraTriggers.lua` 240-290 · `ForeverAurasImport.lua` 308-328 · `Init.lua` 388-403 · `BuffTrigger2.lua` 3691-3830(조건 키) · region/subregion 파일의 `default` 블록과 `supports`·`validate` 함수(Icon, AuraBar, Text, Texture, ProgressTexture, Group, DynamicGroup, Empty, Model, StopMotion, SubText, Border, Glow, Texture, Tick, ClickAction, DispelIcon, Linear/CircularProgressTexture, Background).

기계 추출(전문 정독 대신 — 표 생성용): `Prototypes.lua`·`BossMods.lua`·`AuraShownTrigger.lua` 의 모든 prototype `args` → `scratchpad/extract_protos.py` → `scratchpad/protos.md` (59 항목, dynamic text p/t/n/i/s 5개 제외 후 triggers.md 부록 A). `BuffTrigger2.lua` 의 `trigger.<field>` 빈도 grep.

upstream 대조: `AuraEnvironment.lua`(blocked 목록), `Transmission.lua`(diff --strip-trailing-cr), `GenericTrigger.lua`(ConstructTest, untriggerCheck), `Types.lua`(data_stub, non_transmissable), `WeakAuras.lua:6`, 전체 `function WeakAuras.*` 목록 diff.

## 4. 명령과 결과

```
python -I wa_codec.py selftest --packs <scratchpad>/musca.uXT1
```
출력(2026-12-03):
```
round trip plain     len=  644 prefix=!WA:2!Ta1UQT ok=True
round trip musca     len=  649 prefix=!WA:2!YH)kk9 ok=True
lua text round trip ok=True
lint sample-clean=True broken-caught=True (5 findings)
real ClassPacks.lua    line 6..14   enc=False v=2000 (Druid..Warrior (Musca), 67-97 children) serialize-exact=True re-encode=True  (9건)
real UtilityPacks.lua  line 8..77   enc=False v=2000 (24건) serialize-exact=True re-encode=True
real ForeverTutorial.lua line 30,33,36 enc=False v=1421/2000 serialize-exact=True re-encode=True
real strings found: 36
SELFTEST PASS
```
(전체 원문: `scratchpad/selftest_final.txt`.) 의미: 포트가 싣는 실물 export 문자열 36개 전부 평문 `!WA:2!` 이며, 디코드 → LibSerialize 재직렬화 바이트가 원본과 36/36 동일. 첫 실행에서는 class pack 9개가 불일치였고 원인은 공유 테이블(LibSerialize table ref) 정체성을 `_listify` 가 깨뜨린 것 — 변환 결과를 id 로 기억하도록 고친 뒤 36/36 일치.

lint 를 실물 36 문자열(aura 889개)에 돌림: ERROR 0, WARN 0, INFO 1039 (오탐 없음).

recipe 검사(`recipes.md` 의 `<!-- recipe -->` 블록 15개 추출 → lint → 평문/암호화 encode → decode 비교): 15/15 `errors=0 warns=0 roundtrip=True musca_roundtrip=True`, 산출 문자열 `scratchpad/recipes.6D1q/R*.txt`.

`packs` 명령 시험: `WeakAurasOptions` 폴더 → 33 덤프, `--grep 12294` 로 Mortal Strike 사용 aura 찾음.

## 5. 남은 결정 대기 · 미검증

- 게임 안 import·동작은 이 세션에서 확인 불가(전부 미검증). 특히 R12 `C_Spell.GetSpellInfo` 의 전투 중 secret 여부, R13 `C_Container` 호출.
- 압축 바이트가 LibDeflate 와 다름(zlib level 9). DEFLATE 해제 호환이므로 import 영향 없다고 판단 — 게임 실측 없음.
- 암호화(`--musca`) 경로는 Lua 원문 이식 + Python 왕복만 확인. 게임이 만든 암호화 문자열 표본이 없어 대조 못 함.
- 포트 가이드(`ForeverTutorial.lua:40`)는 C_UnitAuras 를 pcall 로 감싸라 하나 aura sandbox 는 pcall 을 막음(`AuraEnvironment.lua:171`) — 모순으로 기록, 게임 실측 없음.
- `scripts/__pycache__/` 부산물 정리 여부(master).
- 스킬을 사용자 설정 패키지(components)로 편입할지, 이 전역 폴더에만 둘지(발주가 경로를 `~/.claude/skills/` 로 지정 — 그대로 따름).

## 6. 검수 반영 (2차, 같은 세션)

master 가 원문 확인한 검수 결과를 한 번에 반영. 새로 읽은 원문: `WeakAuras.lua` 3838-3848, 5855-5880, 7355-7368, 7899-7911 · `Prototypes.lua` 2800-2830, 3360-3380 · `Transmission.lua` 455-470 · `Conditions.lua` 540-600, 840-880 · `SecretConditions.lua` 1-60 · `SubRegionTypes/Model.lua` 270-279 · `SubRegionTypes/StopMotion.lua` 298-307 · `WeakAurasOptions/OptionsFrames/Update.lua` 2195-2210, 2405-2420 · `CHANGELOG.md` 440-450 · 팩 디코드 "Warrior - Missing Battle Shout", "Warrior - Pummel".

| 지적 | 반영 |
|---|---|
| 1 중대 R9 alpha animation | R9 에서 animation 삭제. 규칙 추가: triggers.md §0-1·13행, conditions-actions.md Forever 제약, data-model.md "animation 과 nativeThreshold". lint 에 WARN 추가(`animation.* with nativeThreshold`) |
| 2 중간 R11 소리 | start 소리 제거. 조건 `percenthealth < 30` → `sound` change 로 교체(조건 거짓→참 때 실행, `Conditions.lua:553-590`). 한계 명시: secret 인 동안(전투 등) 울리지 않음(CHANGELOG.md:798-801, `ForeverTutorial.lua:19`); 전투 중 문턱 소리 기능은 포트에서 찾지 못함(근거 미발견 — 게임 측 소리는 aura 용 `C_UnitAuras.AddAuraSound` 뿐). lint 에 WARN 추가(nativeThreshold + start sound/message) |
| 3 중간 그룹 판 | `make_transmit`: 자식 중 그룹이 있을 때만 v=2000, 아니면 v=1421 + `parent`·`controlledChildren` 제거(`Transmission.lua:460-464,670-678`). lint: 1421 평평 그룹 허용, 하위 그룹이 있는데 1421 이면 ERROR, 2000 이면 기존 검사 + 하위 그룹 controlledChildren 검사. selftest 에 평평 1421(자동·손 작성)·중첩 2000·잘못된 중첩 1421 시험 추가. import-export.md §2, data-model.md `parent` 행, SKILL.md 표, recipes R10(1421 평평 그룹으로 변경) 수정 |
| 4 중간 SKILL.md YAML | description 을 작은따옴표로 감쌈. `yaml.safe_load` 통과 확인 |
| 5 경미 6552 | Warrior pack "Warrior - Pummel" 의 값임을 확인 — recipes R10 메모와 이 log 수정 |
| 6 경미 | selftest 통과 조건에 serialize-exact 포함 |
| 7 경미 | 제어 문자를 `\ddd` 3자리로 출력. selftest 에 `chr(1)+"2"` 왕복 시험 추가 |
| 8 경미 | SKILL.md 팩 명령을 최상위 폴더(36개)로 고침, zip 위치·다른 곳에서 얻는 법 적음, 스킬 안에 `references/pack-index.tsv`(aura 889행, 137 KB) 생성·동봉 |
| 9 경미 R1 근거 | 팩 원본(전투 밖 load + Conditions trigger)을 정확히 적고, 전투 중 누락 알림 근거로 CHANGELOG.md:447 인용 |
| 10 경미 | `id` 충돌 근거를 `Update.lua:2197-2208,2415`, `FindUnusedId` `WeakAuras.lua:7355-7364` 로 교체 |
| 11 경미 | data-model §1 에 stub(`<8`)·`BlizzardAuraDisplay.Migrate`(`WeakAuras.lua:3848`) 순서 추가, `submodel`·`substopmotion` 행 추가(lint 지원표도) |

재실행 결과(2026-12-03):
```
lint sample-clean=True broken-caught=True (5 findings)
group forms flat1421=True hand-flat1421=True nested2000=True nested-as-1421-caught=True
lint nativeThreshold misuse caught=True
control-char escape round trip ok=True
real strings found: 36   (36/36 serialize-exact=True re-encode=True)
SELFTEST PASS
```
recipe 15개: 전부 v=1421, lint error 0 · warn 0, 평문·암호화 왕복 True, nativeThreshold recipe(R9·R11) 에 animation 없음 → RECIPES PASS (출력 `scratchpad/recipes_r2.bAis/`). 실물 36 문자열 lint: ERROR 0 · WARN 0 · INFO 1065(평평 v2000 그룹 INFO 추가분 포함).
