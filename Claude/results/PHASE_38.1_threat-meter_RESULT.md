# Phase 38.1 결과 · 새 어그로 미터와 화면 경고

## Summary
Details 창 안에서 도는 어그로 미터와, 창과 별개로 화면 전체에 뜨는 경고를 새 애드온 DevilForever_ThreatMeter 로 만들었다. 모의 시험과 독립 검수는 통과했고 게임 안에서는 아직 실행하지 않았다.

## Step Range
112~117. 계획과 같다.

## Inputs
마스터 플랜, `handoffs/phase38/brief.md`, 원본 소스 4종과 Tiny Threat(기능 참조), 공개된 포에버 클라이언트 명세.

## Files Created
`Collection/AddOns/DevilForever_ThreatMeter/` 10개 파일, `Collection/tests/threatmeter/run.py`, 마스터 플랜 이력 파일, Step 112~117 이력, 처리표, 세션 대장.

## Files Updated
마스터 플랜(경고 모양, 태세 유지 시간), 38.1 세부 계획서, brief.md.

## Read Coverage
- 총괄: Diag·Judge·Alert·Main·Reader·Meter 전문(뒤에 바뀐 곳은 변경분), Options 1~60. Settings·Locale 과 Options 나머지, 시험 파일 전체는 총괄이 읽지 않았다.
- 검수: 애드온 전 파일, 시험 파일, 연계 파일. 범위는 검수 보고대로이며 세션 기록과 따로 대조하지 않았다.
- 소스 4종의 범위는 마스터 플랜 「소스 해체 결과」에 있다.

## Execution Evidence
Step 112~117 이력과 `handoffs/phase38/iter_1/work_log.md`.

## Validation·Gate·Confirmed
- 확정: threatmeter 시험 46개 통과, detailslayout 통과. 검수 중대 1·중간 7 을 고쳐 남은 중대·중간 0.
- 확정: 네 소스와 6줄 이상 연속으로 같은 코드 0(Step 116 시점 검사, 검수 고침 뒤에는 다시 돌리지 않음).
- 미검증: 게임이 실제로 주는 값, 보스전 작동, 화면 모양, Esc 로 닫기.

## Non-Changes
Details, Tiny Threat, 원본 소스 폴더, 게임 폴더, 창 배치.

## Open Issues
- `core` 시험의 등록 목록 항목 하나는 새 폴더가 아직 등록되지 않아 실패한다. Step 118 에서 푼다.
- 경미 목록은 처리표에 있다. 쓰는 데 걸릴 만한 것: 창의 80% 표시는 79.5 부터 반올림되어 경고보다 조금 먼저 보인다. 힐러가 아군을 대상으로 잡으면 80% 단계는 없고 어그로를 가져온 뒤의 붉은 경고만 뜬다. 공격대 인원이 바뀌면 예상 시간이 잠깐 사라진다.

## Decision Queue
기본값으로 정한 것: 태세를 벗어난 탱커의 역할 10초 유지, 경고를 버튼 아래층에 그림, 주황 띠 최대 4%, 붉은 띠의 밝은 선. 화면 확인 뒤 바꿀 수 있다.

## Next
Phase 38.2, Step 118. 2026-12-22T10:38:19+09:00
