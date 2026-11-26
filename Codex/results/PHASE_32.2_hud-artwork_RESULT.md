# Phase 32.2 · 하단 외관 제작 결과

## Summary
13개 테마의 세 해상도용 텍스처와 실제 부품 미리보기를 완성했다.

## Step Range
83–84.

## Inputs
기준 좌표와 원배율 도면, 사용자가 정한 위치·폭·투명도와 기존 종족·진영 문장 및 색과 재질.

## Files Created
필수 TGA 624개와 문장 36개, 제작 도구, 검증용 PNG와 자료 색인.

## Files Updated
Codex 전용 계획·요청 대장·단계 이력. 제작 도구를 13개 테마용으로 확장했다.

## Read Coverage
Step 83과 Step 84의 근거 및 독립 검수 기록에 파일·행 범위를 남겼다.

## Execution Evidence
`paint.py --all`과 단계 이력, [아트 갤러리](../../References/codex-appearance/28-devil-structure/artwork/index.md), [독립 검수](handoffs/hud-redraw/phase32.2/review-84.md).

## Validation·Gate·Confirmed
TGA 660개 해시 일치, PNG 198개 재현, 실제 자산 39조합 독립 합성 일치. 10관점 중대·중간·경미 0.

## Non-Changes
기존 `Composition.lua`, 확정 프리셋과 이전 텍스처를 기준으로 유지했다.

## Open Issues
게임에서 보여 줄 런타임 등록, 문장 위치, Onyx 맞댐과 PitBull4 ZIP은 Step 85 대상이다. Phase 32.1 원격 푸시는 네트워크 오류로 미수행이다.

## Decision Queue
정해진 위치·폭·반투명·외곽선에 따른다.

## Next
Step 85 통합과 빌드.
