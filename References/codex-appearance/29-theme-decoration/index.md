# 오크 한 종 · 도미노스에서 채팅 윗틀로 내려오는 견본

**사용자 선택**. 오크 코너는 가운데 겹철판을 직각으로 접합한 형태로 확정했다. 하단 구획의 테두리와 세로 구분선에는 코너 철판의 검은 쇳결과 닳은 모서리의 금속빛을 사용한다. 채팅창 바탕은 짙은 갈색 단색(#1A0F0B)이며 불투명도는 92/255(약 36%)다. 오른쪽 3번 채팅창 안쪽 우하단에 종족 문양의 가로·세로 70%를 배치하고, 원화 알파의 최댓값을 55/255(약 22%)로 낮춘다.

**타우렌 아이디어**. 같은 코너 자리에 타우렌 토템을 세로로 반 가른 반쪽을 길게 눕혀 놓는다. 이번 단계에는 아이디어로 보관한다.

철판 원화 가운데 줄에서 좌우 부품의 넓은 가죽 끝 7.5%를 수직으로 재단했다. 원화 비율로 크기를 맞추고 도미노스 버튼을 감싸는 테두리의 바깥 세로면에 철판 단면을 맞댔다. 철판 밑변은 채팅 윗틀에 놓인다. 게임 배치 코드가 산출한 둘레 좌표로 접합 위치를 결정한다. 합성 견본에서 테두리와 맞닿는 연속 픽셀 수(알파 230 이상)는 왼쪽·오른쪽 순서로 FHD 7·7, QHD 50·50, UHD 98·99다. [선택한 좌우 겹판 원화](artwork/orc-pauldron-rails.png) · [합성 도구](tools/orc_pilot.py).

| 해상도 | 현재 끝 장식 범위 | 단축바까지 연결한 견본 | 실제 게임 배경 발췌에 합성 |
|---|---|---|---|
| 1920×1080 | [하단](orc-pilot/fhd-dark.png) | 같은 견본. 별도 연장 없음 | [게임 배경](orc-pilot/fhd-scene.png) |
| 2560×1440 | [하단](orc-pilot/qhd-dark.png) | [양쪽 각 15px 연장 제안](orc-pilot/qhd-proposal-dark.png) | [게임 배경 · 제안](orc-pilot/qhd-proposal-scene.png) |
| 3840×2160 | [하단](orc-pilot/uhd-dark.png) | [양쪽 각 113px 연장 제안](orc-pilot/uhd-proposal-dark.png) | [게임 배경 · 제안](orc-pilot/uhd-proposal-scene.png) |

**구현 경계.** 기존 부품은 제품 배치 코드에서 직접 읽는다. 별도 장식 층은 발주문 §3-2의 합성 견본이며 실제 게임에서 그릴 코드는 Claude가 담당한다. 기존 끝 상자의 좌우 한도는 화면 끝에서 각각 160/214/320px이고 단축바 외곽은 55/229/433px다. QHD·UHD의 안쪽까지 연속되는 겹판은 §3-2의 별도 제안이다. 원하는 위치는 왼쪽 QHD x=214–229, y=1110–1194 / UHD x=320–433, y=1712–1832이며, 오른쪽은 각각 x=2331–2346 / 3407–3520이다. 범위는 끝점 제외. 제안 연결 부분은 투명 PNG로 별도 보관하고, 기존 범위 장식만 [목록](ornaments.json)에 등록했다. 도미노스·기능창 좌표와 Lua는 보존했다.

**검사.** 세 해상도 모두 도미노스 외곽·보조 바·상태띠·채팅·행동·미니맵을 포함한 보호 구역과의 장식 알파 겹침 0px. 고정 부품 알파 차이 0px. 기존 문장 3장 동일. 밝기·투과 결과는 [측정값](orc-pilot/checks.json)에 있다. 하단 접합 열 72곳과 둘레 모서리·변 접점 24곳을 검사했다. [이음 검사](orc-pilot/seam-checks.json).

제품 부품 검사 660개 중 오류 0개. 배치 시험은 parts.py 17/17, run.py 8/8 통과. 제품 구성으로 배치한 그림에 새 장식을 합성했다. 게임 설치·게임 안 관측은 미수행이다.

재현은 작업 가지 루트에서 실행한다. 게임 배경 발췌가 필요하면 합성 명령에 `--game-capture`로 Claude가 보관한 R219 화면 사본 경로를 넘긴다. 이미지 보존을 위해 28번 기록은 그대로 둔다.

```text
python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/orc_pilot.py
python -B -X utf8 Collection/tools/hud_parts.py --check
python -B -X utf8 Collection/tests/composition/parts.py
python -B -X utf8 Collection/tests/composition/run.py
```
