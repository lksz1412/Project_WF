# 도미노스에서 채팅 윗틀로 내려오는 테마 견본

## dwarf · 2026-12-02

각진 화강암 돌 단을 청동 꺾쇠 두 개로 고정하고 팔각 볼트를 박았다. 채팅 윗틀 쪽으로 낮아지는 돌의 마지막 모서리와 칸막이 발에 삼각 청동 받침을 그렸다. 기둥에는 청동 띠 세 줄, 어두운 돌결 상태띠에는 청동선 1 px를 넣었다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/dwarf/fhd-gameplay-sample.png) · [QHD](race-redraw/dwarf/qhd-gameplay-sample.png) · [UHD](race-redraw/dwarf/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/dwarf/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/dwarf/uhd-corner-right-1x.png) · [칸막이](race-redraw/dwarf/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/dwarf/uhd-parts-dark.png)

| 실측 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 전체 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 12.30∶1 | 98.3317% | 46/46 px | 46/46 px |
| QHD | 0 px | 0 px | 255 | 12.38∶1 | 94.9796% | 58/58 px | 0/0 px |
| UHD | 0 px | 0 px | 255 | 12.38∶1 | 93.4033% | 89/89 px | 0/0 px |

채팅 3칸은 문장 아래까지 RGBA(20, 17, 15, 92) 한 색이다. 문장 3장 바이트 일치. 반복 띠·단축바 네 모서리 이음 및 리벳 알파 검사 통과. 부품 660장 오류 0개, 배치 시험 18/18·8/8, 승인 3종·코드·좌표·시험·문장 변경 0건, 승인 장식 목록 일치. 상태띠 RESULT PASS. [픽셀별 측정](race-redraw/dwarf/checks.json) · [§6 명령과 출력](race-redraw/dwarf/section-6.json)

**열린 물음 1개.** QHD 양끝 각 15 px와 UHD 양끝 각 113 px를 게임에서 연결할 장식 기준점은 Claude의 배치 작업에 남아 있다.

## human · 2026-12-02

밝은 석회암 성벽과 반원 망루, 망루 위 성가퀴 셋과 작은 아치 창을 양끝에 그렸다. 계단식 성벽이 채팅 윗틀로 이어진다. 칸막이는 돌줄눈·성가퀴·받침돌로, 상태띠는 남청 천과 위아래 가는 금테로 마감했다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/human/fhd-gameplay-sample.png) · [QHD](race-redraw/human/qhd-gameplay-sample.png) · [UHD](race-redraw/human/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/human/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/human/uhd-corner-right-1x.png) · [칸막이](race-redraw/human/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/human/uhd-parts-dark.png)

| 실측 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 전체 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 5.85∶1 | 96.8235% | 51/51 px | 51/51 px |
| QHD | 0 px | 0 px | 255 | 5.85∶1 | 93.2696% | 61/61 px | 0/0 px |
| UHD | 0 px | 0 px | 255 | 5.94∶1 | 92.7272% | 89/89 px | 0/0 px |

채팅 3칸은 문장 아래까지 RGBA(16, 26, 42, 92) 한 색이다. 문장 3장 바이트 일치. 반복 띠·단축바 네 모서리 이음 및 리벳 알파 검사 통과. 부품 660장 오류 0개, 배치 시험 18/18·8/8, 승인 3종·코드·좌표·시험·문장 변경 0건, 승인 장식 목록 일치. 상태띠 RESULT PASS. [픽셀별 측정](race-redraw/human/checks.json) · [§6 명령과 출력](race-redraw/human/section-6.json)

**열린 물음 1개.** QHD 양끝 각 15 px와 UHD 양끝 각 113 px를 게임에서 연결할 장식 기준점은 Claude의 배치 작업에 남아 있다.

## alliance · 2026-12-02

2ed5e5f5의 넓은 은빛 받침, 굽은 곳의 잎 세 장, 채팅 둘레 금선과 불투명한 은빛 상태띠를 보존했다. 비어 있는 리벳과 네 기둥 밑으로 이어지는 상태띠를 실제 배치에서 검사하고, 같은 장면의 좌우 코너·칸막이를 원배율로 발췌했다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](faction-redraw/alliance/fhd-gameplay-sample.png) · [QHD](faction-redraw/alliance/qhd-gameplay-sample.png) · [UHD](faction-redraw/alliance/uhd-gameplay-sample.png) · [왼쪽 코너](faction-redraw/alliance/uhd-corner-left-1x.png) · [오른쪽 코너](faction-redraw/alliance/uhd-corner-right-1x.png) · [칸막이](faction-redraw/alliance/uhd-divider-1x.png) · [UHD 기본 부품](faction-redraw/alliance/uhd-parts-dark.png)

| 실측 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 전체 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 5.63∶1 | 98.3259% | 60/60 px | 60/60 px |
| QHD | 0 px | 0 px | 255 | 5.81∶1 | 97.1798% | 72/72 px | 0/0 px |
| UHD | 0 px | 0 px | 255 | 5.72∶1 | 97.2582% | 104/104 px | 0/0 px |

채팅 3칸은 문장 아래까지 RGBA(11, 20, 34, 92) 한 색이다. 문장 3장 바이트 일치. 반복 띠·단축바 네 모서리 이음 및 리벳 알파 검사 통과. 부품 660장 오류 0개, 배치 시험 18/18·8/8, 승인 3종·코드·좌표·시험·문장 변경 0건, 승인 장식 목록 일치. 상태띠 RESULT PASS. [픽셀별 측정](faction-redraw/alliance/checks.json) · [§6 명령과 출력](faction-redraw/alliance/section-6.json)

**열린 물음 1개.** QHD 양끝 각 15 px와 UHD 양끝 각 113 px를 게임에서 연결할 장식 기준점은 Claude의 배치 작업에 남아 있다.

## horde · 2026-12-02

도미노스 양끝에 겹친 흑철 두 장을 맞대고 닳은 윗모서리에 가시 셋을 세웠다. 넓은 단면엔 X자로 묶은 가죽끈, 화면 끝에서 접히는 철판 밑엔 두 갈래 붉은 천을 그렸다. 칸막이에는 짧은 가시 둘과 두 번 감은 가죽띠, 쇠받침이 있다. 상태띠는 그을린 쇳결, 적갈색 가죽 한 줄과 맨 아래 쇳빛 1 px로 마감했다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](faction-redraw/horde/fhd-gameplay-sample.png) · [QHD](faction-redraw/horde/qhd-gameplay-sample.png) · [UHD](faction-redraw/horde/uhd-gameplay-sample.png) · [왼쪽 코너](faction-redraw/horde/uhd-corner-left-1x.png) · [오른쪽 코너](faction-redraw/horde/uhd-corner-right-1x.png) · [칸막이](faction-redraw/horde/uhd-divider-1x.png) · [UHD 기본 부품](faction-redraw/horde/uhd-parts-dark.png)

| 실측 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 전체 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 11.66∶1 | 98.3135% | 56/56 px | 56/56 px |
| QHD | 0 px | 0 px | 255 | 11.66∶1 | 96.3529% | 67/67 px | 0/0 px |
| UHD | 0 px | 0 px | 255 | 11.83∶1 | 95.7008% | 97/97 px | 0/0 px |

채팅 3칸은 문장 아래까지 RGBA(26, 15, 11, 92) 한 색이다. 문장 3장 바이트 일치. 반복 띠·단축바 네 모서리 이음 및 리벳 알파 검사 통과. 부품 660장 오류 0개, 배치 시험 18/18·8/8, 승인 3종·코드·좌표·시험·문장 변경 0건, 승인 장식 목록 일치. 상태띠 RESULT PASS. [픽셀별 측정](faction-redraw/horde/checks.json) · [§6 명령과 출력](faction-redraw/horde/section-6.json)

**열린 물음 1개.** QHD 양끝 각 15 px와 UHD 양끝 각 113 px를 게임에서 연결할 장식 기준점은 Claude의 배치 작업에 남아 있다.

## 얼라이언스 상태띠 · 2026-11-30

단축바 아래 은빛 받침과 상태띠의 색·표면결을 같은 4K 장면에서 원배율로 비교할 수 있다. 상태 글자와 네 기둥 아래는 불투명하고, 위쪽 채팅 바탕에는 옅은 남색이 비친다. [받침과 상태띠 전후](faction-redraw/alliance/uhd-status-material-1x.png) · [4K 하단 전체](faction-redraw/alliance/uhd-gameplay-sample.png) · [R48 당시 불투명도 전후](faction-redraw/alliance/uhd-status-opaque-1x.png)

## 얼라이언스 채팅 테두리 · R47 당시

1번 왼쪽과 3번 오른쪽에서 윗금선이 바깥 세로 테를 돌아 아랫금선으로 이어진다. 이때의 상태띠는 반투명이었다. [1번 테두리 전후](faction-redraw/alliance/uhd-chat1-rim-comparison-1x.png) · [3번 테두리 전후](faction-redraw/alliance/uhd-chat3-rim-comparison-1x.png) · [R47 당시의 상태띠](faction-redraw/alliance/uhd-status-items-comparison-1x.png)

## 얼라이언스 하단 전체 · 2026-11-29

`477eb062` 얼라이언스 전체 원화에서 얇은 금선, 은빛 받침 아래 어두운 면, 굽은 곳의 잎 세 장을 참고했다. `9313a13a`의 단축바·채팅 위치와 두께를 먼저 표시한 뒤 FHD·QHD·UHD 그림을 각각 제작했다. 긴 직선만 반복해 화면 너비를 채운다. [새 UHD 작업 원화](faction-redraw/alliance/uhd-new-casting-1x.png) · [같은 위치의 직전판과 이번 받침](faction-redraw/alliance/uhd-shelf-change-1x.png) · [4K 배치 전체 모형](faction-redraw/alliance/uhd-gameplay-sample.png) · [현재 코드가 그리는 기본 부품](faction-redraw/alliance/uhd-parts-dark.png) · [제작 기록](<Codex/results/Step 94 — 호드와 얼라이언스.md>)

## R45 당시의 얼라이언스와 호드 · 2026-11-29

직전 얼라이언스는 `2f8ec068`에 보관했다. 이때 호드는 승인 데빌의 형태와 쇳결에 옛 오그리마의 색을 입혔다. [승인 데빌과 호드의 배색 비교](faction-redraw/horde/uhd-devil-colour-1x.png) · [호드 UHD 하단](faction-redraw/horde/uhd-gameplay-sample.png)

## 데빌 · 2026-11-28 재작화

477eb062 원화의 닳은 흑철 면과 은회색 모서리를 바탕으로 세 해상도를 각각 새로 그렸다. 좌우 금속 어깨는 도미노스 외벽에서 바깥 채팅 윗틀로 낮아진다. 사용자는 R41에서 `d4bcae92` 외관을 확정했다. [데빌 작업 기록](<Codex/results/Step 94 — 데빌 세 해상도 재작화 견본.md>)

데빌의 세 채팅창은 원화에서 고른 검정 `#111314`에 알파 92/255를 쓴다. R39에서 하단 상태띠는 전폭을 불투명한 흑철로 채웠다. 세 해상도 모두 맨 아래 금속선까지 알파 255/255다. [상태띠 원배율](devil-redraw/uhd-status-opaque-1x.png) · [UHD 하단 전체](devil-redraw/uhd-gameplay-sample.png) · [채팅 색 비교](devil-redraw/fhd-chat-black-reference.png)

## 오크와 타우렌 · 승인한 견본

**오크 외관 승인 · 2026-11-27.** 사용자가 겹철판 세로바와 상태띠 배경을 포함한 `cf9c0dca`의 합성 견본을 승인했다. 불투명한 쇳결 상태띠를 적용한 오크 최종 승인본은 `aca43980`이다. 이후 종족도 같은 구획과 접합 위치를 사용하며 재질과 장식은 각 종족 원화를 따른다.

**사용자 선택**. 오크 코너는 가운데 겹철판을 직각으로 접합한 형태로 확정했다. 하단 구획의 테두리와 세로 구분선에는 코너 철판의 검은 쇳결과 닳은 모서리의 금속빛을 사용한다. 채팅창 바탕은 짙은 갈색 단색(#1A0F0B)이며 불투명도는 92/255(약 36%)다. 오른쪽 3번 채팅창 안쪽 우하단에 종족 문양의 가로·세로 70%를 배치하고, 원화 알파의 최댓값을 55/255(약 22%)로 낮춘다.

**타우렌 코너 구상**. 같은 코너 자리에 타우렌 토템을 세로로 반 가른 반쪽을 길게 눕혀 놓는다. 도미노스 외곽틀 옆에 토템 단면을 맞대고 채팅 윗틀을 따라 눕힌다. 썬더 블러프의 목각과 직조띠를 [타우렌 원화](../22/racial-masters/tauren-whole.png) 및 [기존 배치 목업](../24/racial-appearance/screens/fhd-tauren.png)과 대조한다.

**타우렌 외관 승인 · 2026-11-27.** 도미노스 양옆에 누운 반쪽 토템, 네 독수리가 밑면을 떠받치는 기둥, 기둥 원화의 채색 무늬가 상태띠까지 이어지는 형태를 확정했다. [타우렌 승인 기록](tauren.md) · [승인한 UHD 하단](tauren-pilot/uhd-approved-footer.png)

세로 구분선은 세 장의 검은 철판이 겹치는 구조다. 두 사선 이음에서 적갈색 가죽과 철판의 닳은 단면이 보인다. [세로 구분선 원화](artwork/orc-upright-plates.png). 상태띠는 왼쪽 끝부터 오른쪽 끝까지 어두운 쇳결로 채웠다. 상태띠 전체의 알파는 255/255이며, 아래 한 픽셀은 밝은 금속빛으로 마감했다. 위아래 접합부에서는 가로 테두리의 닳은 모서리가 구분선 위를 가로질러 이어진다. 네 구분선의 중심과 위·아래 가로 테두리의 중심선이 만나는 여덟 교차점에는 가운데 코너 원화에서 따온 둥근 놋쇠 리벳을 배치했다.

철판 원화 가운데 줄에서 좌우 부품의 넓은 가죽 끝 7.5%를 수직으로 재단했다. 원화 비율로 크기를 맞추고 도미노스 버튼을 감싸는 테두리의 바깥 세로면에 철판 단면을 맞댔다. 철판 밑변은 채팅 윗틀에 놓인다. 게임 배치 코드가 산출한 둘레 좌표로 접합 위치를 결정한다. 합성 견본에서 테두리와 맞닿는 연속 픽셀 수(알파 230 이상)는 왼쪽·오른쪽 순서로 FHD 7·7, QHD 50·50, UHD 98·99다. [선택한 좌우 겹판 원화](artwork/orc-pauldron-rails.png) · [합성 도구](tools/orc_pilot.py).

| 해상도 | 현재 끝 장식 범위 | 단축바까지 연결한 견본 | 실제 게임 배경 발췌에 합성 |
|---|---|---|---|
| 1920×1080 | [하단](orc-pilot/fhd-dark.png) | 같은 견본. 별도 연장 없음 | [게임 배경](orc-pilot/fhd-scene.png) |
| 2560×1440 | [하단](orc-pilot/qhd-dark.png) | [양쪽 각 15px 연장 제안](orc-pilot/qhd-proposal-dark.png) | [게임 배경 · 제안](orc-pilot/qhd-proposal-scene.png) |
| 3840×2160 | [하단](orc-pilot/uhd-dark.png) | [양쪽 각 113px 연장 제안](orc-pilot/uhd-proposal-dark.png) | [게임 배경 · 제안](orc-pilot/uhd-proposal-scene.png) |

**구현 경계.** 기존 부품은 제품 배치 코드에서 직접 읽는다. 별도 장식 층은 발주문 §3-2의 합성 견본이며 실제 게임에서 그릴 코드는 Claude가 담당한다. 기존 끝 상자의 좌우 한도는 화면 끝에서 각각 160/214/320px이고 단축바 외곽은 55/229/433px다. QHD·UHD의 안쪽까지 연속되는 겹판은 §3-2의 별도 제안이다. 원하는 위치는 왼쪽 QHD x=214–229, y=1110–1194 / UHD x=320–433, y=1712–1832이며, 오른쪽은 각각 x=2331–2346 / 3407–3520이다. 범위는 끝점 제외. 제안 연결 부분은 투명 PNG로 별도 보관하고, 기존 범위 장식만 [목록](ornaments.json)에 등록했다. 도미노스·기능창 좌표는 기존 규격을 따른다. 오크 리벳의 세로 위치는 제품 배치 코드에서 가로 테두리의 중심에 맞춘다.

**검사.** 세 해상도 모두 도미노스 외곽·보조 바·상태띠·채팅·행동·미니맵을 포함한 보호 구역과의 장식 알파 겹침 0px. 불투명 상태띠를 제외한 고정 부품의 알파 차이는 0px다. 기존 문장 3장 동일. 밝기·투과 결과는 [측정값](orc-pilot/checks.json)에 있다. 하단 접합 열 72곳과 둘레 모서리·변 접점 24곳을 검사했다. [이음 검사](orc-pilot/seam-checks.json).

제품 부품 검사 660개 중 오류 0개. 배치 시험은 parts.py 18/18, run.py 8/8 통과. 제품 구성으로 배치한 그림에 새 장식을 합성했다. 게임 설치·게임 안 관측은 미수행이다.

재현은 작업 가지 루트에서 실행한다. 게임 배경 발췌가 필요하면 합성 명령에 `--game-capture`로 Claude가 보관한 R219 화면 사본 경로를 넘긴다. 이미지 보존을 위해 28번 기록은 그대로 둔다.

```text
python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/orc_pilot.py
python -B -X utf8 Collection/tools/hud_parts.py --check
python -B -X utf8 Collection/tests/composition/parts.py
python -B -X utf8 Collection/tests/composition/run.py
```

## 데빌 · 2026-11-27의 기본 부품 규격 교정 기록

데빌은 `477eb062` 원화의 양끝 곡선을 실제 끝 부품에 옮기고, `9313a13a`의 다섯 칸과 도미노스 네 변을 기준으로 세 해상도를 제작했다. 미리보기는 제품 TGA를 애드온의 배치 코드로 합성한 화면이다. 추가 장식층은 기본 부품과 별도이며 게임 내 확인과 미술 승인은 남아 있다.

[작업 전 대조표](devil-native-fit/작업전-대조.md) · [UHD 기본 부품](devil-native-fit/uhd-parts-dark.png) · [원배율 확대](devil-native-fit/uhd-mobile-1x.png) · [별도 장식층을 더한 모형](devil-native-fit/uhd-with-end-dark.png) · [규격 측정값](devil-native-fit/checks.json)
