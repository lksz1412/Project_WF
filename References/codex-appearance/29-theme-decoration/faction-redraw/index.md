# 호드와 얼라이언스 · 세 해상도

실제 제품 TGA를 Lua `Composition:Apply`의 배치로 합성했다. 게임 장면·예시 글·아이콘을 얹은 시뮬레이션이며 게임 클라이언트 갈무리가 아니다. 미술 최종 승인과 게임 필터링·가독성·장식 층 연계는 후속 확인이다.

| 테마 | UHD 전체 | 왼쪽 / 오른쪽 원배율 | 우하단 문양·상태띠 원배율 | FHD / QHD |
|---|---|---|---|---|
| 호드 | [게임 배경 합성](horde/uhd-gameplay-sample.png) | [왼쪽](horde/uhd-gameplay-left-1x.png) · [오른쪽](horde/uhd-gameplay-right-1x.png) | [480×220](horde/uhd-gameplay-footer-right-1x.png) | [FHD](horde/fhd-gameplay-sample.png) · [QHD](horde/qhd-gameplay-sample.png) |
| 얼라이언스 | [게임 배경 합성](alliance/uhd-gameplay-sample.png) | [왼쪽](alliance/uhd-gameplay-left-1x.png) · [오른쪽](alliance/uhd-gameplay-right-1x.png) | [480×220](alliance/uhd-gameplay-footer-right-1x.png) | [FHD](alliance/fhd-gameplay-sample.png) · [QHD](alliance/qhd-gameplay-sample.png) |

각 테마의 `<preset>-parts-dark/light.png`는 기본 부품의 실제 Lua 배치, `-official-dark/light.png`는 등록한 끝 장식 포함 모형, `-complete-dark/light.png`는 QHD15px·UHD113px의 별도 연결 제안까지 포함한 모형이다. FHD는 별도 연결이 없다. 기존 Lua는 끝 장식과 연결 제안을 아직 그리지 않는다. 장식 TGA와 기본 cap의 어깨 픽셀은 겹치지 않게 나눴고, 합치면 같은 위치의 새 원화 RGBA와 일치한다.

- 호드: [기본 UHD](horde/uhd-parts-dark.png) · [공식 장식 모형](horde/uhd-official-dark.png) · [연결 제안 포함](horde/uhd-complete-dark.png) · [밝은 바탕](horde/uhd-complete-light.png).
- 얼라이언스: [기본 UHD](alliance/uhd-parts-dark.png) · [공식 장식 모형](alliance/uhd-official-dark.png) · [연결 제안 포함](alliance/uhd-complete-dark.png) · [밝은 바탕](alliance/uhd-complete-light.png) · [중앙 은빛 레일 1:1](alliance/uhd-rail-center-1x.png).

각 해상도의 독립 새 원화만 그 해상도 소재로 썼다. 호드는 겹쇠·적갈색, 얼라이언스는 은빛 넓은 면·가는 금선·남청 바탕·잎새 양각이다. 얼라이언스 레일은 두께 행별 평균 밝기를 유지하면서 길이 방향 광택 봉우리만 낮추고 미세 결을 남겼다. [호드 실제 입력·셀·등비 축척](horde/sources.json) · [얼라이언스 실제 입력·셀·등비 축척](alliance/sources.json) · [레일만 바뀐 전후 측정](alliance/rail-finish-diff.json).

| 고정값·실측 | 호드 | 얼라이언스 |
|---|---|---|
| 채팅 바탕 RGBA(설정값) | 26,15,11,92 | 11,20,34,92 |
| 상태띠 알파(9313 고정값) | 몸통162·마지막 금속선255 | 몸통162·마지막 금속선255 |
| 좌우 어깨 native 크기 FHD/QHD/UHD(실측) | 55×64 / 229×76 / 433×104·106 | 55×63 / 229×76 / 433×108 |
| 도미노스 외벽 alpha≥150 접촉 줄 L/R(실측) | 60/60 · 72/72 · 100/102 | 59/59 · 72/72 · 103/103 |
| 합성 후 위 몸통 완전 투명 비율(실측) | 98.02% · 94.47% · 93.55% | 98.22% · 94.66% · 92.79% |

기존 문양6장은 `9313a13a`와 바이트 동일하다. 실제 Lua 채팅3 우하단에 원래 문양의 왼쪽·위70%×70%, 최대 알파55로 표시된다. 문양 아래의 바탕색과 합성되므로 그 픽셀의 최종 RGBA는 단색 채팅 바탕과 다르다. 도미노스 전체 외곽·보조 바·다섯 칸 내부·상태 글 영역의 새 어깨 침범은0, 공식 장식 상자 초과·지원체 중복도0이다.

## 재현과 판정

작업 폴더 `D:/Projects/Project_WF/_local_only/rf27`에서 한 테마씩 실행한다. 아래 `horde`를 `alliance`로 바꾸면 두 번째 테마다. 출력된 새 STAGE 경로를 설치에 넣는다.

```powershell
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde --install <STAGE>
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py --theme horde
python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme horde --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp
```

정규 stage 검사218/218, 제품 검사 각각220/220, 전체 부품660개 문제0, 구성 시험18/18·8/8 모두 rc0다. 테마마다 생성한 TGA57장 중 문양3장을 보존했고 실제 변경은 각각54장이다. 각 설치 직전·직후에는 다른 진영까지 포함한812개 비대상 파일과 다른 manifest 행의 차이가0임을 확인했다. 백업과 자세한 raw 출력은 ignored stage에 두고 판정 줄은 [작업 기록](work_log.md)에 남겼다.

[호드 검사](horde/checks.json) · [얼라이언스 검사](alliance/checks.json) · [호드 설치 범위](horde/install-scope.json) · [얼라이언스 설치 범위](alliance/install-scope.json) · [제품·원화 인계 대조](delivery-check.json) · [Devil 기본 호출 격리 재빌드](devil-compatibility.json).

기존 Devil의 승인54TGA·34기술PNG와 격리 재빌드는 바이트 동일했다. 예전 납품 시점의 Devil 경계·manifest 스냅샷은 덮지 않았다. 이 재현은 Git9313 마스크, 현재 제품 Lua와 기존 Python/Pillow/NumPy/Lupa 실행 환경을 사용한다. 게임 폴더·Lua·프리셋은 변경하지 않았다.
