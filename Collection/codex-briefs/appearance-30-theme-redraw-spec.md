# Codex 외관 명세 — 13개 테마 하단 다시 그리기 마무리 (Phase 27 Step 81)

받는 쪽: Codex. 보내는 쪽: Claude 세션. 작업 자리: 가지 `codex/theme-redraw-20261127`, 작업 폴더 `D:/Projects/Project_WF/_local_only/rf27`(기준 `feaf3e94`, 이 명세를 쓴 때 HEAD `2ed5e5f5`). 이 문서가 할 일 전부다. 작업 중에 묻지 말고, 이 문서의 숫자·규칙과 승인 견본으로 판단해 끝까지 간다. 명령은 모두 작업 폴더 루트에서 돌린다.

## 1. 목적과 사용자 판정

1. 목적: 남은 10개 테마를 `9313a13a` 의 구획 숫자 그대로(4절), 이 문서 3절의 컨셉으로, FHD·QHD·UHD 각각 따로 그려 제품 부품으로 싣는다.
2. 사용자 판정(원문):
   - R266 「9313a13a 구획 규격 준수 우수 · 477eb062 컨셉 우수」.
   - R268 「니가 각 종적 컨셉에 맞게 명확한 구획 명세와 컨셉을 쥐여줘봐. 원화중에 살릴 것은 이제 나이트 엘프 밖에 없더라. 나머지는 원화 자체에서 컨셉이 전혀 종족을 떠올릴수가 없엇어」 — **그래서 `477eb062` 종족 원화는 나이트 엘프만 컨셉 원본으로 쓴다. 나머지 테마는 3절의 컨셉을 쓴다.**
   - R268 「저새끼가 구획 명세 지키는 꼴과 상태띠 불투명 옵션을 이해 못하는…」 — 구획은 4절 숫자, 상태띠는 5절 한 규칙뿐이다.
   - R269 「얼라이언스도 거의 다 도달하긴 했었거든.」 — **얼라이언스는 새 컨셉이 아니다.** `2ed5e5f5` 의 지금 모습·재질을 그대로 두고 이 명세의 숫자·상태띠 규칙·확인에 맞추기만 한다.
3. 그리는 법(Codex 요청 대장 `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/Codex/results/REQUEST_LEDGER_phase34.2.md` 의 사용자 원문):
   - R7 「구획·두께·부품 규격은 9313a13a … 한 픽셀도 바꾸지 말고 … 13종 × 3해상도로 다시 그려라. 늘려 쓰지 말고 해상도마다 따로 그린다.」
   - R29 「왜 자꾸 원화를 그대로 늘려서 혹은 잘라서 이동시켜서 재활용하려고 하냐고」 — 이미 있는 그림 픽셀의 확대·자르기·이동·뒤집기·재색으로 만들지 않는다. 그 해상도에서 새로 그린다.
   - R14 「도미노스 테두리에 직각으로 붙게 하고 그 도미노스를 감싸는 덮는 테두리에 붙이라고」.
   - R11 「원화의 도미노스 단축바에서 스무스하게 떨어지는 형태를 참조해」 · R27 「코너 마무리하는커브를 한가운데 가져오는게 말이돼?」 — 코너는 단축바 둘레 틀에서 화면 끝 쪽으로 낮아지고, 마지막 커브는 화면 양끝에서 끝난다.
   - R10·R45 소환수 칸을 그리지 않는다 · R28 「도미노스 옆에 왜 빈공백칸을두는건데?」 — 빈 사각 틀을 두지 않는다.
   - R16 채팅창 「반투명 색」 · 우하단 문장 「70,70프로 보이게 반투명 배치」.

## 2. 손대지 말 것 (모두 6절의 명령으로 확인)

1. 승인한 세 테마는 승인 커밋 그대로 둔다. 방법의 본보기로만 쓴다.
   - devil — `d4bcae92`(R41 「데빌 완료 호드 얼라 진행」): `Collection/AddOns/DevilForever_Appearance/Themes/devil/Parts/` · `Themes/devil/Ornaments/`.
   - orc — `aca43980`: `Themes/orc/Parts/` · `Themes/orc/Ornaments/`.
   - tauren — `2c1e73df`: `Themes/tauren/Parts/` · `Themes/tauren/Ornaments/`.
   - `References/codex-appearance/29-theme-decoration/ornaments.json` 의 `devil`·`orc`·`tauren` 항목.
   - 이 세 테마의 제작 도구는 제품 파일을 다시 쓴다(`tools/orc_pilot.py:147`, `:192`). `orc_pilot.py`·`tauren_pilot.py` 는 돌리지 않는다. `devil_redraw.py` 는 `--output <새 임시 폴더>` 로만 돌린다(`tools/devil_redraw.py:464`).
2. `.lua`·`Collection/tests/`·`Collection/tools/` 는 고치지 않는다. 작업 가지 `Composition.lua` 의 오크 리벳 줄(`382a0d8d`)도 되돌리지 않는다. 코드가 필요하면 그 테마 절의 「열린 물음」에 적는다(코드와 자리는 Claude 몫 — R162).
3. 좌표 `References/codex-appearance/29-theme-decoration/geometry.json` 과 프리셋을 고치지 않는다.
4. 문장 `deck_crest.tga` 를 고치지 않는다.
5. 고정 알파: `Collection/codex-briefs/appearance-29-theme-decoration.md:54` 원문 「알파 모양을 바꾸지 않는 부품: `deck_fill` · `deck_cap_*` · `deck_joint` · `rivet` · `surround_*`, 그리고 `band_fill` 의 테마 띠·금속 줄(fhd 줄 114–124 · qhd 132–144 · uhd 188–204). 이 부분은 RGB(색·명암·무늬)만 테마마다 다르게 하고 알파는 지금 판과 픽셀 단위로 같게 둔다」. 「지금 판」 = `9313a13a`(`git show 9313a13a:<경로>` — `tools/orc_pilot.py:28-32` 방법). 예외는 둘뿐: 상태띠 줄은 알파 255(5절), 얼라이언스 `rivet.tga` 는 투명 빈 부품(R44 「스터드 없애 얼라에 왠 스터드?」).
6. 게임 폴더(`World of Warcraft\_forever_\…`)에 설치하지 않는다. 다른 가지에 병합하지 않는다. 푸시는 하지 않아도 된다. 작업 중 파일을 지우지 않는다(새로 돌릴 때는 새 폴더).

## 3. 컨셉

### 3-1. 컨셉 원본

| 테마 | 상태 | 컨셉 원본 |
|---|---|---|
| `devil` · `orc` · `tauren` | 승인 — 손대지 않음 | 방법의 본보기. 오크 `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/orc-pilot/uhd-proposal-scene.png` · 타우렌 `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/tauren-pilot/uhd-approved-footer.png` · 데빌 `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/devil-redraw/uhd-gameplay-sample.png` |
| `alliance` | 마무리 — 지금 모습 그대로 | `2ed5e5f5` 의 지금 부품과 견본. 넓은 은빛 어깨가 단축바 둘레 틀에서 채팅 윗틀로 낮아지고, 굽은 자리에 잎 세 장, 채팅 안쪽 테를 가는 금선이 돈다(`…/29-theme-decoration/index.md:13` 「얇은 금선, 은빛 받침 아래 어두운 면, 굽은 곳의 잎 세 장」 · 왼쪽 원배율 `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/uhd-gameplay-left-1x.png` · 상태띠 `D:/Projects/Project_WF/_local_only/rf27/References/codex-appearance/29-theme-decoration/faction-redraw/alliance/uhd-status-material-1x.png`) |
| `nightelf` | 새로 | 원화 `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/nightelf-whole.png`(R268 에서 살린 유일한 원화) · 목업 `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/screens/uhd-nightelf.png` · 24번 표 원문 「단축바 양끝과 채팅 모서리를 감는 뿌리·잎」 · 사용자 R4 「나이트 엘프는 풀잎」 |
| `horde` · `human` · `dwarf` · `gnome` · `troll` · `undead` · `skyborne` · `skyborne-horde` | 새로(horde 는 지금 그림을 이 컨셉으로 다시) | 3-2 의 컨셉(Claude 가 정함). `477eb062` 원화·24번 목업은 쓰지 않는다 |

### 3-2. 테마별 컨셉 (Claude 가 정한 미술 방향)

이 컨셉은 각 종족의 수도 건축과 진영 문장에서 잘 알려진 겉모양을 말로 옮긴 미술 방향이다. 단 `skyborne`·`skyborne-horde` 두 줄은 알려진 수도·문장에서 가져온 것이 아니라 Claude 가 정한 방향이다(행 머리에 「Claude 방향」 표시). 다른 그림을 베끼지 않는다. 색 값은 기준이며 명암·마모는 그 주위로 그린다. 사용자 지정(Codex 요청 대장 R4 원문 「인간은 성곽 / 드워프는 인관과 유사한데 니가 추가 디테일잡고 / 언데드는 녹색 오염된 물이 일부 흘러내리는것」, R25 호드 「그 색 배열을 오크 색감으로 가져간다고」)을 담았다. 모든 테마 공통 자리: **코너** = 단축바 둘레 틀 바깥 세로면에 직각으로 맞댄 넓은 단면에서 화면 끝으로 낮아지는 판 · **칸막이** = 4절 칸막이 폭 안의 기둥 + 윗머리·발 장식 · **끝 마감(`band_cap_*`)** = 코너가 화면 끝에서 끝나는 마지막 커브 · **상태띠** = 5절.

| 테마 | 재질과 색 | 대표 무늬 | 코너 판 | 칸막이 (윗머리 · 기둥 · 발) | 끝 마감 | 상태띠 | 채팅 바탕(알파 92) |
|---|---|---|---|---|---|---|---|
| `horde` | 그을린 단조 철 `#2A2522`, 닳은 모서리 쇳빛 `#8A7F72`, 적갈색 무두질 가죽 `#6E2A1C`, 짙은 붉은 천 `#8E1F17`, 놋쇠 징 `#A07A3A` | 철판 윗가장자리의 짧은 삼각 가시 줄, 가죽끈 X 묶음, 끝이 두 갈래로 갈라진 붉은 천 | 겹친 두 철판의 넓은 단면 + 윗가장자리 가시 셋 + 가죽끈 X 묶음 · 화면 끝으로 낮아짐 | 짧은 가시 한 쌍 · 검은 철 기둥에 붉은 가죽 띠 두 번 감김 · 쇠 받침 | 철판 끝이 아래로 접히며 끝남, 접힌 면에 붉은 천 끝자락 | 검은 철 결 + 가는 적갈색 가죽 띠 한 줄 + 맨 아래 닳은 쇳빛 1 px | `#1A0F0B` |
| `human` | 흰 석회암 `#C9C3B4`, 돌 그늘 `#7D786E`, 남청 천 `#22406E`, 금 테 `#C8A24A` | 성벽 성가퀴(네모 이빨 위 가장자리), 작은 아치 창, 돌 블록 이음, 금 테 두른 남청 천 | 반쪽 원통 망루 단면(성가퀴 셋 + 아치 창 하나) · 성벽이 계단식으로 낮아져 채팅 윗틀에 앉음 | 작은 성가퀴 · 블록 이음 보이는 돌 기둥 · 받침돌 | 계단식 성벽 마지막 단 | 남청 천 + 위아래 금 테 1–2 px + 돌 테 | `#101A2A` |
| `dwarf` | 짙은 화강암 `#4A4644`, 깎은 면 `#7C7670`, 청동 `#9C6B32`, 짙은 구리 `#6A3E22` | 계단식으로 모를 깎은 각진 돌덩이, 돌을 물고 있는 청동 꺾쇠, 팔각 볼트 머리, 삼각 청동 받침. 인간과 달리 아치·흰 돌 없이 무겁고 각지고 어둡게 | 계단식 각진 돌 단 + 청동 꺾쇠 둘 + 팔각 볼트 | 팔각 볼트 머리 · 청동 띠 세 줄이 감은 돌 기둥 · 삼각 청동 받침 | 각진 돌 단의 마지막 모서리 | 어두운 돌 결 + 청동 선 1 px | `#14110F` |
| `gnome` | 황동 `#B08A3E`, 어두운 강철 `#3A3D44`, 보라 판 `#4B2F63`, 청록 도관 칠 `#2E8C8A`(빛나지 않는 칠) | 맞물린 톱니바퀴, 리벳 박은 판, 가는 도관과 이음 고리. 둥근 버튼처럼 보이는 원판은 그리지 않는다 | 큰 톱니 반쪽 단면(이빨이 바깥) + 작은 톱니가 맞물려 낮아짐 + 둘레를 도는 청록 도관 | 작은 톱니 반쪽 · 강철 기둥 + 황동 띠 + 세로 청록 도관 · 황동 받침 | 마지막 작은 톱니 반쪽 | 리벳 박은 강철판 결 + 황동 아랫선 | `#15111C` |
| `troll` | 짙은 목재 `#3B2A1E`, 바랜 상아 `#D8CBA8`, 청록 칠 `#2F7F7A`, 붉은 흙 칠 `#8A3B26`, 밧줄 `#A98E5E` | 지그재그 새김, 교차 밧줄 매듭, 바깥으로 휜 엄니 한 쌍, 삼각 상감 | 밧줄로 묶은 통나무 단면 + 화면 바깥쪽으로 휜 상아 엄니 둘 + 지그재그 새김 | 교차 밧줄 매듭 · 나무 기둥 + 청록 삼각 상감 · 밧줄 감은 발 | 지그재그로 깎은 통나무 끝 | 어두운 나무 결 + 낮은 대비의 청록·붉은 흙 지그재그 띠 | `#0F1615` |
| `undead` | 검은 돌 `#2B2A2E`, 녹슨 철 `#5C4A3A`, 뼈색 `#BDB49A`, 탁한 초록 물 `#5E9A3A` | 뾰족한 고딕 아치, 갈비뼈 같은 철 리브, 이음새에서 짧게 흘러내리는 초록 물줄기(R4) | 뾰족 아치 반쪽 단면 + 아치 홈에 고인 초록 물이 한 줄로 흘러 채팅 윗틀 위에서 멈춤(채팅 안쪽으로 넘지 않음) | 뾰족 아치 머리 · 검은 돌 기둥 + 녹 줄 + 초록 물 자국 하나 · 돌 받침 | 아치 리브의 마지막 갈비뼈 | 검은 돌 결 + 녹슨 철 아랫선 | `#101211` |
| `skyborne` (Claude 방향) | 은청 금속 `#A9B8C8`, 깊은 남청 `#1E2F4A`, 구름빛 `#E6EEF3`, 하늘 파랑 홈 `#4F8FC0` | 조개껍데기처럼 겹친 곡선 세 겹, 평행한 바람결 홈, 깃털 끝 | 겹친 곡선 날개 단면이 바깥으로 휘며 낮아짐 + 바람결 홈 두 줄 | 작은 깃털 날개 한 쌍 · 은청 기둥 + 곡선 홈 · 곡선 받침 | 깃털 끝 곡선 | 남청 결 + 은빛 아랫선 | `#0E1622` |
| `skyborne-horde` (Claude 방향) | 청동 `#8C5A2B`, 붉은 목재 `#6B2E1E`, 청록 상감 `#2E7D73`, 상아 깃 `#D6C9A6` | 나무에 깊게 새긴 소용돌이 바람결, 청동 테, 청록 상감 선 | 소용돌이 새김 목재 날개 단면 + 청동 모서리 덮개 | 작은 소용돌이 · 붉은 나무 기둥 + 소용돌이 새김 + 청동 띠 · 청동 받침 | 말려 들어가는 소용돌이 끝 | 붉은 나무 결 + 청동 아랫선 + 가는 청록 선 | `#160F0C` |

- horde 의 형상 기준: 사용자 R25 「디자인은 그냥 데빌에 색깔놀이한 느낌으로 진영을 가져갈건데?」 에 따라 코너·끝 마감의 큰 윤곽은 승인 데빌(`d4bcae92`)과 같은 흐름으로 두고, 위 표의 재질·무늬로 새로 그린다.
- 위 표에 없는 세부는 승인 견본(오크 = 겹친 철판 단면과 세로바 겹철판, 타우렌 = 누운 반쪽 토템과 기둥 윗날개)처럼 「재질의 두께와 닳은 모서리가 실제 표시 크기에서 읽히게」 정한다.

## 4. 구획 명세 (숫자 = 원본에서 읽은 값 · 바꾸지 않음)

원본(읽기만): `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/geometry.json`(작업 가지 `References/codex-appearance/29-theme-decoration/geometry.json` 과 같은 내용) · `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/index.md` · `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/DevilForever_Appearance/Composition.lua` · `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/tools/hud_parts.py` · `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-29-theme-decoration.md`. 사각형은 `(x1, y1, x2, y2)` 화면 물리 픽셀, 왼쪽 위 원점, 오른쪽·아래 끝은 포함 안 함. 부품 크기와 캔버스는 `python -I Collection/tools/hud_parts.py --spec`(`Composition.lua:36-55`).

### 4-1. FHD 1920×1080 — 테두리 6

| 항목 | 값 | 원본 |
|---|---|---|
| 위 띠 · 받침 | y 736–860 · 860–1074 | `surface_bounds` |
| 테마 띠(ribbon) | (0, 850, 1920, 860) | `ribbon` |
| 채팅 칸 윗변(두 금속 줄) | y 854–866 = 12 px | `appearance-29…md:27` |
| 채팅1 바깥 · 안쪽 | (0, 860, 437, 1052) · (6, 866, 431, 1046) | `panels.chat1` |
| 채팅2 바깥 · 안쪽 | (439, 860, 876, 1052) · (445, 866, 870, 1046) | `panels.chat2` |
| 행동 바깥 · 안쪽 | (878, 860, 1287, 1052) · (884, 866, 1281, 1046) | `panels.action` |
| 미니맵 바깥 · 안쪽 | (1289, 860, 1481, 1052) · (1295, 866, 1475, 1046) | `panels.minimap` |
| 채팅3 바깥 · 안쪽 | (1483, 860, 1920, 1052) · (1489, 866, 1914, 1046) | `panels.chat3` |
| 칸막이 가운데 x · 불투명 폭 14 | 438 [431, 445) · 877 [870, 884) · 1288 [1281, 1295) · 1482 [1475, 1489) | `joints` · `28/index.md:50` |
| 상태띠 | (0, 1052, 1920, 1074) | `status` |
| 리벳 8×8 왼쪽 위 (x; 위 y, 아래 y) | 434 · 873 · 1284 · 1478; 868, 1058 (orc 만 다름 — `382a0d8d`) | `Composition.lua:298-301` |
| 단축바 둘레 틀 바깥 · 안쪽 | (55, 796, 1865, 856) · (61, 802, 1859, 850) | `desired_surround_outer/inner` |
| 보조 칸 | (260, 748, 658, 796) | `aux` |
| 끝 장식 상자 왼쪽 · 오른쪽 | (0, 736, 160, 878) · (1760, 736, 1920, 878) | `appearance-29…md` §3-2 |
| 칸막이 윗머리 · 발 장식 상자 | x 가운데 ± 40 · y 850–878(보이는 줄 856 부터) · x 가운데 ± 40 · y 1034–1052 | 같음 |
| 장식이 덮으면 안 되는 곳 | 다섯 칸 안쪽 · 둘레 틀 바깥 · 보조 칸 · 상태띠 | `tools/orc_pilot.py:233` |

### 4-2. QHD 2560×1440 — 테두리 8

| 항목 | 값 |
|---|---|
| 위 띠 · 받침 | y 1042–1186 · 1186–1434 |
| 테마 띠 | (0, 1174, 2560, 1186) |
| 채팅 칸 윗변 | y 1178–1194 = 16 px |
| 채팅1 바깥 · 안쪽 | (0, 1186, 618, 1410) · (8, 1194, 610, 1402) |
| 채팅2 바깥 · 안쪽 | (620, 1186, 1238, 1410) · (628, 1194, 1230, 1402) |
| 행동 바깥 · 안쪽 | (1240, 1186, 1714, 1410) · (1248, 1194, 1706, 1402) |
| 미니맵 바깥 · 안쪽 | (1716, 1186, 1940, 1410) · (1724, 1194, 1932, 1402) |
| 채팅3 바깥 · 안쪽 | (1942, 1186, 2560, 1410) · (1950, 1194, 2552, 1402) |
| 칸막이 가운데 x · 불투명 폭 18 | 619 [610, 628) · 1239 [1230, 1248) · 1715 [1706, 1724) · 1941 [1932, 1950) |
| 상태띠 | (0, 1410, 2560, 1434) |
| 리벳 10×10 왼쪽 위 | 614 · 1234 · 1710 · 1936; 1196, 1414 (orc 만 다름) |
| 단축바 둘레 틀 바깥 · 안쪽 | (229, 1110, 2331, 1182) · (237, 1118, 2323, 1174) |
| 보조 칸 | (474, 1056, 936, 1112) |
| 끝 장식 상자 | (0, 1042, 214, 1210) · (2346, 1042, 2560, 1210) · 둘레 틀까지 이을 길이 한쪽 15 px(제안 PNG) |
| 칸막이 윗머리 · 발 장식 상자 | ± 53 · y 1174–1210(보이는 줄 1182 부터) · ± 53 · y 1386–1410 |

### 4-3. UHD 3840×2160 — 테두리 12

| 항목 | 값 |
|---|---|
| 위 띠 · 받침 | y 1616–1820 · 1820–2152 |
| 테마 띠 | (0, 1804, 3840, 1820) |
| 채팅 칸 윗변 | y 1808–1832 = 24 px |
| 채팅1 바깥 · 안쪽 | (0, 1820, 953, 2124) · (12, 1832, 941, 2112) |
| 채팅2 바깥 · 안쪽 | (955, 1820, 1908, 2124) · (967, 1832, 1896, 2112) |
| 행동 바깥 · 안쪽 | (1910, 1820, 2579, 2124) · (1922, 1832, 2567, 2112) |
| 미니맵 바깥 · 안쪽 | (2581, 1820, 2885, 2124) · (2593, 1832, 2873, 2112) |
| 채팅3 바깥 · 안쪽 | (2887, 1820, 3840, 2124) · (2899, 1832, 3828, 2112) |
| 칸막이 가운데 x · 불투명 폭 26 | 954 [941, 967) · 1909 [1896, 1922) · 2580 [2567, 2593) · 2886 [2873, 2899) |
| 상태띠 | (0, 2124, 3840, 2152) |
| 리벳 16×16 왼쪽 위 | 946 · 1901 · 2572 · 2878; 1836, 2120 (orc 만 다름) |
| 단축바 둘레 틀 바깥 · 안쪽 | (433, 1712, 3407, 1816) · (445, 1724, 3395, 1804) |
| 보조 칸 | (760, 1636, 1414, 1716) |
| 끝 장식 상자 | (0, 1616, 320, 1856) · (3520, 1616, 3840, 1856) · 둘레 틀까지 이을 길이 한쪽 113 px(제안 PNG) |
| 칸막이 윗머리 · 발 장식 상자 | ± 80 · y 1804–1856(보이는 줄 1816 부터) · ± 80 · y 2088–2124 |

### 4-4. 세 해상도 공통

- 채팅 세 칸 안쪽 = 테마 바탕색 한 가지, 알파 92(3-2 표 · 얼라이언스는 지금 값 `#0B1422`).
- 문장: 채팅3 안쪽 오른쪽 아래 끝에 맞춤, 원본 왼쪽·위 70 %, 알파 ≤ 55, devil 없음(`Composition.lua:303-311` · `28-devil-structure/tools/paint.py:254-276`). 파일은 지금 그대로.
- 위 띠 몸통(테마 띠 위, 둘레 틀 바깥 제외)의 완전 투명 비율 ≥ 75 %(`tools/orc_pilot.py:245-249`).
- 이어 붙이는 부품: 첫·끝 줄 차이 ≤ 이웃 줄 차이 중앙값 × 2 + 8 · 4등분 밝기 차 ≤ 24(`hud_parts.py:43`, `:46`).
- 둥근 리벳: 알파가 가로·세로·대각 대칭.

## 5. 상태띠 — 규칙 하나

1. **합성한 화면의 상태띠 사각형은 모든 픽셀이 알파 255 다.** 사각형 = FHD (0, 1052, 1920, 1074) · QHD (0, 1410, 2560, 1434) · UHD (0, 2124, 3840, 2152), 화면 전폭(`geometry.json` `status` 에서 읽은 값). 이것을 채우는 부품은 `deck_fill`·`deck_cap_left`·`deck_cap_right` 의 상태띠 줄(FHD 줄 192–214 · QHD 224–248 · UHD 304–332)이며, 이 세 부품의 상태띠 줄도 각각 알파 255 다. `deck_joint` 의 상태띠 줄은 자유다 — 투명이면 상태띠가 칸막이 밑으로 끊김 없이 이어지고(승인 타우렌·지금 얼라이언스), 불투명이면 칸막이가 상태띠 끝까지 내려온다(데빌·오크). 어느 쪽이든 밑의 `deck_fill` 이 상태띠를 불투명하게 채운다.
2. **반투명 상태띠는 없다.** 상태띠에는 알파 162·92 같은 반투명 값을 어느 테마에도 쓰지 않는다(채팅 세 칸의 알파 92 바탕은 상태띠가 아니므로 그대로).
3. 색과 결은 그 테마의 재질(3-2 「상태띠」 칸 · 얼라이언스는 지금 그림).
4. 글자가 읽히는 밝기: 흰 글자와 상태띠 줄 밝은 쪽 픽셀(상대 휘도 95 번째 백분위)의 명암비 ≥ 4.5:1.
5. 측정 명령: 아래 내용을 `References/codex-appearance/29-theme-decoration/tools/status_strip_check.py` 로 저장하고 `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/status_strip_check.py <테마>` 를 돌린다. 이 도구는 해상도마다 (가) 세 부품의 상태띠 줄 알파·명암비와 (나) 제품 배치대로(양끝 `deck_cap` + 그 사이 `deck_fill` 을 잘라 이어 붙임 + 네 칸막이 가운데에 `deck_joint` — `Composition.lua:289-296` 과 같은 자리) 합성한 상태띠 사각형 전체의 알파 최솟값을 잰다. 통과 = 마지막 줄 `RESULT PASS`(모든 줄 `alpha_min=255` 이고 `white_text_contrast_p95` ≥ 4.50). Claude 가 2026-12-02 에 작업 가지에서 돌린 값: devil·orc·alliance PASS(UHD `deck_fill` 명암비 14.58 · 12.70 · 6.18, 합성 사각형 세 해상도 모두 255), horde FAIL(부품·합성 모두 `alpha_min=162`), tauren FAIL(합성 255 이지만 명암비 2.19 — 승인 테마라 그대로 둔다).

```python
"""Status strip check: the composited strip is opaque across the full width; strip rows readable under white text."""
import argparse, json, sys
from pathlib import Path
import numpy as np

ROOT = Path.cwd()
sys.path.insert(0, str(ROOT / "Collection/tools"))
import hud_parts

GEOM = json.loads((ROOT / "References/codex-appearance/29-theme-decoration/geometry.json").read_text(encoding="utf-8"))["presets"]
PARTS = ROOT / "Collection/AddOns/DevilForever_Appearance/Themes"


def linear(c):
    c = c / 255.0
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def strip(theme, preset, name, start):
    size = hud_parts.spec(hud_parts.load_parts())[preset][name]
    problems, image = hud_parts.read_tga(PARTS / theme / "Parts" / preset / (name + ".tga"))
    return np.asarray(image.crop((0, start, size["width"], size["height"])), dtype=float)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("theme")
    theme = parser.parse_args().theme
    failed = False
    for preset in ("fhd", "qhd", "uhd"):
        v = GEOM[preset]
        split = v["surface_bounds"]["split"]
        start = v["status"][1] - split
        width = v["surface_bounds"]["width"]
        cap = v["part_sizes"]["cap"]
        pieces = {name: strip(theme, preset, name, start) for name in ("deck_fill", "deck_cap_left", "deck_cap_right", "deck_joint")}
        # Per part: opaque strip rows and white-text contrast.
        for name in ("deck_fill", "deck_cap_left", "deck_cap_right"):
            rows = pieces[name]
            alpha_min = int(rows[:, :, 3].min())
            lum = 0.2126 * linear(rows[:, :, 0]) + 0.7152 * linear(rows[:, :, 1]) + 0.0722 * linear(rows[:, :, 2])
            ratio = 1.05 / (float(np.percentile(lum, 95)) + 0.05)
            ok = alpha_min == 255 and ratio >= 4.5
            failed |= not ok
            print("%s %s %s alpha_min=%d white_text_contrast_p95=%.2f %s" % (theme, preset, name, alpha_min, ratio, "PASS" if ok else "FAIL"))
        # Composited status rect: caps at both ends, deck_fill repeated between them (cut, never scaled),
        # joints over the four divider centres, alpha combined with "over".
        height = pieces["deck_fill"].shape[0]
        alpha = np.zeros((height, width))

        def over(a, x):
            part = a[:, :max(0, min(a.shape[1], width - x))] / 255.0
            region = alpha[:, x:x + part.shape[1]]
            alpha[:, x:x + part.shape[1]] = region + part * (1 - region)

        fill = pieces["deck_fill"][:, :, 3]
        x = cap
        while x < width - cap:
            over(fill[:, :min(fill.shape[1], width - cap - x)], x)
            x += fill.shape[1]
        over(pieces["deck_cap_left"][:, :, 3], 0)
        over(pieces["deck_cap_right"][:, :, 3], width - cap)
        joint = pieces["deck_joint"][:, :, 3]
        for centre in v["joints"]:
            over(joint, int(np.floor(centre - joint.shape[1] / 2 + 0.5)))
        composite_min = int(round(alpha.min() * 255))
        ok = composite_min == 255
        failed |= not ok
        print("%s %s composited_status_rect %dx%d alpha_min=%d %s" % (theme, preset, width, height, composite_min, "PASS" if ok else "FAIL"))
    print("RESULT", "FAIL" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
```

6. 실제 배치로도 확인한다: `<테마>_redraw_verify.py`(7-1 의 5번)가 제품 배치 코드(Lua)로 조립한 화면의 상태띠 사각형(4절) 전체 알파 최솟값 = 255 를 `checks.json` 에 적는다(5번 도구의 (나)와 같은 값이어야 한다).

## 6. 「바꾸지 않음」 확인 명령 (테마마다 커밋 전 · 모두 통과)

| 확인 | 명령 | 통과 |
|---|---|---|
| 부품 규격 | `python -B -X utf8 Collection/tools/hud_parts.py --check` | `problems=0` |
| 배치 시험 | `python -B -X utf8 Collection/tests/composition/parts.py` · `python -B -X utf8 Collection/tests/composition/run.py` | 모두 PASS |
| 승인 세 테마 | `git diff --stat d4bcae92 -- Collection/AddOns/DevilForever_Appearance/Themes/devil` · `git diff --stat aca43980 -- Collection/AddOns/DevilForever_Appearance/Themes/orc` · `git diff --stat 2c1e73df -- Collection/AddOns/DevilForever_Appearance/Themes/tauren` | 세 출력 모두 비어 있음 |
| 코드·좌표·시험 | `git diff --stat 382a0d8d -- "*.lua" Collection/tests Collection/tools References/codex-appearance/29-theme-decoration/geometry.json` (`382a0d8d` = 오크 리벳 줄이 들어간 커밋 · 그때까지의 변경은 `Composition.lua`·`parts.py` 와 29 폴더 `geometry.json` 추가) | 비어 있음 |
| 승인 세 테마의 장식 목록 | `python -X utf8 -c "import json,subprocess;p='References/codex-appearance/29-theme-decoration/ornaments.json';now=json.load(open(p,encoding='utf-8'))['themes'];bad=[t for t,c in (('devil','d4bcae92'),('orc','aca43980'),('tauren','2c1e73df')) if json.loads(subprocess.check_output(['git','show',c+':'+p]))['themes'][t]!=now[t]];print('ornaments approved entries','PASS' if not bad else 'FAIL '+','.join(bad))"` | `ornaments approved entries PASS` |
| 문장 | `git diff --stat feaf3e94 -- "Collection/AddOns/DevilForever_Appearance/Themes/*/Parts/*/deck_crest.tga"` | 비어 있음 |
| 상태띠 | `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/status_strip_check.py <테마>` | `RESULT PASS` |
| 고정 알파 · 보호 구역 · 몸통 투명 · 채팅 · 맞댐 | `python -B -X utf8 References/codex-appearance/29-theme-decoration/tools/<테마>_redraw_verify.py` | 7-2 의 값 전부 |

## 7. 순서와 한 테마의 완료 조건

순서: **horde → alliance(마무리) → human → dwarf → gnome → nightelf → troll → undead → skyborne → skyborne-horde**. 한 테마를 끝내 커밋한 뒤 다음으로 간다.

### 7-1. 테마마다 할 일

1. 컨셉을 펼친다: 3절의 그 테마 줄, 승인 견본 셋, 4절 그 해상도 표. 그 테마 절(9번)에 「컨셉에서 무엇을 어느 부품에 그리나」를 먼저 적는다.
2. FHD·QHD·UHD 를 각각 새로 그린다. 해상도마다 4절 숫자로 만든 무채색 안내판(다섯 칸·칸막이·둘레 틀·상태띠·끝 장식 상자) 위에 그린다(데빌 방법 — `Codex/results/Step 94 — 데빌 세 해상도 재작화 견본.md` 29줄). 한 해상도 그림을 늘려 다른 해상도를 만들지 않는다.
3. 부품으로 나눈다: `Collection/AddOns/DevilForever_Appearance/Themes/<테마>/Parts/<preset>/` 필수 16장(`deck_crest` 그대로). 2절 5번 알파, 4절 숫자, 5절 상태띠를 지킨다. 리벳은 둥글게 그 테마 재질로(얼라이언스는 투명 빈 부품). 리벳을 교차점에 놓는 코드는 오크만 있다 — 다른 테마도 교차점이 낫다고 보면 견본을 만들고 「열린 물음」에 적는다.
4. 장식 층: 코너의 끝 장식 상자 안 부분을 `Themes/<테마>/Ornaments/<preset>/end_left.tga`·`end_right.tga` 로, 칸막이 윗머리·발 장식이 있으면 `divider1_top`… `divider4_foot` 로(타우렌 방법). QHD 15 px·UHD 113 px 의 둘레 틀까지 이음은 `<preset>-proposal-join-<left|right>.png` 로 따로(`tools/orc_pilot.py:195-198`). `References/codex-appearance/29-theme-decoration/ornaments.json` 의 그 테마 항목만 쓴다(`tools/orc_pilot.py:265-268` 처럼 읽고 그 키만 바꿈).
5. 도구: `References/codex-appearance/29-theme-decoration/tools/<테마>_redraw.py`(제작) · `<테마>_redraw_verify.py`(검사)를 새로 만든다. 본 = `devil_redraw.py`·`devil_redraw_verify.py`·`orc_pilot.py:221-264`.
6. 견본(폴더: horde·alliance = `References/codex-appearance/29-theme-decoration/faction-redraw/<테마>/`, 새 7종 = `References/codex-appearance/29-theme-decoration/race-redraw/<테마>/`):
   - `uhd-gameplay-sample.png` — UHD 하단 전체, 게임 배경 합성(배경 `D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp` · 방법 `tools/preview_devil_gameplay.py --capture <그 경로>` — 그 도구의 `--theme` 은 devil·horde·alliance 만 받으므로 새 테마는 복사해 쓴다).
   - `fhd-gameplay-sample.png` · `qhd-gameplay-sample.png`.
   - `uhd-corner-left-1x.png` · `uhd-corner-right-1x.png` — 코너와 둘레 틀 맞댐 원배율.
   - `uhd-divider-1x.png` — 칸막이 하나, 위 테두리부터 상태띠 맨 아래까지 원배율.
   - `uhd-parts-dark.png` — 제품 배치 코드가 그리는 기본 부품만.
   - `checks.json` — 7-2 의 값.
   - 그 테마 절에 「코드 배치에 TGA 를 합성한 시뮬레이션이며 게임 갈무리가 아니다」 라고 적는다.
7. `References/codex-appearance/29-theme-decoration/index.md` 맨 위에 그 테마 절을 더한다: `## <테마> · <날짜>` · 컨셉에서 가져온 것 · 견본 링크 · 7-2 결과 줄 · 「열린 물음」.
8. 그 테마 하나를 한 커밋으로(메시지에 테마 이름, 예 `art: human 세 해상도 하단 재작화`).

### 7-2. 검사 도구가 재서 `checks.json` 에 쓸 값 (모두 통과해야 그 테마 완료)

- 고정 알파: 2절 5번 부품·줄마다 `9313a13a` 와 다른 알파 픽셀 수 = 0(상태띠 줄·얼라이언스 리벳 예외만).
- 상태띠: 5절 명령 `RESULT PASS` + 실제 배치 상태띠 사각형 알파 최솟값 255.
- 보호 구역 겹침: 4절 「장식이 덮으면 안 되는 곳」과 장식 층·끝 마감 알파의 겹침 픽셀 = 0.
- 위 띠 몸통 완전 투명 비율 ≥ 0.75.
- 채팅 세 칸 안쪽 RGBA 가 한 색 · 알파 92.
- 문장 `deck_crest.tga` 바이트 같음.
- 둘레 틀 맞댐: 양끝 코너가 둘레 틀 바깥 세로면(왼쪽은 4절 둘레 틀 바깥 사각형 x1 바로 왼쪽 열 x1−1(FHD 54 · QHD 228 · UHD 432), 오른쪽은 x2 열(FHD 1865 · QHD 2331 · UHD 3407) — 사각형은 끝 열 미포함이라 왼쪽 x1 열은 둘레 틀 자신의 첫 열이다)에 닿는 연속 픽셀 수(알파 ≥ 230)를, 장식 층 끝 장식 **과 둘레 틀까지 잇는 제안 PNG(`<preset>-proposal-join-<left|right>.png`)를 함께 얹은 합성**에서 잰다 — 오크 도구가 끝 상자로 자르기 전 전체 코너 그림에서 재는 방식(`tools/orc_pilot.py:177-183`). 통과 = 좌우 모두 연속 구간이 하나이고 그 길이 ≥ 테두리 두께(6/8/12 — `orc_pilot.py:183` 의 조건) · 오크 기록 FHD 7·7 · QHD 50·50 · UHD 98·99(`…/29-theme-decoration/index.md:37`). 제품 장식(끝 상자 안)만 얹은 합성에서 잰 값은 QHD·UHD 에서 둘레 틀에 닿지 않는 것이 정상이므로(끝 상자 214/320 < 둘레 틀 229/433) 기록만 하고 통과·실패 판정에 쓰지 않는다.
- 이음: 반복 띠 이음 열의 좌우 차이와 둘레 틀 모서리–변 맞닿은 줄 차이 ≤ 이웃 차이 중앙값 × 2 + 8(오크 `orc-pilot/seam-checks.json` 방식).
- 숫자마다 잰 값인지 상수·모형값인지 구분.

### 7-3. 테마별로 지금 남은 것

- horde: 3-2 컨셉으로 다시 그린다(형상 흐름은 승인 데빌). 지금 상태띠 알파는 162 다(Claude 실측 — `status_strip_check.py horde` → `alpha_min=162`). 7-1 전부.
- alliance: 그림·재질은 그대로(R269). 확인만 채운다 — 5절 명령은 이미 PASS(세 부품 상태띠 줄 255 · 칸막이 `deck_joint` 의 상태띠 줄은 투명이지만 합성 상태띠 사각형은 세 해상도 모두 255). 7-1 의 6(빠진 이름: `uhd-corner-left-1x.png`·`uhd-corner-right-1x.png`·`uhd-divider-1x.png`, 지금 `uhd-gameplay-left-1x.png`·`uhd-gameplay-right-1x.png` 가 있음)·7·8 과 6절·7-2 전부. 확인이 실패한 곳만 고친다.
- 새 7종: 7-1 전부.

## 8. 멈추지 말 것 · 묻지 말 것

1. 판단이 갈리면 승인 견본(오크·타우렌·데빌)의 방법, 그다음 3-2 컨셉(나이트 엘프는 원화)을 따른다.
2. 정한 것과 남은 물음은 그 테마 절 「열린 물음」에 적고 다음 테마로 간다. 중간에 묻지 않는다.
3. 확인이 실패하면 그 테마를 고쳐 통과시킨 뒤 커밋한다. 끝내 통과하지 못하면 커밋하지 않고 「열린 물음」에 실패 내용을 적고 다음 테마로 간다.

## 9. 끝 보고 꼴

테마마다 한 줄:

`<테마> · 커밋 <해시> · 견본 <uhd-gameplay-sample.png 경로> · <fhd>·<qhd> · 원배율 <코너·칸막이 경로> · hud_parts problems=<n> · parts.py <a/b> · run.py <a/b> · 상태띠 RESULT <PASS/FAIL>(최소 명암비 <x>) · 고정 알파 차이 <n> · 보호 구역 겹침 <n> · 몸통 투명 <x> · 승인 3종 diff <비어 있음/있음> · 열린 물음 <개수>`

마지막에 커밋하지 못한 테마와 그 까닭을 따로 적는다.
