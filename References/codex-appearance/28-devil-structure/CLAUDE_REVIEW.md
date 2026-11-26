# Claude 검토 메모 — 28-devil-structure (Step 76)

이 메모는 Claude 가 쓴 것이다. 같은 폴더의 Codex 문서(`index.md`, `artwork/index.md`, `final-runtime/index.md`)와 보고서·도구는 고치지 않았다. 아래는 그 문서를 읽을 때 함께 볼 사실이다. 기준은 작업 가지 `claude/adoring-hypatia-000557` 의 병합 커밋 `893b1999`(Codex 가지 `codex/hud-redraw-20261126` 의 `9313a13a` 를 합친 것)다. 근거는 Step 73 검수 보고와 Step 76 의 다시 읽기다.

## 1. 지금 제품 상태 — 설치하면 화면이 바뀐다

`893b1999` 의 `Collection/AddOns/DevilForever_Appearance/Composition.lua` 는 시험 런타임이 아니라 제품 코드에서 부품 등록 표를 채운다.

- `Composition.lua:57-68` — 13개 테마(`PART_THEMES`) × 3개 해상도(fhd·qhd·uhd)마다 필수 부품 16개를 `PARTS_SHIPPED` 에 싣고, Devil 을 뺀 12개 테마에는 문장(`deck_crest`)도 싣는다.
- `Composition.lua:303-311` — 문장은 채팅3 칸 안쪽 오른쪽 아래에 놓는다(문장 오른쪽·아래 끝 = 칸 바깥 끝 − 테두리). Devil 에는 문장이 없다.
- `Composition.lua:331-361`, `:408` — 단축바 1–3 둘레 틀은 Masque Onyx 의 보이는 Normal 외곽(128 칸 그림의 투명 가장자리 8/128 을 뺀 사각형)에 안쪽을 맞댄다. Onyx 가 아니거나 Masque 가 없으면 `:409-415` 에서 Dominos 막대 사각형 + 2 px 바깥에 둔다(예전과 같은 바깥선). 막대 하나에서 보이는 버튼 가운데 하나라도 Onyx Normal 이 아니면(다른 스킨·잘린 TexCoord·Normal 없음) `:351` 이 그 막대 전체를 이 대체 경로로 보낸다.
- 확인 — `python -X utf8 Collection/tests/composition/parts.py` 의 `PASS production_registration_uses_all_shipped_parts_and_corner_crests` · `python -X utf8 Collection/tools/hud_parts.py --check` 의 `part files=660 problems=0 shipped table compared=True`.

그래서 배치를 편집하지 않은 화면은 이 판을 설치하는 즉시 13개 테마 모두 부품 그림, Onyx 외곽 둘레 틀, 오른쪽 아래 문장으로 바뀐다. Codex 문서의 아래 문장은 Codex 가 그 단계에서 쓴 기록이고, `893b1999` 기준으로는 지난 내용이다.

| 문서 줄 | 적힌 내용 | `893b1999` 의 사실 |
|---|---|---|
| `index.md:14` | 「아직 새 그림 묶음은 제작하지 않았다.」 | 부품 660개(필수 624 + 문장 36)가 `Themes/<theme>/Parts/<preset>/` 에 있고 제품 표에 등록돼 있다 |
| `index.md:32` | `GetSurroundPlan` 이 Dominos 프레임 둥근 좌표에서 2 px 바깥에 테마 안쪽을 둔다 | 그 2 px 는 Onyx 를 못 찾을 때의 대체 경로(`Composition.lua:409-415`)뿐이다. Onyx 가 있으면 외곽에 맞댄다(`:408`, `:344-361`) |
| `index.md:54` | 문장 65 %·세로 중앙 배치(294–297행)는 이후 수정 대상 · 실제 그림과 문장 배치는 다음 Phase 에서 반영 | 그림·문장 모두 반영됐다. 문장은 채팅3 오른쪽 아래(`Composition.lua:303-311`) |
| `artwork/index.md:3` | 문장만 후속 코드의 우측 하단 목표 위치로 합성했다 | 코드가 그 자리에 놓는다(`Composition.lua:306-307`) |
| `artwork/index.md:37` | 등록 표를 시험 런타임에서만 채움 · 제품 등록 표는 다음 단계 · Onyx 주위 3 px 여백 · 0 px 맞댐은 Step 85 대상 | 제품 표에 등록돼 있다(`Composition.lua:57-68`). 맞댐도 코드에 들어 있다(위 둘레 틀 항목). 0 px 가 게임에서 맞는지는 아래 3절 |
| `artwork/index.md:39` | 실제 코드의 중앙 배치 변경은 Step 85 대상 | 바뀌었다(`Composition.lua:303-311`) |
| `artwork/index.md:39` | 시뮬레이션 좌표 `x=chat3.outer.right-crestSize`, `y=chat3.outer.bottom-crestSize`(칸 바깥 끝 기준) | 코드는 칸 바깥 끝에서 테두리만큼 안쪽에 맞춘다: `panel.right - border - crest`, `panel.bottom - border - crest`(`Composition.lua:306-307`) |
| `artwork/*_report.json`, `artwork/catalogue_report.json` 의 `"runtime_registered": False` | 등록 안 됨 | 그림을 만든 시점에 `tools/paint.py:615`, `:635` 가 쓴 기록이다. 지금은 등록돼 있다 |

`final-runtime/index.md:25` 「실제 Lua 등록으로 39가지 배치를 확인했다」는 위 사실과 맞는다. 위 표의 줄들과 서로 반대로 읽히는 것은 쓴 시점이 다르기 때문이다.

## 2. 채팅 칸 윗변 두께 — 12/16/24 px, 사용자가 유지하기로 함

채팅 칸의 불투명 테두리는 윗변만 두 배다.

| 해상도 | 윗변 | 양옆·아랫변 |
|---|---:|---:|
| FHD | 12 px | 6 px |
| QHD | 16 px | 8 px |
| UHD | 24 px | 12 px |

- 원인 — 금속 띠 두 줄이 겹치지 않고 위아래로 붙는다. 위 띠 반복 부품(`band_fill`) 아래 끝에 하나(`tools/paint.py:303`), 받침(`deck_base`) 위 끝에 또 하나(`tools/paint.py:281`)를 그린다. 둘 다 그 해상도의 테두리 두께(6/8/12)다.
- 실측(Step 73 검수, 제품 등록 경로로 합성한 TGA, x=100 세로 열 알파) — FHD 윗변 854–866(12 px) · 아랫변 1046–1052(6 px), QHD 1178–1194(16 px), UHD 1808–1832(24 px). 13개 테마 모두 같다.
- 사용자 판단(R252) — 「하단과 상단을 따로 작업하고 붙여서 두배가 된 것」이고, 채팅 탭 제목 줄을 그 두꺼운 띠에 두려면 두꺼운 편이 낫다 — 그대로 둔다.
- 문서 읽기 — `index.md:50` 「목표의 모든 가로 테두리 … 6·8·12픽셀」, `artwork/index.md:33` 「변 유효 두께 … 6, 8, 12」, `final-runtime/index.md:21-23` 표의 「테두리 6/8/12 px」 는 금속 띠 한 줄의 두께로 읽는다. 채팅 칸 윗변에서 보이는 두께는 그 두 배다.

## 3. Onyx 네 변 0 px — 모형 결과, 게임 확인 전

`final-runtime/index.md:25` 「Onyx 기본 스킨은 네 변이 0픽셀 간격으로 맞닿는다」는 게임에서 잰 값이 아니다.

- `tools/final_runtime.py:183` 의 `"gap_px": [0] * 4, "overlap_px": [0] * 4` 는 상수다. 실제 판정은 `:173` 의 `assert inner == [...]` 이다.
- 그 판정이 기대는 시험 모형 `Collection/tests/composition/parts.py:212` 의 `local pad = pixels / 14` 는 「Normal 리전 = 보이는 크기 × 128/112」라고 가정한다. 코드 `Composition.lua:350` 의 `8 / 128` 잘라내기는 같은 가정을 거꾸로 푼다. 가정이 맞으면 통과하는 구조라, 실제 Masque 배치를 잰 것은 아니다.
- `index.md:38` 도 게임에서 본 native 버튼 치수·hitRect inset·필터링은 미검증이라고 적었다.

맞댐은 게임 확인 항목 `Collection/codex-briefs/phase27-game-check.md` 19절 「단축바 1–3 둘레 틀」 항목을 볼 때까지 열린 사안이다.

## 4. `PARTS_SHIPPED` 밖 코드 변경 — Step 76 에서 Claude 가 검토

Codex 는 `Composition.lua` 에서 부품 등록 표 말고도 아래를 바꿨다(`git diff ff6d38d5..9313a13a`).

- `readPanels` 가 칸 이름·아래 끝을 함께 돌려줌(`:264-265`) · 문장 위치(`:303-311`)
- `rootRect(frame, root, crop, parent)` 시그니처(`:316-329`)
- `onyxNormal`(`:331-341`) · `onyxBarRect`(`:344-361`)
- `GetSurroundPlan` 의 Onyx 경로·대체 경로(`:405-415`)와 margin 계산(`:424`)
- `queueSurround` 의 `C_Timer.After(0, …)`(`:489-496`)
- Masque Normal 리전마다 `SetPoint`·`SetSize`·`SetTexture`·`SetTexCoord` 에 거는 `hooksecurefunc`(`:510`, `:524-534`)
- 시험 `Collection/tests/composition/parts.py`(208줄 추가 · 6줄 삭제), `run.py:110`(등록 표를 비우는 줄)

이 변경의 검토 결과는 이 메모가 아니라 Step 76 의 작업 기록·검수 보고(`Claude/results/handoffs/phase27/iter_5/`)에 있다.

## 5. 사용자가 고른 것과 다음 일

- 위 띠 몸통이 투명하고 행동 칸 바닥이 알파 92 로 비쳐, 단축바 뒤와 버튼 사이 2 px 틈으로 게임 화면이 보인다. 사용자 판단(R252 ②) 「비치는게 더 좋다」 — 그대로 둔다.
- 13개 테마의 차이가 색과 48–96 px 끝 마감뿐이라 예전 테마 그림의 장식이 사라졌다. 장식은 Step 77 에서 다시 발주한다.
- 아래 나사와 칸막이가 상태띠 안(FHD y 1052–1074)에 놓인다(`Composition.lua:296`, `:301`). 사용자 판단(R252 ④) 「상태띠가 최상위로 배치되면 문제없는 것 아니냐」 — 상태띠는 `LOW` 층(`Collection/AddOns/DevilForever_StatusStrip/StatusStrip.lua:297`)이고 테마 합성 틀은 `BACKGROUND` 층(`Composition.lua:123`)이라 글자가 그림 위에 그려진다. 상태띠에는 배경이 없어(구분선만 — `DevilForever_Skin_StatusStrip/Skin.lua:26`) 읽히는지는 게임에서 본다(19절 「상태띠 글자」 항목).

## 6. 알려진 경미 사항

1. 오른쪽 끝 마감과 반복 띠가 만나는 x = W − cap(FHD 1872, UHD 3744)에서 나뭇결 재질 테마(nightelf·tauren·troll·skyborne-horde)의 받침 윗변 열 차이가 13.0 이다(주변 1.25–1.5). 결 주기가 부품 길이마다 따로 정해져서다(`tools/paint.py:112`). 4배 확대에서 겨우 보인다.
2. 둘레 틀 모서리 부품(`tools/paint.py:327-338`)이 변 부품의 베벨·명암과 달라 네 모서리에 밝은 사각형이 보인다(`final-runtime/horde_uhd_contact_4x.png` 왼쪽 위).
3. `final-runtime/horde_chat3_before_after.png` 는 커밋된 도구로 다시 만들 수 없다(만든 스크립트는 git 이 무시하는 `_local_only/` 아래에 있다).
4. `final-runtime/index.md:3` 의 ZIP 링크는 Codex 작업본 안의 git 이 무시하는 파일을 가리켜, 이 저장소에서는 끊긴다.
5. `Collection/tests/composition/run.py:110` 이 제품 등록 표를 비운다. 그래서 그 파일 머리말(`run.py:10-14`)이 말하는 테마·해상도별 그림 검사는 이제 부품이 없을 때의 대체 경로만 본다.
6. 금속 띠의 위상 `/(length-1)` 때문에 반복 띠가 이어지는 자리마다 같은 열이 한 번 겹친다. 눈에 띄지 않는다.
