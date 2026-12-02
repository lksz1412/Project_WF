# 도미노스에서 채팅 윗틀로 내려오는 테마 견본

## skyborne-horde · 2026-12-03

붉은 목재 날개에 깊은 소용돌이를 새기고 홈 한 줄을 청록색으로 채웠다. 안쪽 끝에는 청동 덮개가, 바깥 끝에는 말린 나무 깃과 상아 장식이 보인다. 상태띠는 붉은 나무결 아래 가는 청동선과 청록선을 잇는다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/skyborne-horde/fhd-gameplay-sample.png) · [QHD](race-redraw/skyborne-horde/qhd-gameplay-sample.png) · [UHD](race-redraw/skyborne-horde/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/skyborne-horde/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/skyborne-horde/uhd-corner-right-1x.png) · [칸막이](race-redraw/skyborne-horde/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/skyborne-horde/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 6.68∶1 | 98.2483% | 42 / 42 px | 42 / 42 px |
| QHD | 0 px | 0 px | 255 | 8.56∶1 | 91.5783% | 72 / 72 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 10.34∶1 | 87.6323% | 104 / 104 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(22, 15, 12, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/skyborne-horde/checks.json) · [§6 명령과 결과](race-redraw/skyborne-horde/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## skyborne · 2026-12-03

은청색 금속 깃 세 겹이 단축바 양끝에서 바깥으로 낮아진다. 깃을 따라 평행한 바람결 홈 두 줄이 흐르고, 작은 날개가 기둥 머리를 감싼다. 상태띠는 짙은 남청색 바탕과 가는 은빛 아랫선을 쓴다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/skyborne/fhd-gameplay-sample.png) · [QHD](race-redraw/skyborne/qhd-gameplay-sample.png) · [UHD](race-redraw/skyborne/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/skyborne/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/skyborne/uhd-corner-right-1x.png) · [칸막이](race-redraw/skyborne/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/skyborne/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 6.31∶1 | 98.7395% | 35 / 34 px | 35 / 34 px |
| QHD | 0 px | 0 px | 255 | 12.48∶1 | 93.1236% | 68 / 67 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 11.32∶1 | 91.5726% | 94 / 94 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(14, 22, 34, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/skyborne/checks.json) · [§6 명령과 결과](race-redraw/skyborne/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## undead · 2026-12-03

QHD 양쪽 검은 돌 어깨에는 뾰족한 고딕 창을 하나씩 새겼다. QHD 스케치로 그린 창은 양쪽 15 px 연결부 바깥의 제품 끝 장식 안에서 온전히 보인다. 녹슨 철 리브 옆의 탁한 초록 물은 채팅창 위 돌턱에서 멈춘다. 상태띠는 검은 돌결 아래 가는 녹슨 철선으로 마감했다. [QHD 왼쪽 원배율](race-redraw/undead/qhd-registered-shoulder-left.png) · [QHD 오른쪽 원배율](race-redraw/undead/qhd-registered-shoulder-right.png) · [ImageGen 원화와 프롬프트](artwork/race-redraw/undead/prompt-set.json)

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/undead/fhd-gameplay-sample.png) · [QHD](race-redraw/undead/qhd-gameplay-sample.png) · [UHD](race-redraw/undead/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/undead/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/undead/uhd-corner-right-1x.png) · [칸막이](race-redraw/undead/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/undead/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 11.66∶1 | 98.0461% | 44 / 44 px | 44 / 44 px |
| QHD | 0 px | 0 px | 255 | 11.47∶1 | 91.2927% | 72 / 72 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 11.96∶1 | 85.8944% | 104 / 104 px | 0 / 0 px |

둘레 틀 바닥 변에는 해상도별 원화에서 채취한 검은 돌 결을 넣었다. 양끝을 포함한 전폭에서 각 행의 중앙색과 채팅 윗테의 시작 높이는 02:56 검수판과 같다. 바로 아래 채팅 윗테는 256 px 폭에 서로 다른 돌 결을 써서 반복되는 밝은 점과 물결의 대비를 낮췄다. `band_fill`·`deck_fill`을 포함한 부품·장식·연결 그림 85장의 알파 차이는 0 px다.

전폭의 각 행에서 가로 좌표를 64로 나눈 나머지가 같은 픽셀끼리 밝기 중앙값을 구했다. 아래의 반복 대비는 이 중앙값 64개의 최댓값과 최솟값 차이이고, 진폭은 주기 64 px인 Fourier 성분의 크기다. 표에는 해당 행 중 최댓값을 적었다. 표준편차는 빨강·초록·파랑 채널 중 가장 큰 값이다. 원배율 그림은 위가 02:56 검수판, 아래가 수정판이다.

| 해상도 | 둘레 행 y / 채팅 행 y | 채팅 반복 대비 전→후 | 채팅 64 px 진폭 전→후 | 둘레 64 px 진폭 전→후 | 둘레 행 표준편차 전→후 | 원배율 비교 |
|---|---|---:|---:|---:|---:|---|
| FHD | 850–855 / 856–865 | 93.68 → 2.00 | 9.00 → 0.08 | 0 → 0.14 | 0 → 1.31 | [FHD 1:1](race-redraw/undead/fhd-rails-1x.png) |
| QHD | 1174–1181 / 1182–1193 | 76.90 → 1.50 | 9.05 → 0.05 | 0 → 0.18 | 0 → 1.49 | [QHD 1:1](race-redraw/undead/qhd-rails-1x.png) |
| UHD | 1804–1815 / 1816–1831 | 63.38 → 2.00 | 6.92 → 0.06 | 0 → 0.19 | 0 → 1.53 | [UHD 1:1](race-redraw/undead/uhd-rails-1x.png) |

FHD에서 지적된 860행의 x=34+64k와 861행의 x=31+64k는 각 행의 밝기 중앙값보다 각각 29.10, 56.48 높았다. 수정 뒤 두 위치 모두 중앙값보다 0.50 낮다. 둘레의 반복 대비는 세 해상도 모두 0에서 4로 바뀌었다.

세 채팅창의 바탕은 RGBA(16, 18, 17, 92)다. UNDEAD 검사 770/770, 기본 부품 660장 오류 0개, 배치 시험 18/18·8/8. 양쪽 QHD 아치, 채팅 윗테 양끝과 칸막이 이음, 둘레 모서리, 상태띠의 256 px 반복 이음을 다시 확인했다. 문장 3장의 바이트가 기준판과 일치한다. [행별 밝기·이음새 측정](race-redraw/undead/checks.json) · [§6 명령과 결과](race-redraw/undead/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## troll · 2026-12-03

짙은 목재 단면에 교차 밧줄과 청록색 삼각 상감을 넣고, 굽은 상아 엄니를 화면 끝 쪽으로 눕혔다. 상태띠에는 나무결 위로 청록색과 붉은 흙빛의 낮은 지그재그 무늬가 흐른다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/troll/fhd-gameplay-sample.png) · [QHD](race-redraw/troll/qhd-gameplay-sample.png) · [UHD](race-redraw/troll/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/troll/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/troll/uhd-corner-right-1x.png) · [칸막이](race-redraw/troll/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/troll/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 10.56∶1 | 98.0898% | 44 / 44 px | 44 / 44 px |
| QHD | 0 px | 0 px | 255 | 12.26∶1 | 91.9962% | 72 / 72 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 11.05∶1 | 88.8279% | 104 / 104 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(15, 22, 21, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/troll/checks.json) · [§6 명령과 결과](race-redraw/troll/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## nightelf · 2026-12-03

지정된 나이트 엘프 원화에서 가져온 뿌리와 풀잎이 양끝을 감싼다. 채팅 바탕은 원화 첫째 칸에서 잰 #251D30에 알파 92를 썼다. 상태띠의 보라색 나무결과 위아래 잎 장식 사이에 반복되던 세로 이음을 정리했다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/nightelf/fhd-gameplay-sample.png) · [QHD](race-redraw/nightelf/qhd-gameplay-sample.png) · [UHD](race-redraw/nightelf/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/nightelf/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/nightelf/uhd-corner-right-1x.png) · [칸막이](race-redraw/nightelf/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/nightelf/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 11.36∶1 | 98.1798% | 44 / 44 px | 44 / 44 px |
| QHD | 0 px | 0 px | 255 | 10.38∶1 | 91.9623% | 69 / 70 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 7.92∶1 | 90.5709% | 97 / 97 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(37, 29, 48, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/nightelf/checks.json) · [§6 명령과 결과](race-redraw/nightelf/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## gnome · 2026-12-03

황동 톱니와 청록색 도관을 기둥과 양끝에 맞물리게 배치했다. 강철 상태띠에서 원화 조각의 세로 이음을 주위 판의 결로 이었다. 둘레의 리벳과 아래 황동선은 원래 자리에 있다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/gnome/fhd-gameplay-sample.png) · [QHD](race-redraw/gnome/qhd-gameplay-sample.png) · [UHD](race-redraw/gnome/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/gnome/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/gnome/uhd-corner-right-1x.png) · [칸막이](race-redraw/gnome/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/gnome/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 4.56∶1 | 98.0469% | 45 / 45 px | 45 / 45 px |
| QHD | 0 px | 0 px | 255 | 5.00∶1 | 91.6127% | 72 / 72 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 5.65∶1 | 87.2259% | 104 / 104 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(21, 17, 28, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/gnome/checks.json) · [§6 명령과 결과](race-redraw/gnome/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## devil2 · 2026-12-03

왼쪽 어깨에는 호드의 둠해머 윗조각(`doomhammer-upper.png`)만 그대로 얹었다. 오른쪽 어깨에는 얼라이언스의 수평을 맞춘 샬라메인 아랫조각(`shalamayne-r301-lower.png`)만 위아래로 뒤집어 얹었다. 망치 머리와 검 손잡이가 도미노스 쪽을 향한다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](faction-redraw/devil2/fhd-gameplay-sample.png) · [QHD](faction-redraw/devil2/qhd-gameplay-sample.png) · [UHD](faction-redraw/devil2/uhd-gameplay-sample.png) · [왼쪽 코너](faction-redraw/devil2/uhd-corner-left-1x.png) · [오른쪽 코너](faction-redraw/devil2/uhd-corner-right-1x.png) · [칸막이](faction-redraw/devil2/uhd-divider-1x.png) · [UHD 기본 부품](faction-redraw/devil2/uhd-parts-dark.png)

| 해상도 | 둠해머 자루 / 샬라메인 검신 굵기 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| FHD | 4 / 5 px | 0 px | 0 px | 255 | 14.86∶1 | 98.0304% | 59 / 58 px | 59 / 58 px |
| QHD | 7 / 7 px | 0 px | 0 px | 255 | 15.27∶1 | 94.3941% | 71 / 71 px | 0 / 0 px |
| UHD | 10 / 11 px | 0 px | 0 px | 255 | 14.56∶1 | 93.1360% | 104 / 104 px | 0 / 0 px |

세 해상도에서 원본 조각을 다시 합성한 결과가 장식과 픽셀 단위로 일치했다. 무기가 데빌 어깨 판 밖으로 나오거나 둘레 틀을 덮은 픽셀은 0개였다. 반복 띠·모서리·칸막이 이음 478곳이 모두 기준을 통과했고, 채팅 윗테는 세 화면의 8,320열 모두 제 위치에 이어졌다. [무기 원본과 배치](faction-redraw/devil2/weapon-registration.json) · [픽셀·이음매 측정](faction-redraw/devil2/checks.json)

세 채팅창의 바탕은 RGBA(17, 19, 20, 92)다. 승인 데빌과 기본 부품 48장의 바이트가 일치한다. 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. [§6 명령과 결과](faction-redraw/devil2/section-6.json)

**열린 물음 2개.** 데빌2의 게임 등록과 QHD·UHD 제안 이음의 게임 배치를 Claude가 맡는다.

## dwarf · 2026-12-03

각진 화강암의 안쪽 면을 청동 꺾쇠가 감싼다. 세 해상도 모두 윗부분이 이어진 U자 띠가 두 발로 내려오고, 각 발에 팔각 볼트가 하나씩 박혀 있다. FHD와 QHD 상태띠의 원화 이음은 주위 돌결로 이었다. [세 해상도의 양쪽 꺾쇠 원배율](race-redraw/dwarf/clamps-1x.png)

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/dwarf/fhd-gameplay-sample.png) · [QHD](race-redraw/dwarf/qhd-gameplay-sample.png) · [UHD](race-redraw/dwarf/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/dwarf/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/dwarf/uhd-corner-right-1x.png) · [칸막이](race-redraw/dwarf/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/dwarf/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 7.98∶1 | 98.6553% | 23 / 23 px | 23 / 23 px |
| QHD | 0 px | 0 px | 255 | 7.67∶1 | 91.7371% | 58 / 56 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 7.48∶1 | 88.5511% | 104 / 104 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(20, 17, 15, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/dwarf/checks.json) · [§6 명령과 결과](race-redraw/dwarf/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## human · 2026-12-03

풍화된 석회암 망루와 남청색 천을 사용했다. QHD와 UHD의 상태띠에서 원화 천 조각의 밝은 세로 테가 256픽셀마다 보이던 부분을 주변 천결로 이었다. 금색 위아래 단과 상태띠의 알파는 보존했다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](race-redraw/human/fhd-gameplay-sample.png) · [QHD](race-redraw/human/qhd-gameplay-sample.png) · [UHD](race-redraw/human/uhd-gameplay-sample.png) · [왼쪽 코너](race-redraw/human/uhd-corner-left-1x.png) · [오른쪽 코너](race-redraw/human/uhd-corner-right-1x.png) · [칸막이](race-redraw/human/uhd-divider-1x.png) · [UHD 기본 부품](race-redraw/human/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 6.35∶1 | 98.0906% | 45 / 44 px | 45 / 44 px |
| QHD | 0 px | 0 px | 255 | 7.15∶1 | 91.2396% | 72 / 72 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 5.10∶1 | 88.7297% | 104 / 104 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(16, 26, 42, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](race-redraw/human/checks.json) · [§6 명령과 결과](race-redraw/human/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## alliance · 2026-12-03

01:09판의 FHD 칸막이 네 곳에서 윗줄 여섯 행을 같은 높이의 은색·금색 테두리 결로 이었다. 알파는 원본과 같다. FHD (60, 849)와 대칭 위치 (1859, 849)의 밝은 점, QHD 양쪽 세로 변 끝에 남아 있던 같은 점은 위아래 쇳결의 중간색으로 맞췄다.

샬라메인의 두 조각에 같은 배율을 적용했다. UHD에서 왼쪽·오른쪽 검끝은 x=0·3839, 손잡이의 알파 200 이상 접점은 x=432·3407이다. 잘린 픽셀과 원본을 다시 배치한 그림과의 차이는 양쪽 모두 0개다. FHD와 QHD는 각각 UHD 배율의 1/2과 2/3이다.

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](faction-redraw/alliance/fhd-gameplay-sample.png) · [QHD](faction-redraw/alliance/qhd-gameplay-sample.png) · [UHD](faction-redraw/alliance/uhd-gameplay-sample.png) · [왼쪽 코너](faction-redraw/alliance/uhd-corner-left-1x.png) · [오른쪽 코너](faction-redraw/alliance/uhd-corner-right-1x.png) · [칸막이](faction-redraw/alliance/uhd-divider-1x.png) · [UHD 기본 부품](faction-redraw/alliance/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 5.63∶1 | 99.2595% | 7 / 6 px | 7 / 6 px |
| QHD | 0 px | 0 px | 255 | 5.81∶1 | 96.2226% | 9 / 8 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 5.72∶1 | 95.5504% | 12 / 13 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(42, 74, 154, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](faction-redraw/alliance/checks.json) · [§6 명령과 결과](faction-redraw/alliance/section-6.json)

**열린 물음 1개.** QHD 양쪽 15 px와 UHD 양쪽 113 px를 잇는 그림을 게임에 배치하는 작업은 Claude가 맡는다.

## horde · 2026-12-03

23:56판의 깃천과 레일을 사용한다. 둠해머 머리의 구리 징 세 개가 박힌 회백색 띠를 찾아, 두 절단면을 같은 레일에 두고 띠 윗선과 안쪽 끝을 도미노스 윗테와 바깥쪽 모서리에 맞춘다.


화면 왼쪽 위를 원점으로 삼았다. 표의 x는 픽셀 사이의 경계다. 왼쪽 띠의 마지막 픽셀은 표시한 x의 바로 전 열이다.

| 해상도 | 띠 윗선 y · 틀 윗테 y | 왼쪽 띠 끝 x · 틀 바깥 x | 오른쪽 띠 끝 x · 틀 바깥 x | 절단면 y · 레일 y |
|---|---:|---:|---:|---:|
| FHD | 796 · 796 | 55 · 55 | 1865 · 1865 | 850 · 850 |
| QHD | 1110 · 1110 | 229 · 229 | 2331 · 2331 | 1174 · 1174 |
| UHD | 1712 · 1712 | 433 · 433 | 3407 · 3407 | 1804 · 1804 |

코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다. [FHD](faction-redraw/horde/fhd-gameplay-sample.png) · [QHD](faction-redraw/horde/qhd-gameplay-sample.png) · [UHD](faction-redraw/horde/uhd-gameplay-sample.png) · [왼쪽 코너](faction-redraw/horde/uhd-corner-left-1x.png) · [오른쪽 코너](faction-redraw/horde/uhd-corner-right-1x.png) · [칸막이](faction-redraw/horde/uhd-divider-1x.png) · [UHD 기본 부품](faction-redraw/horde/uhd-parts-dark.png)

| 해상도 | 고정 알파 차이 | 보호 구역 겹침 | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 몸통 완전 투명 | 둘레 접촉 왼쪽/오른쪽 · 제안 포함 | 제품 끝 장식만 |
|---|---:|---:|---:|---:|---:|---:|---:|
| FHD | 0 px | 0 px | 255 | 7.17∶1 | 92.1818% | 12 / 11 px | 12 / 11 px |
| QHD | 0 px | 0 px | 255 | 6.89∶1 | 86.0496% | 15 / 14 px | 0 / 0 px |
| UHD | 0 px | 0 px | 255 | 5.66∶1 | 86.0309% | 22 / 25 px | 0 / 0 px |

세 채팅창의 바탕은 RGBA(26, 15, 11, 92)다. 기본 부품 660장 검사 오류 0개, 배치 시험 18/18·8/8, 상태띠 PASS. 문장 3장의 바이트가 기준판과 일치한다. [픽셀별 측정](faction-redraw/horde/checks.json) · [§6 명령과 결과](faction-redraw/horde/section-6.json)

**열린 물음 1개.** QHD·UHD의 망치 덮개까지 담은 이음 그림은 등록 파일의 좌표대로 게임에 배치해야 한다. 이 작업은 Claude가 맡는다.

세 해상도에서 둘레 틀의 바닥 금속선을 같은 결로 화면 끝까지 이었다. 둠해머와 깃천은 원래 위치에 있다. 승인판과 비교해 양끝 장식 및 연결 그림에서 지정한 줄 밖의 픽셀 차이는 0개다. 채팅 윗띠의 시작 행은 FHD 1,920열 모두 y=856, QHD 2,560열 모두 y=1182, UHD 3,840열 모두 y=1816으로 측정했다. 양쪽 이음 직전·직후 열의 행별 RGBA와 색 차이는 픽셀별 측정의 `chat-top-full-width`에 있다.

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
