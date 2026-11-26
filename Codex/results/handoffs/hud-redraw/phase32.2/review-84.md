# Step 84 독립 검수 결과

검수 B `/root/art_b` · 중대 0 · 중간 0 · 경미 0. 실제 모델·effort·토큰은 미관측.

| 관점 | 실제 검증 |
|---|---|
| 렌더 | 실제 TGA 39조합을 메모리에서 합성해 RGBA 픽셀 바이트 일치 |
| 규격 | 660개 헤더·해시 일치, type 2·32비트·8 alpha, 규정 캔버스·투명 padding |
| 연결 | paint.py → Lua placement → 실제 TGA → PNG, 승인 문장 11개 해시 일치 |
| 완결 | 필수 624 + 문장 36, Devil 무문장, Skyborne 양 테마 원본 공유 |
| 대상 매체 | 밝은 비교판과 어두운 UHD에서 밝기·배경 투과·글자·경계 확인 |
| 폭·위치와 반증 | 156경계에서 안쪽 높이의 모든 y행 폭 14·18·26 대조 |
| 원형·원배율 | 나사 39개 알파 대칭, 실제 배치 한 텍셀/픽셀, 이음·광량 문제 0 |
| 채팅·문장 | 안쪽 alpha 92, 문장 alpha ≤55·합성 ≤128, 제한 사각형 밖 변경 없음 |
| 테마 고정 부품 | UHD 캡 형태 13종, 공통 구조 알파 15그룹 |
| 호드 | 좌표 배열과 변경 전후 850→877, 1202→1239, 1859→1909 대조 |

실제 표시한 PNG는 theme_contact_sheet, theme_details_1x, horde_before_after, nightelf_uhd_dark_bottom이다. 정독 범위는 paint.py 1–643, preview.py 1–543, Composition.lua 1–518, hud_parts.py 1–269, artwork/index.md 1–41, Crests.lua 1–17, 세부계획 1–13, 요청 대장 1–15, geometry 및 13개 테마 보고서 지정 키다. 지도 밖 추가 연결은 근거 미발견. 실제 게임 관측과 제품 등록은 미검증이다.
