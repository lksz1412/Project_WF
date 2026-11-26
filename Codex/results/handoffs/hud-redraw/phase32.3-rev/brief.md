# Step 86 · 변경 영향 지도와 발주

A2 국소 변경 · 작업 A 구현 후 검수 B 1회 및 필요 시 같은 역할 재투입. 기준 f59c85a6. 동시 작업 유닛 1개.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Composition.lua의 GetPartsPlan 및 paint.py의 crest_part | 같은 값과 좌표, 바뀐 입력 생산 | rg deck_crest, crest_part, compose_overlay, crest_corner | 함께 고침 | 완전한 문장이 테두리까지 오는 처리를 왼쪽·위쪽 70%와 안쪽 모서리로 복원 |
| Composition.lua의 Apply, place, TexCoord, fallback | 호출자·불리는 쪽, 기존 사본 | GetPartsPlan·legacy 경로와 등록을 대조 | 확인만 | 기존 대체 텍스처와 Dominos/나머지 배치·계약 보존 |
| 36개 deck_crest.tga와 artwork/catalogue_report.json | 읽는 곳, 생성된 사본 | 파일 패턴 및 verify_sources/verify_zip 사용처 | 함께 고침 | 생성을 재현하고 해시가 현재 텍스처를 설명해야 함 |
| Themes/Crests, hud_parts.py, geometry.json, Core 프리셋 | 입력 생산, 공통 좌표 | crest_part와 parts의 크기·실행 입력을 비교 | 확인만 | 원천 실루엣·치수·공통 규격 보존 |
| paint.py compose_overlay/validate, final_runtime.py, composition/parts.py, final-runtime | 같은 위치의 합성·잠근 시험·이용자 표면 | rg deck_crest 및 활성 렌더 인덱스 대조 | 함께 고침 | 실제 합성 검증과 설명을 현행 결과에 맞춤 |
| composition/run.py 및 설치 빌더 | 기존 경로 시험·파일 소비 | 대체 경로와 기존 공식 패키지 진입점 확인 | 확인만 | 현재 사양으로 다시 빌드하고 배포 바이트 검사 |
| artwork의 역사 PNG, 직전 ZIP, Step85·32.3 Result, Claude 사본 | 기존 산출·기록 | 실제 경로와 Git 기준 확인 | 영향 없음 | 이전에 전달한 결과로 보존 |
