# Alliance bottom frame

The lower rail had a double highlight and uneven gold trim. The rail now carries the original metal grain across a smoother gradient, with one level gold line across the divider heads. Repairs softened the divider feet, removed stray vertical seam pixels and restored the thin, broken bottom edge.

The dark inner bevel closes the gap on all four sides and corners (2 px on UHD, 1 px on QHD and FHD). Shading rounds the fully opaque ring corners.

UHD sections were fitted individually to each smaller strip.

All three chat panes, the crest, minimap, three bars and their separators remain byte-identical. Two dark flecks from the original UHD rail remain at canvas pixels (14, 211) and (19, 210). No in-game test was performed.

## Sword

샬라메인(Shalamayne)은 쌍둥이 검 Shalla'tor와 Ellemayne을 하나로 벼려 만든 검입니다. 바리안 린(Varian Wrynn)이 쓰던 검을 훗날 안두인(Anduin)이 이어받았습니다. 얼라이언스의 왕권을 상징하는 이 검을 하단 프레임의 양쪽 어깨에 담았습니다.

이전에는 샘플의 형태만 참고했지만, 이번에는 `sword-refs/shalamayne-whole-upper-lower.png`에서 한 자루를 손잡이 중심선을 따라 나눈 두 반쪽을 직접 잘라 썼습니다. 짧은 윗날은 좌우로 뒤집어 왼쪽에, 긴 아랫날은 위아래로 뒤집어 오른쪽에 놓았습니다. 손잡이와 끝장식, 손잡이 쪽으로 휘어진 금빛 갈고리 대부분은 Dominos 프레임 뒤에 가려집니다. 윗날과 가드 사이의 빈 공간을 그대로 두고, 검의 어느 부분도 덧그리지 않았습니다.

원본 왼쪽 위를 기준으로 시작 픽셀을 포함하고 끝 픽셀을 제외했습니다. 두 조각 모두 가로는 `[265, 682)`이고, 세로는 윗날 `[218, 285)`, 아랫날 `[313, 418)`입니다. 윗날의 아래쪽 두 줄은 가장자리가 끊겨 보여 가로 띠 뒤로 숨겼습니다. 배경과 가장자리의 투명도만 정리했고, UHD에서 보이는 검의 색과 무늬는 원본과 같습니다.

UHD에 원본 크기 그대로 먼저 배치한 뒤, 같은 두 조각을 QHD에서는 `218/417`배, FHD에서는 `47/417`배로 줄였습니다. 각 해상도에서 두 반쪽의 가로와 세로에 같은 배율을 적용했습니다.
