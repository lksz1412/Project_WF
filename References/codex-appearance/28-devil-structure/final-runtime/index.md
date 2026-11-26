# Devil Forever 0.1.5 · 수정한 13종 테마

[13종 한눈에 보기](themes_13.png) · [호드 3번 채팅창 수정 전후](horde_chat3_before_after.png) · [PitBull4 설치 ZIP](../../../../_local_only/hud-pitbull4-crest70/DevilForever-0.1.5.zip) · [검증 수치](report.json)

세 번째 채팅창의 오른쪽 아래 안쪽에서 문양의 왼쪽과 위쪽이 각각 약 70% 보인다. 문양은 기존 비율로 그리고 반투명하게 얹었다. 오른쪽과 아래쪽 테두리는 이어져 보인다. Devil은 기본 무문양 테마다.

## 개별 이미지 · 1920×1080 하단 원배율

| | | |
|---|---|---|
| [Devil](devil_fhd_light.png) | [Alliance](alliance_fhd_light.png) | [Horde](horde_fhd_light.png) |
| [Human](human_fhd_light.png) | [Dwarf](dwarf_fhd_light.png) | [Gnome](gnome_fhd_light.png) |
| [Nightelf](nightelf_fhd_light.png) | [Orc](orc_fhd_light.png) | [Tauren](tauren_fhd_light.png) |
| [Troll](troll_fhd_light.png) | [Undead](undead_fhd_light.png) | [Skyborne](skyborne_fhd_light.png) |
| [Skyborne Horde](skyborne-horde_fhd_light.png) | | |

## 가시 경계와 배경 투과

| 해상도 | 테두리 | 공동 세로 칸막이 | 호드 밝은 바탕 | 호드 어두운 바탕 |
|---|---:|---:|---|---|
| 1920×1080 | 6 px | 14 px | [보기](horde_fhd_light.png) | [보기](horde_fhd_dark.png) |
| 2560×1440 | 8 px | 18 px | [보기](horde_qhd_light.png) | [보기](horde_qhd_dark.png) |
| 3840×2160 | 12 px | 26 px | [보기](horde_uhd_light.png) | [보기](horde_uhd_dark.png) |

실제 Lua 등록으로 39가지 배치를 확인했다. 각 해상도에서 13종의 구획 위치와 폭은 같다. 채팅창 세 곳의 바탕은 alpha 92/255이며, 문양이 있는 영역의 추가 alpha는 최대 55/255다. Dominos의 Onyx 기본 스킨은 네 변이 0픽셀 간격으로 맞닿는다. [Onyx 접점 4배 확대](horde_uhd_contact_4x.png)

## 빌드와 재현

ZIP의 660개 부품과 합성기·Core 프리셋 4개를 작업본과 바이트 단위로 확인했다. 이전 ZIP과 비교해 문양 36개와 합성기가 바뀌었다. ZIP SHA-256은 `c1c4c35f2d10db41349954e618f37200166064c366c615fe91bea6afff4ad4ff`다.

제품의 `Apply`를 Lua 5.1에서 실행해 얻은 위치에 실제 TGA를 원배율로 합성했다. 배경의 도형은 투명도 확인용이다. 실제 게임 안의 필터링, 게임 배경과 글자 가독성은 미확인이다. 13종 요약 시트만 50% 축소했다.

```powershell
python -X utf8 -I References/codex-appearance/28-devil-structure/tools/final_runtime.py --zip _local_only/hud-pitbull4-crest70/DevilForever-0.1.5.zip
```
