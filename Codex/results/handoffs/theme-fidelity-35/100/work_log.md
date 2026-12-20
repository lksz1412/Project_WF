# Step100 제작 기록

소유: hand/100의 새 export-layout.ps1, work_log.md, proof100.png, before/{alliance,undead,dwarf,troll}.png와 결과 12개 hud.png. Step99와 기존 원본 무변경. 게임 실행·commit 없음.

## 수정 전 영향 지도
| 연결 | 처리 | 영향 |
|---|---|---|
| 새 exporter → before4장/보정12장 → proof100 | 함께 생성 | 오프라인 PNG 계약만 추가 |
| hand/98/geometry.json | 확인만 | native 좌표 입력, 입력 생성자 무변경 |
| hand/98/base/undead,dwarf 3규격 | 확인만 | 저해상도 틀 유지, UHD undead 상부 보존 |
| compact/medium atlas | 확인만 | 지정 alpha>120 경계에서 부품 분리·각 native 크기 배치 |
| V·G의 지정 원본/레이어 | 확인만 | UHD 좌표 그대로 배치, source에는 쓰기 없음 |
| 같은 값 검색·소비자·사본·잠근 시험 | 확인만 | rg 'compact.png|medium.png|theme-fidelity-35' Codex -g '*.ps1': Step99 외 소비자 미발견; 기존 코드 계약 변경 없음 |
| 치환 한 줄 | 해당 없음 | 새 코드/새 파일만 생성 |

단위: 공통 픽셀/리샘플링 → 테마별 기본틀과 chat/column → 해상도별 장식 → 검증/proof. 각 단위를 작성·본문 재독·선행 함수 연결 확인하고 실제 실행 게이트는 12개 경로가 완성될 때 묶는다. UHD 전체 축소는 하지 않는다.
정독: 사용자 제공 AGENTS 전문, hand/100/brief 전문, 마스터 계획1–117, Phase35.2 계획1–4, 요청대장1–10, geometry1–134. flow1–66(후반 재조회 포함), unit_loop1–73, code_comment1–41, runtime1–46. Step99 파일은 수정하지 않는다. compact/medium, approved, 4종 plain/shell/art, 입력틀과 제공 G레이어는 전체 표시. 후속 실행/정독 범위는 아래에 기록.

## 트롤 저해상도 경계 보정
master가 최종 픽셀 검사로 기둥 양끝 알파238~244와 chat1 경계84~114를 보고했다. 수정 전 영향: TrollNative 내부의 각 source 사각을 분리해 리샘플링하는 함수만 추가; 해당 함수의 FHD/QHD 두 출력과 proof만 함께 갱신; 나머지10장 및 UHD before4장은 확인만·재실행 제외. 백업은 D:/Projects/Project_WF/_local_only/hud100-troll-r2tkdyfv의 troll 폴더, proof100.png 및 script/log. 다른 테마용 Draw 계약은 유지하고 TrollNative 호출에만 DrawIsolated를 사용한다.

## 실행 명령과 판정
작업위치 D:/Projects/Project_WF. 새 실행마다 python -c "import tempfile; print(tempfile.mkdtemp(prefix='hud100-',dir='D:/Projects/Project_WF/_local_only'))"로 scratch 생성.
1. pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/100/export-layout.ps1 -RunDirectory D:/Projects/Project_WF/_local_only/hud100-37ropdrn : alliance FHD 생성 후 QHD opening 56픽셀 실패. 원본 자체 검사에서는0이었고, 동일크기 재합성 문제였다. 동일크기는 DrawImageUnscaled로 수정했다. 초기 연락에서 원본 모서리 문제라고 쓴 것은 내 판단 오류였고 master에게 바로 정정했다.
2. 위 명령의 RunDirectory hud100-njdcgrdi : 12경로 실행 PASS. proof 표시 후 master 요청으로 FHD 폭55/57, 드워프 y60/68, 기둥 SourceOver를 반영한 상태 확인.
3. RunDirectory hud100-0zwj33ag : 오른쪽 alliance/troll을 직접 TranslateTransform+ScaleTransform으로 수정 후 12경로 PASS. python - 로 UHD before 4장을 RGB(16,17,20)에 합성해 확정 plain/shell/art의 전체 RGB와 대조, 차이8 초과 픽셀 네 종 모두0. 원 출력 reference.txt. 이 검사는 내 실행이며 master도 별도로 대조했다고 연락했다.
4. 최종: pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/100/export-layout.ps1 . 원 출력 D:/Projects/Project_WF/_local_only/hud100-final-tzvlakp_/run.txt. 미수정 영역에서 GDI의 alpha 변환에 따른 RGB 반올림을 막기 위해 마지막 저장 전 지정 수정 영역 밖을 원본 RGBA로 복원한다. UHD undead 상부216행도 원본 바이트를 보존한다.
5. python - (Pillow·numpy 읽기 검사): 크기/버튼영역 alpha0/상태 alpha255/얼라 chat176/언데드 모든 기둥255/undead·dwarf 저해상도 보호영역 RGBA 차이0/UHD undead 상부 RGBA 차이0. 원 출력 같은 폴더 checks.txt.
6. 트롤 마지막 수정: pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/100/export-layout.ps1 -TrollLowOnly . 원 출력 D:/Projects/Project_WF/_local_only/hud100-troll-r2tkdyfv/run.txt. python - 로 양끝 포함 세로 프레임6곳·기둥 전체와 chat1·2 전체 alpha 검사. 원 출력 같은 폴더 checks.txt. 두 수정 PNG를 소비하는 최종 proof100.png를 전체 표시해 확인했다.

판정: PASS 12 native PNGs, 4 original UHD masters, proof100.
판정: PASS 12 final PNG independent gates.
판정: PASS troll FHD/QHD isolated materials and proof100.
판정: PASS troll fhd/qhd six vertical frame regions alpha255; chat1+2 alpha92.

| 테마 | FHD 대비 | QHD 대비 | UHD 대비 | 크기/버튼 alpha0/상태 alpha255/PNG RGBA 저장 차이0 |
|---|---:|---:|---:|---|
| alliance | 7.387 | 7.387 | 7.353 | PASS |
| undead | 11.412 | 11.586 | 11.819 | PASS |
| dwarf | 6.498 | 4.945 | 4.768 | PASS |
| troll | 11.933 | 12.069 | 10.291 | PASS |
크기: FHD1920×338, QHD2560×392, UHD3840×536. 대비는 상태띠 상대휘도95백분위와 흰색의 비다.

기본값: atlas의 alpha<=120은 부품 분리 때0 처리해 저알파 배경을 제거하고 고품질 리샘플링으로 가장자리를 만든다. FHD alliance/troll57px, undead/dwarf55px; QHD alliance190px, undead/troll229px, dwarf205/183px. 드워프 상단60/68에 맞춰 높이54/64; 각 해상도에 전용 atlas를 쓴다. 트롤 전체 UHD를 축소하지 않고 재질·프레임·채팅·기둥을 독립 크기로 조립한다. 트롤 양쪽 마스크는 오른쪽이 짧은 원그림의 비율대로 유지한다. 게임 내 판독은 미검증.

정독·단위 루프: export-layout.ps1 1–135 최종 전문 재독, Draw/DrawIsolated→TrollNative→Base→Export→Proof 호출을 확인했다. 공통 픽셀 함수, 테마별 틀, native 장식, 보존·검증을 자연 단위로 작성·재독했고 실제12경로와 변경된2경로를 각각 실행했다. 판단 입력의 텍스트 행범위는 첫 정독 절, PNG는 전체 시각 확인. 최종 source·기존 설치본·99 파일에 쓰기 없음. 정리 삭제 없음.

남은 결정 대기 없음. 독립 시각 검수 및 게임 실행은 master 단계로 남긴다. 재호출 시 이 log, brief, 원본·geometry·script를 다시 읽고 같은 파일에서 수정한다. 최종 파일: Codex/results/theme-fidelity-35/{alliance,undead,dwarf,troll}/{fhd,qhd,uhd}/hud.png 12장; hand/100/before/{theme}.png 4장; hand/100/proof100.png; hand/100/export-layout.ps1. 낮은 해상도의 승인 원본은 없으므로 proof에 NEW NATIVE로 구분했다.

## 4K alliance 반올림 1건 보정 · 추가 발주
rounding-brief.md 1행 전문, brief 1–20(전체), 기존 work_log 전문, exporter1–135 전문, geometry1–134, flow1–66, unit_loop1–73, code_comment1–41, runtime1–46 재독. 지정 before와 결과 alliance/uhd PNG 전체 표시. 수정 전 exporter/출력1장/proof/log는 D:/Projects/Project_WF/_local_only/hud100-rounding-s0wo62w6에 백업했다.
| 연결 | 판정 | 처리 |
|---|---|---|
| Export → alliance/uhd/hud.png → Proof | 함께 수정 | UhdArt 직후 before와 같은 픽셀 보관, rim2px 밖 RGBA 복원 |
| before/alliance.png 및 source native base·texture | 확인만 | SHA256 보존, before 재저장 금지 |
| 나머지11장 및 기타 테마 before | 확인만 | AllianceOnly로 실행 제외, SHA256 비교 |
| 101 metrics·보고 | 범위 밖 | 읽기·수정 안 함 |
| 치환 한 줄 | 해당 없음 | 새 선택 실행 옵션과 해당 분기의 바이트 복원만 |
보정 단위는 Export의 UHD alliance 분기와 옵션 필터, 소비자 proof다. 사전에 읽은 호출체인과 계약을 유지하고 실제 해당 한 경로만 구동한다.
실행: pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/100/export-layout.ps1 -AllianceOnly . 판정: PASS alliance/uhd 3840x536 openingAlphaPixels=0 statusAlpha=255 contrast=7.353 PNG roundtrip=0. 판정: PASS alliance UHD rim rounding correction and proof100; before preserved.
직접 검증: python - (Pillow/numpy 전체 픽셀 비교 및 hashlib SHA256 대조, 이미지 편집 없음). 판정: before 대비 정확한2px rim 밖 RGBA 차이0; 바 내부 alpha>0 픽셀0; rim alpha최소/최대255/255; 이번 수정에서 rim RGBA 차이0. 반올림23122픽셀 RGB최대4만 복원했고 alpha변경0. source native base의 보호영역 RGBA 차이0(기존 before도0), 새 차이 추가0.
수정 전후 해시: 해당 alliance/uhd/hud.png만 변경; 나머지20개 HUD(Step99 포함)·before4장·base/texture2개 SHA256 동일. 나머지11장 재생성 없음. before 저장 호출은 AllianceOnly에서 건너뛴다. Proof 소비자만 갱신했고101 파일은 손대지 않았다.
원 출력·해시·중간판: D:/Projects/Project_WF/_local_only/hud100-rounding-s0wo62w6/{run.txt,checks.txt,hashes.json,hud-before-correction.png}. 최종 exporter1–138 전문 재독으로 UhdArt 캡처→FixAlliance→RestoreProtected→rim밖 바이트복원→Save 및 AllianceOnly 필터→Proof 연결을 확인. 이번 재독 brief 행수는1–19(앞의1–20 표기는 이 실제 행수로 보완). 남은 결정 대기 없음. commit·삭제·원본 변경 없음.
