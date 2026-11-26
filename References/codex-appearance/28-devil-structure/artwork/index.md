# Devil 고정 부품 제작

실제 설치용 TGA 48개를 현재 Lua 합성기의 위치로 자르고 붙인 원배율 시뮬레이션이다. 밝고 어두운 바탕은 투명도 확인을 위해 그린 모형이다. 실제 게임 화면 확인은 이후 단계다.

| 해상도 | 밝은 바탕 | 어두운 바탕 | 투명 원본 |
|---|---|---|---|
| FHD | [전체](devil_fhd_light.png) · [하단](devil_fhd_light_bottom.png) | [전체](devil_fhd_dark.png) · [하단](devil_fhd_dark_bottom.png) | [RGBA](devil_fhd_overlay.png) |
| QHD | [전체](devil_qhd_light.png) · [하단](devil_qhd_light_bottom.png) | [전체](devil_qhd_dark.png) · [하단](devil_qhd_dark_bottom.png) | [RGBA](devil_qhd_overlay.png) |
| UHD | [전체](devil_uhd_light.png) · [하단](devil_uhd_light_bottom.png) | [전체](devil_uhd_dark.png) · [하단](devil_uhd_dark_bottom.png) | [RGBA](devil_uhd_overlay.png) |

채팅 세 칸의 테두리 안쪽은 모두 RGB(12,15,18), alpha 92/255다. 바탕 기여율은 약 64%다. 글 영역의 전체 픽셀을 검사해 동일 필터임을 확인했다. 예시 글자는 밝은 글자와 어두운 외곽선을 조합했다. 실제 채팅 글꼴과 밝기 설정의 확인은 게임 안에서 수행해야 한다.

검회색 금속 변의 유효 두께는 FHD 6, QHD 8, UHD 12픽셀이다. 네 공동 칸막이는 같은 중심에서 14, 18, 26픽셀의 가시 폭을 가진다. 나사는 8, 10, 16픽셀 원형이며 각 축의 알파가 일치한다. 곡선 캡과 나사는 해상도별 고정 크기로 그린다. 직선 재질은 반복 축의 끝이 이어지고, 부품은 유효 영역을 자르는 방식으로 배치한다.

현재 이 렌더는 `Composition.lua`의 등록 표를 시험 런타임에서만 채운 결과다. 제품 등록 표는 다음 단계에서 반영한다. Onyx 주 단축바 주위에는 현재 합성기의 3픽셀 여백이 그대로 보이며, 목표 0픽셀 맞댐은 Step 85의 코드·통합 검증 대상이다. Devil은 기존 기준에 따라 별도 문장을 넣지 않았다. 종족·진영의 우측 하단 문장은 다음 테마 제작 단계에서 준비한다.

재생성은 저장소 루트에서 `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/paint.py --theme devil`이다. [제작·검증 도구](../tools/paint.py) · [부품 해시와 판정](devil_report.json) · [고정 좌표](../geometry.json).
