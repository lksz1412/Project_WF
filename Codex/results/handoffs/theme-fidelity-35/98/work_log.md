# Step 98 · 기계 변환 기록

입력 전문 읽기: 발주 brief.md 1~2행, feedback_flow_interruption.md 1~66행, feedback_unit_loop.md 1~73행, D:/Projects/AGENTS.md 1~80행, 마스터 계획 1~116행, Phase 35.1 세부계획 1~2행, REQUEST_LEDGER_phase35.1.md 1~10행, 설치 WholeFrames.lua 1~554행(출력 잘림 구간은 1~190, 191~390, 391~554로 다시 읽음). 사용자 메시지의 AGENTS 지침 적용. 프로젝트 루트와 hud35의 AGENTS.md는 없음.

## 변경 전 영향 지도
|연결|판정|조치|
|---|---|---|
|WholeFrames.lua의 theme/preset/top/bottom/width/pieces|좌표·입력 생성 정의|읽기 전용, 각 TGA 캔버스와 영역 대조|
|Themes/<theme>/Whole/<preset>/*.tga|원시 BGRA 데이터|읽기 전용, 헤더·방향·영역 검사|
|base/<theme>-<preset>.png|후속 비교용 입력|새 33개만 생성, 크기 및 픽셀 대조|
|변환 도구·work_log|재현과 결과 기록|98 내부 새 파일만 생성|
|게임 코드·설정·설치본·다른 작업자 파일|기존 소비 경로|변경 없음, 호출 계약 변경 없음|
|쌍둥이 사본·잠근 시험|기존 자산 변환에 연결된 수정 대상 없음|새 파일 이외 쓰기 없음|

치환 형태: 각 원시 BGRA 픽셀 → 동일 RGBA PNG 픽셀. 확대·축소·합성 연산 없이 좌표 오프셋 y-top만 적용. 투명 픽셀 RGB도 보존한다. 자연 단위는 theme/preset 한 장이며 단위마다 영역과 저장 후 픽셀 검증을 1회 수행한다. dwarf/undead는 이전 버전 틀 참고용이다.

첫 실행은 Add-Type의 System.Private.Windows.GdiPlus 참조 누락으로 변환 시작 전에 종료(exit 1). 도구 참조를 추가했다. 이미지 출력은 아직 생성되지 않았다.
두 번째 컴파일도 System.Private.Windows.Core 참조 누락으로 변환 시작 전 종료(exit 1). 현 PowerShell 제공 System.Private.Windows*.dll을 함께 참조하도록 수정했다.

## 실행 결과 · 자체검수 1회
명령: pwsh -NoProfile -File convert-base.ps1
PowerShell Add-Type C# Bitmap.LockBits로 비압축 TGA BGRA를 그대로 배치. PNG 저장 후 재개방하여 색상·알파 전체 바이트 대조. Coverage 배열로 각 픽셀 1회 배치 검사.
| 파일 | 유효 크기 | 조각 수 | 빈틈 픽셀 | 겹침 픽셀 | RGBA 불일치 |
|---|---|---:|---:|---:|---:|
| devil-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| devil-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| devil-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| horde-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| horde-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| horde-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| human-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| human-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| human-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| dwarf-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| dwarf-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| dwarf-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| gnome-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| gnome-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| gnome-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| nightelf-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| nightelf-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| nightelf-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| orc-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| orc-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| orc-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| tauren-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| tauren-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| tauren-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| undead-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| undead-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| undead-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| skyborne-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| skyborne-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| skyborne-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
| skyborne-horde-fhd.png | 1920×338 | 16 | 0 | 0 | 0 |
| skyborne-horde-qhd.png | 2560×392 | 6 | 0 | 0 | 0 |
| skyborne-horde-uhd.png | 3840×536 | 12 | 0 | 0 | 0 |
33개 모두 PASS. 입력 파일에는 쓰기를 수행하지 않았다. dwarf/undead 6장은 이전 틀 참고용이며 최신 확정 그림이 아니다. 게임 실행·시각 품질 판단은 이 기계 변환 범위 밖이다.
