# 도미노스에서 채팅 윗틀로 내려오는 테마 견본

## 견본 도구 · 배포 부품 합성

게임의 `Composition:Apply`가 표시한 부품·장식의 위치, 텍스처 좌표, 프레임과 표시 순서를 사용한다. horde·devil2·undead·dwarf의 수정 전 견본을 세 해상도에서 대조했다. 최종 배포 규칙(d22f2344)에서 11장은 RGB 차이 0픽셀이다. 수정 전 devil2 FHD는 x=55–60, y=850–855에서 35픽셀이 달랐다. 이전 견본은 좌측 장식을 마지막에 얹었고 게임은 그 위에 왼쪽 아래 둘레 모서리를 그린다. 35개 좌표 모두에서 이전 RGB는 장식과, 새 RGB는 둘레와 일치한다. R341 재단은 해당 레일만 전경 이음으로 옮겼다. 세 해상도의 좌우 끝과 칸막이 원배율 36장을 함께 보관했다. [측정값·이미지 해시·원배율 좌표](Codex/results/shipped-sample-parity/checks.json) · [견본과 원배율 그림](Codex/results/shipped-sample-parity)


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

## undead · 검수 23:2x — undead


칸막이 머리 네 장의 윗부분은 서로 다른 원화에서 재단하고, 아래쪽 물길은 공용 기둥의 첫 노출 행에 맞췄다. 세 해상도 12개 접합부에서 경계 양쪽의 RGB 차이는 0픽셀이다. 기둥의 각 물줄기에서 머리 윗입술까지 초록 픽셀이 이어진다. 공용 기둥 세 장은 수정 전 해시와 일치한다.

오른쪽 받침 판에는 손과 손 사이로 떨어지는 물줄기를 더했다. 완성 견본에서 검증한 독립 물줄기는 해상도마다 3개다. 그중 가장 짧은 연속 구간은 FHD 10, QHD 13, UHD 11픽셀이다. 네 머리와 전신 기둥을 각각 원배율로 볼 수 있다. 언데드 부품 규격 검사 문제 0건. 저장소 전체 검사에서는 얼라이언스의 미적용 확장이 남는다.

| 해상도 | 배포 부품 합성 | 1:1 확대 | 상태띠 흰 글자 최소 명암비 |
|---|---|---|---:|
| FHD | [전체](race-redraw/undead/fhd-gameplay-sample.png) | [왼쪽](race-redraw/undead/fhd-corner-left-1x.png) · [오른쪽](race-redraw/undead/fhd-corner-right-1x.png) · [기둥 1](race-redraw/undead/fhd-divider1-1x.png) · [기둥 2](race-redraw/undead/fhd-divider2-1x.png) · [기둥 3](race-redraw/undead/fhd-divider3-1x.png) · [기둥 4](race-redraw/undead/fhd-divider4-1x.png) | 11.64∶1 |
| QHD | [전체](race-redraw/undead/qhd-gameplay-sample.png) | [왼쪽](race-redraw/undead/qhd-corner-left-1x.png) · [오른쪽](race-redraw/undead/qhd-corner-right-1x.png) · [기둥 1](race-redraw/undead/qhd-divider1-1x.png) · [기둥 2](race-redraw/undead/qhd-divider2-1x.png) · [기둥 3](race-redraw/undead/qhd-divider3-1x.png) · [기둥 4](race-redraw/undead/qhd-divider4-1x.png) | 11.47∶1 |
| UHD | [전체](race-redraw/undead/uhd-gameplay-sample.png) | [왼쪽](race-redraw/undead/uhd-corner-left-1x.png) · [오른쪽](race-redraw/undead/uhd-corner-right-1x.png) · [기둥 1](race-redraw/undead/uhd-divider1-1x.png) · [기둥 2](race-redraw/undead/uhd-divider2-1x.png) · [기둥 3](race-redraw/undead/uhd-divider3-1x.png) · [기둥 4](race-redraw/undead/uhd-divider4-1x.png) | 11.88∶1 |

배포 텍스처를 Lua 배치로 게임 배경에 합성했다. 세 해상도 상태띠의 전체 폭에서 최소 알파 255. 테마 검사 894/894. [픽셀 검사](race-redraw/undead/checks.json) · [공통 시험](race-redraw/undead/section-6.json) · [배치와 재단 좌표](race-redraw/undead/sample-sources.json) · [기본 부품](race-redraw/undead/uhd-parts-dark.png) · [작화 기록](artwork/race-redraw/undead/prompt-set.json)

## troll · 2026-12-03

도미노스 옆의 목각 부두 가면은 위로 휜 상아 엄니와 깃털을 쓰고 있다. 눈과 입의 청록빛 연기, 구슬·뼈·작은 해골을 엮은 줄이 가면 주변에 보인다. 낮아지는 나무 받침에는 밧줄이 감겨 있고, 기둥에 쌓인 작은 얼굴 사이로 덩굴이 이어진다.

코드 배치에 TGA를 합성한 시뮬레이션이며 게임 갈무리가 아니다.

| 해상도 | 전체 견본 | 왼쪽 · 오른쪽 · 칸막이 원배율 | 채팅 윗띠 y | 상태띠 최소 알파 | 흰 글자 최소 명암비 | 위 띠 몸통 투명 |
|---|---|---|---:|---:|---:|---:|
| FHD | [전체](race-redraw/troll/fhd-gameplay-sample.png) | [왼쪽](race-redraw/troll/fhd-corner-left-1x.png) · [오른쪽](race-redraw/troll/fhd-corner-right-1x.png) · [칸막이](race-redraw/troll/fhd-divider-1x.png) | 856 | 255 | 9.72∶1 | 98.41% |
| QHD | [전체](race-redraw/troll/qhd-gameplay-sample.png) | [왼쪽](race-redraw/troll/qhd-corner-left-1x.png) · [오른쪽](race-redraw/troll/qhd-corner-right-1x.png) · [칸막이](race-redraw/troll/qhd-divider-1x.png) | 1182 | 255 | 9.26∶1 | 97.10% |
| UHD | [전체](race-redraw/troll/uhd-gameplay-sample.png) | [왼쪽](race-redraw/troll/uhd-corner-left-1x.png) · [오른쪽](race-redraw/troll/uhd-corner-right-1x.png) · [칸막이](race-redraw/troll/uhd-divider-1x.png) | 1816 | 255 | 8.18∶1 | 96.91% |

§6 부품 660장 오류 0개, 배치 시험 18/18·8/8. §7과 테마별 검사 792/792. 고정 알파 차이와 액션 버튼 겹침은 모두 0 px다. [측정 결과](race-redraw/troll/checks.json) · [§6 실행 결과](race-redraw/troll/section-6.json) · [UHD 기본 부품](race-redraw/troll/uhd-parts-dark.png) · [원화 기록](artwork/race-redraw/troll/prompt-set.json)

**게임 반영 대기.** QHD 양쪽 15 px와 UHD 양쪽 113 px의 이음 장식 배치는 Claude가 맡는다.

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

## devil2 · 데빌 어깨 판 없앰 (R341)


둠해머는 승인 위치와 크기를 유지했다. 샬라메인은 R356에서 QHD·UHD 를 키웠다. 검날이 시작하는 열(가드 끝 바로 다음 열)이 도미노스 둘레 바깥 오른쪽 끝에 오고, 검끝이 화면 마지막 열에 닿는 균일 배율이다(QHD 0.559 · UHD 1.056). FHD 는 그 규칙이면 검이 작아져 이전 배율 0.378 을 그대로 두고, 검끝을 화면 마지막 열에 맞췄다. 남는 길이는 둘레 아래로 들어간다. 레일 위에서는 devil2의 좌우 끝 부품에서 판 알파만 지웠다. 그 아래 레일과 무기 사이에는 게임 배경이 보인다. 두 무기와 레일을 원본에서 재조립해 비교한 잔여 판 화소는 0개다.

FHD 왼쪽 끝 장식의 둘레 바깥 상자 안에서 알파가 0보다 큰 픽셀은 0개다. 모서리의 6×6 레일은 별도 이음 조각이 담당한다. 둘레 바깥 오른쪽 끝보다 왼쪽에 있는 검 화소는 높이와 상관없이 모두 지웠다. 그래서 손잡이와 가드는 버튼 사이 틈에도, 둘레 윗선 위에도 보이지 않는다. 버튼 36칸의 가시 겹침은 해상도마다 0픽셀이다. 기본 부품 48장 중 42장은 승인 데빌과 바이트가 같고, 좌우 끝 부품 6장은 레일 위 알파만 다르다. 배포본과 스테이징 사본은 전부 일치한다.

devil2 부품 검사와 저장소 전체 부품 663장의 규격 검사를 모두 통과했다.

| 해상도 | 배포 부품 합성 | 1:1 확대 | 상태띠 흰 글자 최소 명암비 |
|---|---|---|---:|
| FHD | [전체](faction-redraw/devil2/fhd-gameplay-sample.png) | [왼쪽](faction-redraw/devil2/fhd-corner-left-1x.png) · [오른쪽](faction-redraw/devil2/fhd-corner-right-1x.png) · [칸막이](faction-redraw/devil2/fhd-divider-1x.png) | 14.86∶1 |
| QHD | [전체](faction-redraw/devil2/qhd-gameplay-sample.png) | [왼쪽](faction-redraw/devil2/qhd-corner-left-1x.png) · [오른쪽](faction-redraw/devil2/qhd-corner-right-1x.png) · [칸막이](faction-redraw/devil2/qhd-divider-1x.png) | 15.27∶1 |
| UHD | [전체](faction-redraw/devil2/uhd-gameplay-sample.png) | [왼쪽](faction-redraw/devil2/uhd-corner-left-1x.png) · [오른쪽](faction-redraw/devil2/uhd-corner-right-1x.png) · [칸막이](faction-redraw/devil2/uhd-divider-1x.png) | 14.56∶1 |

배포 텍스처를 Lua 배치로 게임 배경에 합성했다. 세 해상도 상태띠의 전체 폭에서 최소 알파 255. 테마 검사 727/727. [픽셀 검사](faction-redraw/devil2/checks.json) · [공통 시험](faction-redraw/devil2/section-6.json) · [배치와 재단 좌표](faction-redraw/devil2/sample-sources.json) · [기본 부품](faction-redraw/devil2/uhd-parts-dark.png) · [작화 기록](artwork/faction-redraw/devil2/prompt-set.json)

## dwarf · 검수 00:0x — dwarf 4차 (2026-12-04)

모루의 검은 쇠를 참고해 그린 잔결을 해상도별로 원배율 재단했다. 둘레 하단 타일, 아래 모서리, 어깨 쪽 띠와 양 끝 마개의 윗행에 같은 세기로 입혔다. 어깨 장식과 이음 조각이 그 위를 덮는 자리에도 같은 결을 이었다. [잔결 원화](artwork/race-redraw/dwarf/00-0x-rail-grain.png) · [제작 기록](artwork/race-redraw/dwarf/prompt-set.json)

표의 수치는 보이는 행마다 잰 밝기 표준편차의 최솟값과 최댓값이다(밝기 0–255, 목표 2–3.5). 견본은 배포 텍스처를 Lua의 실제 표시 순서대로 게임 배경에 합성했다.

| 해상도별 견본 | 둘레 하단 타일 | 띠와 양 끝 마개 | 합성된 양쪽 어깨 | 1:1 보기 | 상태띠 흰 글자 최소 명암비 |
|---|---:|---:|---:|---|---:|
| [FHD](race-redraw/dwarf/fhd-gameplay-sample.png) | 2.70–2.87 | 2.41–3.31 | 2.41–3.02 | [띠](race-redraw/dwarf/fhd-band-1x.png) · [왼쪽](race-redraw/dwarf/fhd-corner-left-1x.png) · [오른쪽](race-redraw/dwarf/fhd-corner-right-1x.png) · [칸막이](race-redraw/dwarf/fhd-divider-1x.png) | 6.45∶1 |
| [QHD](race-redraw/dwarf/qhd-gameplay-sample.png) | 2.60–2.88 | 2.33–2.97 | 2.57–2.95 | [띠](race-redraw/dwarf/qhd-band-1x.png) · [왼쪽](race-redraw/dwarf/qhd-corner-left-1x.png) · [오른쪽](race-redraw/dwarf/qhd-corner-right-1x.png) · [칸막이](race-redraw/dwarf/qhd-divider-1x.png) | 4.67∶1 |
| [UHD](race-redraw/dwarf/uhd-gameplay-sample.png) | 2.67–2.84 | 2.28–3.10 | 2.62–2.89 | [띠](race-redraw/dwarf/uhd-band-1x.png) · [왼쪽](race-redraw/dwarf/uhd-corner-left-1x.png) · [오른쪽](race-redraw/dwarf/uhd-corner-right-1x.png) · [칸막이](race-redraw/dwarf/uhd-divider-1x.png) | 4.62∶1 |

UHD x=433의 양쪽 64픽셀에서 행 표준편차 차이는 최대 0.43, 행 평균 밝기 차이는 최대 0.39였다. 세 해상도 모두 원배율에서 경계를 가로질러 잔결이 이어졌고, 64픽셀마다 되풀이되는 모양은 눈에 띄지 않았다.

드워프 검사 835/835. 제품 부품과 장식 95장을 수정 전과 대조해 알파 차이 0픽셀을 확인했다. 견본의 띠 바깥 차이와 보호 구역 겹침은 각각 0픽셀이고 상태띠 최소 알파는 255다. 드워프 부품 검사와 저장소 전체 부품 663장의 규격 검사를 모두 통과했다. 배치 시험 18/18·9/9, 장식 데이터 검사 `differing=0`. [픽셀 검사](race-redraw/dwarf/checks.json) · [공통 시험](race-redraw/dwarf/section-6.json) · [배치와 재단 좌표](race-redraw/dwarf/sample-sources.json) · [기본 부품](race-redraw/dwarf/uhd-parts-dark.png)

Claude 후속 작업은 둘레 하단이 64픽셀보다 긴 텍스처를 받을 수 있게 하는 코드 변경이다.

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

## alliance · 처음 원화 alliance-whole.png (R329) · 검수 21:4x·21:5x


처음 원화와 지정된 재질 견본 네 장을 픽셀로 대조했다. 원화에서 양끝 레일 구간의 주물과 잎, 개구부의 가는 금 테, 네 칸막이의 T자 연결부를 재단했다. 레일 위로 휘어 오르던 어깨 은판(내리막 경사)은 R356에서 뺐고, 레일 구간은 배포하는 끝 장식과 이음 조각에 남아 둘레와 이어진다. 검은 샬라메인 캡처 한 장을 손잡이 중심선으로 길게 나눈 두 반쪽이다. 왼쪽은 위쪽 절반(좌우 반전), 오른쪽은 아래쪽 절반(위아래 반전)이고, 두 반쪽은 같은 배율에 같은 원본 열을 기준으로 놓았다. 오른쪽은 절단면이 레일에 앉는다. 왼쪽은 날 몸통 아래가 비어 있는 컷이라, 몸통의 가장 낮은 불투명 가장자리가 레일 윗선에 닿도록 내렸다(FHD·QHD·UHD 2·4·6픽셀). 그래서 레일과 겹치는 아래 얇은 띠와, 몸통과 이어지지 않은 가시 조각은 지웠다. 왼쪽 날의 안쪽 끝은 위쪽 절반의 고리 구멍 때문에 둘레보다 UHD 37 · QHD 19픽셀 앞에서 멈추고, 고리 쪽 끝(원본 342-375열, UHD x 347-379)은 원화 자체의 곡선을 따라 레일 윗선 위로 1-2픽셀 올라간다. 왼쪽 날의 바깥 끝은 아래 얇은 띠가 지워져 UHD x=109 · QHD 58 · FHD 34 에서 끝난다. QHD·UHD 는 검날이 시작하는 열이 커진 둘레의 바깥 끝에 오고 오른쪽 검끝이 화면 마지막 열에 닿는 균일 배율로 붙였다(QHD 0.532 · UHD 1.017). FHD 는 이전 배율 0.307 을 그대로 두고 오른쪽 검끝만 화면 마지막 열에 맞췄다. 둘레 바깥 좌우 끝 사이에 드는 검 화소는 높이와 상관없이 그리지 않는다. 세 해상도에서 둘레와 버튼 36칸의 겹침은 각각 0픽셀이다. [처음 원화](faction-pilot/inputs/alliance/alliance-whole.png) · [부품과 장식 재단 기록](faction-redraw/alliance/round2-sources.json)

채팅 바탕은 원화에서 남색 마블 128×128픽셀을 잘라 좌우·상하로 맞붙인 256×256 타일이다. 배포 타일의 RGB와 원화의 차이는 0픽셀이다. 투명도는 바탕 부품의 알파 241/255로 정했다. 세 해상도의 채팅 세 칸 가운데 48×48픽셀씩 측정한 결과, 목표색 (11, 20, 33)에서 채널당 최대 차이는 5.39였다. 밝기 표준편차는 2.08–2.34, 흰 글자 명암비는 17.38∶1 이상이다.

게임 코드에 적용된 둘레 두께는 FHD·QHD·UHD 순서로 14·19·28픽셀(기본값에서 바깥으로 8·11·16픽셀 추가), 채팅 글자 여백은 10·14·20픽셀이다. 네 모서리 부품의 둥근 바깥 끝은 투명하다. 바탕 부품 `pane_backing`은 채팅 세 칸에만 깔고, 위쪽 보조 바에는 바탕을 깔지 않는다. [Claude 적용값](faction-redraw/alliance/theme-extensions.json)

게임 코드의 Alliance 선언과 전달한 설정 파일의 값이 일치한다. 세 견본은 배포 텍스처와 게임의 Lua 배치 함수로 합성했다. 공식 부품 검사는 Alliance 54장과 저장소 전체 660장에서 문제 0건을 기록했다. 게임 클라이언트에서의 육안 확인은 별도다.

| 해상도 | 배포 부품 합성 | 1:1 확대 | 상태띠 흰 글자 최소 명암비 |
|---|---|---|---:|
| FHD | [전체](faction-redraw/alliance/fhd-gameplay-sample.png) | [왼쪽](faction-redraw/alliance/fhd-corner-left-1x.png) · [오른쪽](faction-redraw/alliance/fhd-corner-right-1x.png) · [칸막이](faction-redraw/alliance/fhd-divider-1x.png) · [검 아래](faction-redraw/alliance/fhd-under-sword-1x.png) · [채팅](faction-redraw/alliance/fhd-chat-detail-1x.png) · [모서리 24곳](faction-redraw/alliance/fhd-chat-frame-corners-1x.png) | 9.10∶1 |
| QHD | [전체](faction-redraw/alliance/qhd-gameplay-sample.png) | [왼쪽](faction-redraw/alliance/qhd-corner-left-1x.png) · [오른쪽](faction-redraw/alliance/qhd-corner-right-1x.png) · [칸막이](faction-redraw/alliance/qhd-divider-1x.png) · [검 아래](faction-redraw/alliance/qhd-under-sword-1x.png) · [채팅](faction-redraw/alliance/qhd-chat-detail-1x.png) · [모서리 24곳](faction-redraw/alliance/qhd-chat-frame-corners-1x.png) | 9.10∶1 |
| UHD | [전체](faction-redraw/alliance/uhd-gameplay-sample.png) | [왼쪽](faction-redraw/alliance/uhd-corner-left-1x.png) · [오른쪽](faction-redraw/alliance/uhd-corner-right-1x.png) · [칸막이](faction-redraw/alliance/uhd-divider-1x.png) · [검 아래](faction-redraw/alliance/uhd-under-sword-1x.png) · [채팅](faction-redraw/alliance/uhd-chat-detail-1x.png) · [모서리 24곳](faction-redraw/alliance/uhd-chat-frame-corners-1x.png) | 9.19∶1 |

배포 텍스처를 Lua 배치로 게임 배경에 합성했다. 세 해상도 상태띠의 전체 폭에서 최소 알파 255. 테마 검사 577/577. [픽셀 검사](faction-redraw/alliance/checks.json) · [공통 시험(R350 이전 기록)](faction-redraw/alliance/section-6.json) · [배치와 재단 좌표](faction-redraw/alliance/sample-sources.json) · [기본 부품](faction-redraw/alliance/uhd-parts-dark.png) · [작화 기록](artwork/faction-redraw/alliance/prompt-set.json)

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
