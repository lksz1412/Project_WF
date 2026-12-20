# Step 99 제작 기록

소유: hand/99/export-layout.ps1, work_log.md, proof.png와 orc·tauren·horde × fhd·qhd·uhd의 새 hud.png 9장. 기존 파일은 읽기 전용. 게임 미실행.

## 수정 전 영향 지도
| 연결 | 판정 | 처리 |
|---|---|---|
| 새 export-layout.ps1 → hud.png 9장 → proof.png | 함께 생성 | PowerShell/C# 단일 실행, PNG 재개방 후 픽셀 검증 |
| hand/98/geometry.json | 확인만 | 3규격 좌표 입력; 생성자 convert-base.ps1은 무변경 |
| hand/98/base/{theme}-{preset}.png | 확인만 | 원본 RGBA 읽기, 수정 범위 밖 동일성 검사 |
| hand/99/metals.png | 확인만 | alpha>125 경계 실측, 5부품 분리 |
| 같은 값·용어/읽는 쪽·생성자·사본·잠근 시험 | 확인만 | rg -n 'theme-fidelity-35|geometry.json|metals.png' Codex -g '*.ps1' -g '*.py': 새 exporter 외 소비 코드 미발견; 독립 오프라인 산출물이라 기존 함수 계약·시험 변경 없음 |
| 치환 한 줄 | 해당 없음 | 신규 exporter와 새 결과만 생성 |

읽기: 사용자 제공 AGENTS.md 전문; 정책 feedback_flow_interruption.md, feedback_unit_loop.md, feedback_code_comment_discipline.md, feedback_post_edit_runtime_verification.md 전문. 계획 2026-12-21-theme-fidelity-plan.md와 phase35.2 세부계획 전문, 해당 REQUEST_LEDGER_phase35.1.md 전문(R53~56), hand/99/brief.md 전문, hand/98/convert-base.ps1 및 geometry.json 전문. metals.png와 기준 9 PNG 전체 표시. 줄 수와 구현 재독 범위는 실행 뒤 기록.

단위: (1) alpha 경계·부품 리샘플링, (2) 장식 교체와 상태띠 wash, (3) 동일성·대비·높이·접합 검사 및 전후 proof. 셋이 한 실행 파일의 호출 체인을 이루므로 실제 실행 게이트는 완성 후 한 번에 수행. 각 함수 작성 후 입력/출력 계약과 앞 함수 연결을 확인한다.
기본값: 상태띠는 bottom+border부터 stat행만 RGB(35,19,9), alpha 0.48 wash. 작은 장식은 55×36/55×26, 망치 중·대는 원본 높이99/143에서 종횡비 보존. 외부 결정 대기 없음.

## 실행·판정
실행 명령(작업위치 D:/Projects/Project_WF):
- python -c "import tempfile; print(tempfile.mkdtemp(prefix='hud99-',dir='D:/Projects/Project_WF/_local_only'))"
- pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/99/export-layout.ps1 -RunDirectory D:/Projects/Project_WF/_local_only/hud99-to70rpkt
- 접점 수정 뒤: 위 명령의 RunDirectory를 D:/Projects/Project_WF/_local_only/hud99-93nsntvk로 새로 실행.
- 최종: pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/99/export-layout.ps1
- python - 로 Pillow 원본/결과 RGBA·상태 alpha 읽기 검사(편집 없음). 원 출력: D:/Projects/Project_WF/_local_only/hud99-nzr1p0k5/independent.txt. 최종 exporter 출력: 같은 폴더 run.txt. 앞선 원 출력: hud99-to70rpkt/run.txt, hud99-93nsntvk/run.txt.
- PowerShell Get-FileHash로 최종 실행 전후 입력 35개(기준 PNG33, geometry, atlas) SHA256 대조.

판정: PASS nine native PNGs and proof; all PNG round-trip RGBA verified.
판정: PASS 9 output sizes and protected region gates.
판정: PASS source SHA256 unchanged: 33 baseline PNGs, geometry, atlas.

| 결과 | 크기 | 바뀐 픽셀 | 범위 밖 RGBA 차이 | 상태띠 흰색 대비 전→후 | 양쪽 장식 유효 높이 | railGap |
|---|---|---:|---:|---|---|---:|
| orc/fhd | 1920×338 | 2068 | 0 | 해당 없음 | 36/36 | 0 |
| orc/qhd | 2560×392 | 0 | 0 | 해당 없음 | 무변경 | 해당 없음 |
| orc/uhd | 3840×536 | 0 | 0 | 해당 없음 | 무변경 | 해당 없음 |
| tauren/fhd | 1920×338 | 44448 | 0 | 2.420→6.157 | 26/26 | 0 |
| tauren/qhd | 2560×392 | 61440 | 0 | 2.427→6.161 | 무변경 | 해당 없음 |
| tauren/uhd | 3840×536 | 107520 | 0 | 2.190→5.747 | 무변경 | 해당 없음 |
| horde/fhd | 1920×338 | 10122 | 0 | 해당 없음 | 44/44 | 0 |
| horde/qhd | 2560×392 | 34138 | 0 | 해당 없음 | 99/99 | 0 |
| horde/uhd | 3840×536 | 81183 | 0 | 해당 없음 | 143/143 | 0 |

경계 실측 alpha>125, 오른쪽·아래 제외 좌표: orc [53,159,391,363], tauren [427,190,853,363], 작은 망치 [895,112,1212,363], 중간 [94,492,1142,717], 큰 [43,845,1217,1125]. alpha>0의 기존 호드 위쪽 최대 x는 좌/우 각각 fhd70/71, qhd247/248, uhd459/462다. 정수 실루엣 폭보다 반투명 잔상이 넓어 이를 동적으로 전부 지운다. 망치 본체가 안쪽 프레임에 붙도록 6/8/21px 이동하고 프레임 내부를 자른다. 중·대의 종횡비는 유지하며 손잡이 끝은 화면 밖으로 연장한다. 원본 rib 뒤 4/4/8행의 장식 잔상은 원본 중앙의 같은 행 프레임 색으로 복원한다. 원본 바의 내부·상단·양쪽 세로 프레임은 RGBA 그대로임을 독립 비교했다.

단위1: Read/Make/Sprite/Resize/Put 작성·재독·연결 확인 후 실제 5부품 경계·PNG 바이트 게이트 PASS. 단위2: Export 작성·재독, 실제 9경로 실행 PASS. 단위3: Contrast/Proof 및 실행부 재독 후 대비·양끝 높이·알파·바/채팅/문장 보존 검사 PASS. 최종 proof.png 전체를 직접 표시해 양끝과 상태띠 전후를 확인했다. proof는 원배율 1:1이며 투명부는 회색에 합성한 진단이다.
초기 실행은 System.Console 참조 누락을 고쳤고, OS 임시 폴더의 호출 간 접근 제한으로 프로젝트 _local_only의 새 scratch를 썼다. 중간 proof에서 잔상과 접점 확인 후 위 수정 적용. 정리 삭제·게임 경로 변경·commit은 하지 않았다.

## 정독 범위
- feedback_flow_interruption.md 1–66; feedback_unit_loop.md 1–73; feedback_code_comment_discipline.md 1–41; feedback_post_edit_runtime_verification.md 1–46.
- Codex/plans/2026-12-21-theme-fidelity-plan.md 1–117; phase35.2 세부계획 1–4; Codex/results/REQUEST_LEDGER_phase35.1.md 1–10; hand/99/brief.md 1–3.
- hand/98/convert-base.ps1 1–73; geometry.json 1–134. PNG atlas와 기준9장 및 최종 proof는 전체 표시.
- export-layout.ps1 처음~끝 전체 재독. 바뀐 함수 호출과 9개 출력 연결을 확인했다. 기존 코드 소비자는 검색에서 발견되지 않았다.
- 부가 읽기: hud35/.gitignore, CLAUDE.md, Codex home tools/banned_lexicon.json 전문. 범위 밖 변경 없음.

남은 결정 대기 없음. 게임 실행 품질과 독립 검수는 미수행이며 master가 다음 단계에서 진행한다. Step100은 착수하지 않았다. 재호출 시 위 파일·입력과 work_log를 다시 읽고 이 exporter에서 수정한다. 모든 최종 PNG는 Codex/results/theme-fidelity-35/{orc,tauren,horde}/{fhd,qhd,uhd}/hud.png.

## FHD 잔상 보정 · master 추가 발주
확대 근거 hud35-159.png 전체를 직접 열어 기존 오크 징과 토템 뿔이 새 부품 아래에 중복된 것을 확인했다. 수정 전 영향: Export의 FHD orc/tauren x0..54 및 대칭, y118..124만 함께 고침; 같은 함수의 다른 7경로는 확인만(실행 제외); Proof는 두 출력 소비자로 재생성. 9 PNG·proof·script·work_log 중간판을 D:/Projects/Project_WF/_local_only/hud99-correction-qh6obhdm에 복사 보존. 해당 행의 원본 중앙 55px 질감으로 교체하며 토템 아래 그림을 복제하지 않는다.
보정 실행: pwsh -NoProfile -File _local_only/hud35/Codex/results/handoffs/theme-fidelity-35/99/export-layout.ps1 -FhdCapsOnly.
판정: PASS two FHD caps re-exported and proof regenerated; all written PNG round-trip RGBA verified.
판정: 중간판 대비 orc/fhd 768픽셀, tauren/fhd 770픽셀만 변경; 지정한 x/y 밖 차이 0. 다른 7장 RGBA 차이 0. 최종 기준 대비 변경 수는 orc/fhd 2836, tauren/fhd 45218이며 이전 표의 두 행을 대체한다. 높이36/26, 대비6.157, railGap0 유지.
실제 독립 확인 명령: python - (Pillow로 백업 9장과 최종9장의 모든 픽셀 비교; 편집 없음). 원 출력: D:/Projects/Project_WF/_local_only/hud99-correction-dh6wa7ot/{correction.txt,region.txt}. 앞선 파싱 실패는 같은 수정 중 문자열 보간을 바로잡은 것이며 출력은 backup 폴더 correction.txt에 있다. 최종 script 1–132 전문 재독, proof.png 전체 표시로 새 장식 아래 징·뿔 중복이 제거된 것을 확인했다. 새 결정 대기 없음.
