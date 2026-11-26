# 실제 등록 경로의 최종 합성

제품 `Composition.lua`의 등록 표와 `Apply`를 Lua 5.1에서 그대로 실행했다. 등록을 시험에서 덮어쓰거나 문장 좌표를 별도로 옮기지 않는다. 실제 TGA를 반환된 위치에 원배율로 자르고 붙인 시뮬레이션이며 게임 갈무리가 아니다. Onyx 그림은 기존 `Masque_Onyx/Textures/Base/Frame.tga`이고 버튼 내용은 구분용 단색이다. 배경 도형은 세 채팅창의 투명도 비교용이다.

[13종 비교](themes_13.png) · [UHD Onyx 접점 4배 확대](horde_uhd_contact_4x.png) · [39조합·36문장·패키지 판정](report.json)

| 해상도 | 밝은 바탕·원배율 | 어두운 바탕·원배율 |
|---|---|---|
| FHD 1920 | [하단 합성](horde_fhd_light.png) | [하단 합성](horde_fhd_dark.png) |
| QHD 2560 | [하단 합성](horde_qhd_light.png) | [하단 합성](horde_qhd_dark.png) |
| UHD 3840 | [하단 합성](horde_uhd_light.png) | [하단 합성](horde_uhd_dark.png) |

13종 시트는 FHD를 50%로 줄여 비교한다. 세 해상도의 개별 그림은 가로 픽셀 수를 유지하고 하단만 잘랐다. 테두리 두께는 6·8·12픽셀, 공유 칸막이는 14·18·26픽셀이다. 문장은 채팅3의 우변과 하변에 닿는다. 새 부품 660개의 해시는 제작 확정본과 같고 세 채팅 바탕의 alpha 92/255도 보존된다.

Onyx 기본 Normal의 실제 리전 사각형에서 각 변의 투명 부분 8/128을 제외한다. 세 해상도의 링 안쪽은 각각 `[61,802,1859,850)`, `[237,1118,2323,1174)`, `[445,1724,3395,1804)`로 Onyx 가시 경계와 같았다. 네 변의 틈과 겹침은 모두 0픽셀이다. 이 판정은 기본 Onyx·기본 텍스처 좌표에 한정한다. 다른 스킨, 크롭된 좌표, 확인할 수 없는 리전은 기존 프레임 경로를 쓴다.

최종 ZIP은 `DevilForever-0.1.5.zip`, SHA-256 `d7e9882c42116f4e24fd29d29e7e62224771353344297285f27c0c7251af406b`다. ZIP에서 부품 660개 경로와 해시, 현재 Composition 및 Core 프리셋 4개 바이트를 직접 대조해 불일치 0을 확인했다. 실제 게임의 필터링·native 리전 치수·레이아웃과 대화 글 가독성은 게임 안에서 아직 확인하지 않았다.

재생성: 저장소 루트에서 `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/final_runtime.py --zip _local_only/hud-pitbull4-verified/DevilForever-0.1.5.zip`. 기존 artwork의 목표 위치 합성 그림은 당시 기록으로 보존한다.
