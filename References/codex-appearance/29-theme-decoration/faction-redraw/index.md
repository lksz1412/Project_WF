# 호드 R45 · 얼라이언스 R49 은빛 상태띠

실제 제품 TGA를 Lua `Composition:Apply`의 배치로 합성했다. 게임 장면·예시 글·아이콘을 얹은 시뮬레이션이며 게임 클라이언트 갈무리가 아니다. 미술 최종 승인과 게임 필터링·가독성·장식 층 연계는 후속 확인이다.

| 테마 | UHD 전체 | 왼쪽 / 오른쪽 원배율 | 우하단 문양·상태띠 원배율 | FHD / QHD |
|---|---|---|---|---|
| 호드 | [게임 배경 합성](horde/uhd-gameplay-sample.png) | [왼쪽](horde/uhd-gameplay-left-1x.png) · [오른쪽](horde/uhd-gameplay-right-1x.png) | [480×220](horde/uhd-gameplay-footer-right-1x.png) | [FHD](horde/fhd-gameplay-sample.png) · [QHD](horde/qhd-gameplay-sample.png) |
| 얼라이언스 | [게임 배경 합성](alliance/uhd-gameplay-sample.png) | [왼쪽](alliance/uhd-gameplay-left-1x.png) · [오른쪽](alliance/uhd-gameplay-right-1x.png) | [480×220](alliance/uhd-gameplay-footer-right-1x.png) | [FHD](alliance/fhd-gameplay-sample.png) · [QHD](alliance/qhd-gameplay-sample.png) |

각 테마의 `<preset>-parts-dark/light.png`는 기본 부품의 실제 Lua 배치, `-official-dark/light.png`는 등록한 끝 장식 포함 모형, `-complete-dark/light.png`는 QHD15px·UHD113px의 별도 연결 제안까지 포함한 모형이다. FHD는 별도 연결이 없다. 기존 Lua는 끝 장식과 연결 제안을 아직 그리지 않는다. 장식 TGA와 기본 cap의 어깨 픽셀은 겹치지 않게 나눴고, 합치면 같은 위치의 새 원화 RGBA와 일치한다.

- 호드: [기본 UHD](horde/uhd-parts-dark.png) · [공식 장식 모형](horde/uhd-official-dark.png) · [연결 제안 포함](horde/uhd-complete-dark.png) · [밝은 바탕](horde/uhd-complete-light.png).
- 얼라이언스: [기본 UHD](alliance/uhd-parts-dark.png) · [공식 장식 모형](alliance/uhd-official-dark.png) · [연결 제안 포함](alliance/uhd-complete-dark.png) · [밝은 바탕](alliance/uhd-complete-light.png) · [중앙 은빛 레일 1:1](alliance/uhd-rail-center-1x.png).

현재 호드는 R45, 얼라이언스는 R49 제품이다. 얼라이언스는 해상도마다 한 물체로 새로 그린 하단에서 양끝·잎·세로기둥과 가로 단면을 1:1 정수 픽셀로 옮긴다. 원화의 두꺼운 은면 곡선과 낮은 잎, 남색 안쪽 금선을 유지한다. 필수 `rivet.tga`는 규격 그대로 완전히 비워 원형 스터드가 없다. 실제 상하8개 배치를 제외한 재조립과 세 해상도의 모든 픽셀이 같다. 빈 stud 셀의 bbox나 확대·축소는 실행하지 않는다.

호드는 승인 `d4bcae92` 데빌의 세 해상도 그림에 승인 오크의 색차만 입힌다. 픽셀 좌표·알파와 재질의 접힘·명암 위치를 유지하며 안쪽은 깊은 적갈, 닳은 테는 회갈, 어두운 면은 흑철이다. [실제 표본 좌표·RGB·해시와 색 처리](horde/palette-transfer.json) · [승인 데빌과 실제54제품 형상·명암 대조](horde/approved-devil-shape.json). 원화 알파 차이0, 명암 반올림 오차 최대0.496/255, native 제품의 최대 명암 차이2.017/255·최소 상관0.999849다. 상태띠 알파는 호드의162/255를 유지한다.

[호드 현재 입력·등비 패킹](horde/sources.json) · [얼라이언스 현재 입력·원배율 패킹](alliance/sources.json) · [R45와 직전 R43의 실제 이미지 대조](r45-vs-r43.json) · [R44 스터드 제거 국소 대조](alliance/r44-stud-removal-diff.json).

R41 `9a03bc2f`·반려 R42 `5e77cde5`와 R43은 과거 이력이다. [R42/R41](r42-vs-r41.json)·[R43/앞선 두 판](r43-vs-previous.json), [R43 스터드 교체](alliance/stud-finish-diff.json), 기존 기둥/레일 보완 JSON과 compatibility-r43은 당시 자료이며 현재 제품 검사가 아니다. R43 제품·입력·기술 결과의 사전 보관 위치는 [R44–R45 시작 기록](r44-r45-start.json)에 남겼다.

| 고정값·실측 | 호드 | 얼라이언스 |
|---|---|---|
| 채팅 바탕 RGBA(설정값) | 26,15,11,92 | 11,20,34,92 |
| 상태띠 알파(현재값) | 몸통162·마지막 금속선255 | 본문·마지막 금속선 모두255 한 겹 |
| 좌우 어깨 native 크기 FHD/QHD/UHD(실측) | 55×64·63 / 229×76 / 433×108 | 55×64 / 229×76 / 433×108 |
| 도미노스 외벽 alpha≥150 접촉 줄 L/R(실측) | 60/59 · 72/72 · 104/104 | 60/60 · 72/72 · 104/104 |
| 합성 후 위 몸통 완전 투명 비율(실측) | 98.03% · 94.39% · 93.14% | 98.33% · 97.18% · 97.26% |

기존 문양6장은 `9313a13a`와 바이트 동일하다. 실제 Lua 채팅3 우하단에 원래 문양의 왼쪽·위70%×70%, 최대 알파55로 표시된다. 문양 아래의 바탕색과 합성되므로 그 픽셀의 최종 RGBA는 단색 채팅 바탕과 다르다. 도미노스 전체 외곽·보조 바·다섯 칸 내부·상태 글 영역의 새 어깨 침범은0, 공식 장식 상자 초과·지원체 중복도0이다.

## R49 얼라이언스 현재 판정

상태띠는 바로 위 받침과 같은 해상도의 원화에서 256열의 닳은 은빛 챔퍼를 가져온다. FHD (100,674)–(356,690), QHD (100,705)–(356,727), UHD (100,784)–(356,811)의 정수 픽셀이다. 배율은1이며 위·아래 단면은 한 번씩 보존하고 부족한 높이만 가운데 원래 scanline을 반복한다. 64열 반복이나 어두운8행 중앙값으로 대체하지 않는다. 원래 색차와 가로 마모를 유지하면서 글자 뒤는 같은 은판의 그늘진 표본에 맞추고, 글자 바깥 위·아래에는 은빛 반사를 남긴다. 맨 아래1행은 같은 원화의 은색 반사 행이며 새 금선이 아니다.

기준 `d95df57b`와 실제702제품을 대조해 상태9장의 RGB만 변경, 모든 알파·상태 밖 RGBA 차이0, 다른693제품 동일이다. 위 ribbon의 기존 그림자 RGB도 분리해 그대로 보존했다. 채팅(11,20,34,92), 기둥 상태 RGBA0과 금선6경로는 변하지 않았다. 상태 전폭은255이며 흑백 배경 차이0이다.

| 실제 측정 | FHD | QHD | UHD |
|---|---|---|---|
| 상태 본문 명도 폭 | 34.028 | 32.056 | 33.376 |
| 예시 글자 대비 최소 / 하위5% | 4.827 / 4.972 | 5.075 / 5.220 | 4.985 / 5.111 |
| 상태 이음 최대 평균 차이 / 허용값 | 1.152 / 10.121 | 1.292 / 10.222 | 1.190 / 9.881 |

정규 stage260/260·실제품262/262, 부품660개 문제0·구성18/18·8/8 모두 rc0다. [현재 검사](alliance/checks.json) · [새 원배율 재질·실제 source 좌표](alliance/sources.json). 글자 대비는 일반 견본의 #E1D9CB 예시 글자가 놓이는 실제 native 픽셀에서 잰 값이며 게임의 모든 글꼴·색을 보장하지 않는다. 현재 일반 견본은 R49이고 실게임 관측은 없다.

## R48 얼라이언스 당시 판정·보관

사용자 정정에 따라 기준 `cb17659d`에서 상태 바탕을 전폭 255/255로 바꿨다. 세 해상도 `deck_fill`·양쪽 `deck_cap` 9장의 상태 알파만 바뀌고 전체 RGB는 같다. 채팅은 (11,20,34,92), 네 기둥은 상태 첫 행부터 RGBA0이며 한 겹 바탕을 유지한다. 금선·모서리·문양·원화·기하와 나머지693제품은 동일하다.

정규 stage257/257·실제259/259, 부품660개 문제0·구성18/18·8/8 모두 rc0다. 실제 상태 영역 FHD42240/QHD61440/UHD107520픽셀이 모두255이며 검정·흰 배경 합성 차이0이다. 비대상812파일 변경0이다. 당시 검사와 그림은 Git `d95df57b`에 보존했다. 현재 일반 견본은 위 R49 제품이다.

## R47 얼라이언스 당시 판정·보관

직전 `9cdd53c5`에서 바깥 채팅1·3의 금선과 상태 본문만 고쳤다. FHD/QHD/UHD 양끝의 가로 직선 전체를 해당 fill의 등록 단면·화면 x 위상과 맞춰 바닥 밝은 행의1/2/2px 계단을 없앴다. 바깥 세로 금선은 각 해상도의 같은 원화에서 고정6/8/12px 폭 안으로 원배율 이동했다. 네 바깥 모서리는 원래 쇳면과 native 금색·명암 단면으로 반경3/5/9px의 작은 둥근 곡선을 이어 마감했다. 확대·축소는0이고 새 원화·좌표·구획 변경은 없다. 중간 네 기둥은 상태 시작 전 모든 RGBA가 직전판과 같아 기존 곡선을 보존한다.

상태 항목 바탕은 왼쪽 글자 아래부터 전폭 본문이 알파92, 맨 아래1행은255다. `deck_joint`는 상태 시작 행부터 RGBA0으로 비워 아래 공통 막 한 겹만 보인다. 상태 재질 RGB와 채팅(11,20,34,92)·문양은 보존했다. `chat_background_matches`는 채팅 행만 검사하고, 상태는 독립적으로 전체92/마지막255를 검사한다. 고정 알파 예외와 공통 알파 검사의 예외는 Alliance의 해당 상태 행에만 적용하며 나머지 픽셀을 계속 대조한다.

정규 stage257/257·제품259/259, 전체 부품660개 문제0·구성18/18·8/8 rc0다. 여섯 바깥 경로 모두 `R−B>30`, `R>60`, 알파255인 실제 픽셀의8이웃 경로로 윗선→바깥벽→아랫선이 연결된다. cap 직선 전체는 밝기 peak와 금색 색차 peak의 행 오차0이며, UHD 바깥 세로 직선은 양쪽256/256행에 금선이 보인다. 당시 검사는 Git `cb17659d`에 보존했다. [R47 실제 변경·알파·보존 범위](alliance/r47-frame-status-diff.json).

전체702제품 중 얼라 `deck_fill`, 양쪽 `deck_cap`, `deck_joint` 각3해상도12개만 바뀌고 나머지690개는 동일하다. 원화·등록·상태 RGB·문양·중간 기둥 상부·다른812파일·manifest 값은 그대로다. `r46-native-delivery.json`과 아래 R46 수치는 당시 기록으로 보존하며 현재 제품을 가리키지 않는다. 실제 게임 관측과 필터링·가독성은 미검증이다.

## R46 얼라이언스 당시 판정·보관

세 입력은 FHD `8273e141…`, QHD `031632cb…`, UHD `4ae73baa…`다. [등록 좌표](../artwork/faction-redraw/alliance/native-registration.json)와 [제작판 기준](../artwork/faction-redraw/alliance/native-layout.json)을 읽고, FHD/QHD는 같은 새 원화의 외곽 L마스크와 원래 알파의 최솟값을 쓴다. UHD는 원래 알파다. 8 미만 잔여 알파만0으로 정리한다. R46 당시18개 native crop과 입력·마스크 해시는 커밋 `9cdd53c5`의 `sources.json`에서 재현한다. 현재 `sources.json`은 바깥 채팅 벽·모서리 표본을 추가한 바깥 벽·모서리와 현재 은빛 상태 표본을 합친23개 native crop, R47 금선과 R49 상태 마감 정보를 기록한다. 소스 패킹 중 실제 `Image.resize` 호출을 금지하며 세 해상도 시도 횟수0을 측정했다. 고정 알파와 기존 문양은 별도 계약 입력이며 과거 미술 RGB를 새 재료로 쓰지 않는다.

단축바 아래 단면은 surround-bottom 6/8/12행 + band의 보이는4행 + deck-top 6/8/12행으로 같은 원화의 연속16/20/28행이다. 중앙 직선은64 native 폭을 반복하고 타일 끝의8열을 같은 소재로 잇는다. 세로 직선 표본은24/26/32행이며64행 반복 자산의 양끝도 마감한다. 등록된 모서리와 실제 부품의 접점3px 안 RGB만 이음 보정한다. 양끝과 기둥 몸통은 배율1·절삭0이며 [실제 출처·제품 전후 측정](alliance/r46-native-delivery.json)에 기록했다.

R46 당시 실행은 정규 stage224/224·실제 제품226/226, 전체 부품660개 문제0·구성 시험18/18·8/8이다. 전체702제품 중 얼라51개만 바뀌고 문양3개·빈 rivet3개 및 다른645제품은 그대로다. 설치 직전·직후812비대상 파일과 다른 manifest 행 차이0이다. 원배율 양쪽4px 간격은 각4행 모두 불투명8픽셀로 연결되고 보호영역 침범·공식상자 초과·장식 중복은0이다.

상태띠는 고정162/끝255, 기둥 발은 전체255를 유지한다. 같은 새 그림의 불투명 어두운 쇳결을 기준으로 RGB 명암을 낮추고 cap·발·밑선에 같은 마감을 적용했다. 알파 차이 때문에 검정/흰 배경에서 발의 명도 차이가 남는다. 이 잔차와 실제 색 연산을 `r46-native-delivery.json`에 분리 기록했으며 투명 발로 숨기지 않았다. 미술 승인과 실게임 필터링·가독성은 미확인이다.

[Devil 기본 호출 재현](alliance/r46-devil-compatibility.json)은212/212·54TGA/34PNG 동일, [Horde 재현](alliance/r46-horde-compatibility.json)은224/224·57TGA/34PNG 동일이다. 이는 새 격리 실행의 호환 검사이며 기존 납품 당시 기록을 덮거나 재인증한 것이 아니다. R45의 `delivery-check.json`·`r45-vs-r43.json`·아래 R45 수치는 당시 이력으로 보존한다.

## 재현과 판정

작업 폴더 `D:/Projects/Project_WF/_local_only/rf27`에서 한 테마씩 실행한다. 아래 `horde`를 `alliance`로 바꾸면 두 번째 테마다. 출력된 새 STAGE 경로를 설치에 넣는다.

```powershell
python -X utf8 References/codex-appearance/29-theme-decoration/tools/make_horde_devil_palette.py
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw.py --theme horde --install <STAGE>
python -X utf8 References/codex-appearance/29-theme-decoration/tools/devil_redraw_verify.py --theme horde
python -X utf8 References/codex-appearance/29-theme-decoration/tools/preview_devil_gameplay.py --theme horde --capture D:/Projects/Project_WF/outputs/capital-hud-477-931/claude-images/play-screens/R219_2026-11-25_2218_installed-7c64e649_0.webp
```

R45 당시 실행에서 정규 stage 검사각224/224, 제품 검사 각각226/226, 전체 부품660개 문제0, 구성 시험18/18·8/8 모두 rc0다. 테마마다 생성한 TGA57장 중 문양3장을 보존했고 실제 변경은 각각54장이다. 각 설치 직전·직후에는 다른 진영까지 포함한812개 비대상 파일과 다른 manifest 행의 차이가0임을 확인했다. 백업과 자세한 raw 출력은 ignored stage에 두고 판정 줄은 [작업 기록](work_log.md)에 남겼다.

[호드 검사](horde/checks.json) · [얼라이언스 현재 R49 검사](alliance/checks.json) · [호드 설치 범위](horde/install-scope.json) · [얼라이언스 설치 범위](alliance/install-scope.json) · [R45 제품·입력 인계 대조](delivery-check.json) · [R45 Devil 기본 호출 재현](devil-compatibility-r45.json).

R45 당시 기본 Devil을 새 격리 경로에 재생성해212/212를 통과했고, 승인54TGA·34기술PNG와 바이트가 같았다. 새로 더한3개 검사는 공통 검사에서 얼라이언스 rivet의 완전 투명성을 확인한다. 게임 폴더·Lua·프리셋은 변경하지 않았다. 얼라이언스 새 어깨는 위/아래 절삭0이며, 호드는 승인 Devil의 기존 상단 마감과 패킹을 그대로 따른다.

얼라이언스 현재 원배율 경로는 `devil_redraw.py --theme alliance`가 `alliance_native_pack.py`를 호출한다. 동일한 정규 install/verify/gameplay 명령을 쓴다. `alliance_native_receipt.py`는 R46 당시 영수증 도구이므로 R47 작업에서는 실행하지 않았고, R47 전후 자료는 `r47-frame-status-diff.json`에 별도로 저장했다.
