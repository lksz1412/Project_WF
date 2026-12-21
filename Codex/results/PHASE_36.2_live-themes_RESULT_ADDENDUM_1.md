# Phase 36.2-rev · 기본 마나 배경 조정

## Summary

Amends · PHASE_36.2_live-themes_RESULT.md 중 마나 배경을 그대로 뒀던 상태에 대한 보충 기록이다. 현재는 소모한 마나의 기본 배경이 투명하다.

## Step Range

109

## Inputs

Reason · R78·79 및 R85~87. 기존 파란색 때문에 남은 마나의 끝이 잘 보이지 않았다.

## Files Created

109 하위 실행·검수 자료와 시험, 요청 대장과 세부계획, 이번 보충 기록.

## Files Updated

Change · 기존의 파란 배경 #111166을 그리던 기본 마나 막대에 배경 알파 0을 적용했다. 기존 사용자 지정 색은 보존한다. PowerBar.lua와 PitBull4.patch를 동기화했다.

## Read Coverage

계획 1~151, 세부계획 1~3, 대장 1~14, PowerBar 1~308, BarModules 1~795, BetterStatusBar 1~1580, AltManaBar 1~271. 그 외 범위는 Step 109 이력 및 109/work_log.md와 검수 기록에 있다.

## Execution Evidence

Step 109 — 핏불 기본 마나 소모부 투명 처리.md, 109/checks.md·color.md·patch-check.md.

## Validation·Gate·Confirmed

Re-validation · 수정판 26개 시나리오, 기존 3개 시험, 패치 복원 및 게임의 실제 소모부 확인. R87에서 사용자가 적용을 확인했다.

## Non-Changes

게임에서 보조바, 다른 자원과 테마, 애드온 설정, 위크오라를 변경하지 않았다.

## Open Issues

수정 후 시험 모드는 코드로 확인했다. 실제 전투나 직업 전환은 미검증이다. 첫 시험 명령어 안내에 불필요한 문자가 있어 일반 채팅에 표시됐고 안내를 정정했다.

## Decision Queue

R88 답변은 잔여 작업 안내다. 후속 작업은 시작하지 않는다.

## Next

Ledger Update · 36.2-rev 대장 R78~88 및 109 기록. 다음 신규 단계 번호는 110이다.
