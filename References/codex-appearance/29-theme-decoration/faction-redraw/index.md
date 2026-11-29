# 호드와 얼라이언스 · R45 원화·구획과 배색

실제 제품 TGA를 Lua `Composition:Apply`의 배치로 합성했다. 게임 장면·예시 글·아이콘을 얹은 시뮬레이션이며 게임 클라이언트 갈무리가 아니다. 미술 최종 승인과 게임 필터링·가독성·장식 층 연계는 후속 확인이다.

| 테마 | UHD 전체 | 왼쪽 / 오른쪽 원배율 | 우하단 문양·상태띠 원배율 | FHD / QHD |
|---|---|---|---|---|
| 호드 | [게임 배경 합성](horde/uhd-gameplay-sample.png) | [왼쪽](horde/uhd-gameplay-left-1x.png) · [오른쪽](horde/uhd-gameplay-right-1x.png) | [480×220](horde/uhd-gameplay-footer-right-1x.png) | [FHD](horde/fhd-gameplay-sample.png) · [QHD](horde/qhd-gameplay-sample.png) |
| 얼라이언스 | [게임 배경 합성](alliance/uhd-gameplay-sample.png) | [왼쪽](alliance/uhd-gameplay-left-1x.png) · [오른쪽](alliance/uhd-gameplay-right-1x.png) | [480×220](alliance/uhd-gameplay-footer-right-1x.png) | [FHD](alliance/fhd-gameplay-sample.png) · [QHD](alliance/qhd-gameplay-sample.png) |

각 테마의 `<preset>-parts-dark/light.png`는 기본 부품의 실제 Lua 배치, `-official-dark/light.png`는 등록한 끝 장식 포함 모형, `-complete-dark/light.png`는 QHD15px·UHD113px의 별도 연결 제안까지 포함한 모형이다. FHD는 별도 연결이 없다. 기존 Lua는 끝 장식과 연결 제안을 아직 그리지 않는다. 장식 TGA와 기본 cap의 어깨 픽셀은 겹치지 않게 나눴고, 합치면 같은 위치의 새 원화 RGBA와 일치한다.

- 호드: [기본 UHD](horde/uhd-parts-dark.png) · [공식 장식 모형](horde/uhd-official-dark.png) · [연결 제안 포함](horde/uhd-complete-dark.png) · [밝은 바탕](horde/uhd-complete-light.png).
- 얼라이언스: [기본 UHD](alliance/uhd-parts-dark.png) · [공식 장식 모형](alliance/uhd-official-dark.png) · [연결 제안 포함](alliance/uhd-complete-dark.png) · [밝은 바탕](alliance/uhd-complete-light.png) · [중앙 은빛 레일 1:1](alliance/uhd-rail-center-1x.png).

현재는 R44–R45 제품이다. 얼라이언스는 원화의 두꺼운 은면 곡선과 낮은 잎을 유지하고, 남색 안쪽 경계를 금선으로 마감한다. 필수 `rivet.tga`는 규격 그대로 완전히 비워 원형 스터드가 없다. 실제 상하8개 배치를 제외한 재조립과 세 해상도의 모든 픽셀이 같다. 빈 stud 셀의 bbox나 확대·축소는 실행하지 않는다.

호드는 승인 `d4bcae92` 데빌의 세 해상도 그림에 승인 오크의 색차만 입힌다. 픽셀 좌표·알파와 재질의 접힘·명암 위치를 유지하며 안쪽은 깊은 적갈, 닳은 테는 회갈, 어두운 면은 흑철이다. [실제 표본 좌표·RGB·해시와 색 처리](horde/palette-transfer.json) · [승인 데빌과 실제54제품 형상·명암 대조](horde/approved-devil-shape.json). 원화 알파 차이0, 명암 반올림 오차 최대0.496/255, native 제품의 최대 명암 차이2.017/255·최소 상관0.999849다. 상태띠 알파는 호드의162/255를 유지한다.

[호드 현재 입력·등비 패킹](horde/sources.json) · [얼라이언스 현재 입력·등비 패킹](alliance/sources.json) · [R45와 직전 R43의 실제 이미지 대조](r45-vs-r43.json) · [R44 스터드 제거 국소 대조](alliance/r44-stud-removal-diff.json).

R41 `9a03bc2f`·반려 R42 `5e77cde5`와 R43은 과거 이력이다. [R42/R41](r42-vs-r41.json)·[R43/앞선 두 판](r43-vs-previous.json), [R43 스터드 교체](alliance/stud-finish-diff.json), 기존 기둥/레일 보완 JSON과 compatibility-r43은 당시 자료이며 현재 제품 검사가 아니다. R43 제품·입력·기술 결과의 사전 보관 위치는 [R44–R45 시작 기록](r44-r45-start.json)에 남겼다.

| 고정값·실측 | 호드 | 얼라이언스 |
|---|---|---|
| 채팅 바탕 RGBA(설정값) | 26,15,11,92 | 11,20,34,92 |
| 상태띠 알파(9313 고정값) | 몸통162·마지막 금속선255 | 몸통162·마지막 금속선255 |
| 좌우 어깨 native 크기 FHD/QHD/UHD(실측) | 55×64·63 / 229×76 / 433×108 | 55×62 / 229×74 / 433×105 |
| 도미노스 외벽 alpha≥150 접촉 줄 L/R(실측) | 60/59 · 72/72 · 104/104 | 58/58 · 70/70 · 101/101 |
| 합성 후 위 몸통 완전 투명 비율(실측) | 98.03% · 94.39% · 93.14% | 97.43% · 94.06% · 93.32% |

기존 문양6장은 `9313a13a`와 바이트 동일하다. 실제 Lua 채팅3 우하단에 원래 문양의 왼쪽·위70%×70%, 최대 알파55로 표시된다. 문양 아래의 바탕색과 합성되므로 그 픽셀의 최종 RGBA는 단색 채팅 바탕과 다르다. 도미노스 전체 외곽·보조 바·다섯 칸 내부·상태 글 영역의 새 어깨 침범은0, 공식 장식 상자 초과·지원체 중복도0이다.

## 재현과 판정

작업 폴더 `D:/Projects/Project_WF/_local_only/rf27`에서 한 테마씩 실행한다. 아래 `horde`를 `alliance`로 바꾸면 두 번째 테마다. 출력된 새 STAGE 경로를 설치에 넣는다.

```powershell
python -X utf8 References/codex-appearance/29-theme-decoration/tools/make_horde_devil_palette.py
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde --install <STAGE>
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py --theme horde
python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme horde --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp
```

R45의 실제 새 실행에서 정규 stage 검사각224/224, 제품 검사 각각226/226, 전체 부품660개 문제0, 구성 시험18/18·8/8 모두 rc0다. 테마마다 생성한 TGA57장 중 문양3장을 보존했고 실제 변경은 각각54장이다. 각 설치 직전·직후에는 다른 진영까지 포함한812개 비대상 파일과 다른 manifest 행의 차이가0임을 확인했다. 백업과 자세한 raw 출력은 ignored stage에 두고 판정 줄은 [작업 기록](work_log.md)에 남겼다.

[호드 검사](horde/checks.json) · [얼라이언스 검사](alliance/checks.json) · [호드 설치 범위](horde/install-scope.json) · [얼라이언스 설치 범위](alliance/install-scope.json) · [R45 제품·입력 인계 대조](delivery-check.json) · [R45 Devil 기본 호출 재현](devil-compatibility-r45.json).

기본 Devil을 새 격리 경로에 재생성해212/212를 통과했고, 승인54TGA·34기술PNG와 바이트가 같았다. 새로 더한3개 검사는 공통 검사에서 얼라이언스 rivet의 완전 투명성을 확인한다. 게임 폴더·Lua·프리셋은 변경하지 않았다. 얼라이언스 새 어깨는 위/아래 절삭0이며, 호드는 승인 Devil의 기존 상단 마감과 패킹을 그대로 따른다.
