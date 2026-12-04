# Step 97 — 남색 고리 되돌림

Phase34.2 · 기록 2026-12-04T12:44:20+09:00. 기존 승인 작업의 마지막 검수13:0x를 누적 Step97/R52로 편입했다. 시작 예상15–25분, baseline 2026-12-04T12:14:53+09:00 이후 29.5분이다. 준비 읽기까지 포함한 전체 대화 시간의 측정값은 아니다.

## 수행

추가 남색 고리16,052화소(FHD2796/QHD4256/UHD9000)를 고정 HEAD의 투명 RGBA로 복원했다. References 설정에 backingInset aux0를 추가하고 고리 보호 예외를 제거했다. 전체 aux BACKGROUND0 배치·원본 타일RGBA·안쪽 바탕 검사를 강화하고 출하 파일로 견본을 재합성했다. [작업·명령 기록](../../faction-redraw/alliance/records/r347-130x/work_log.md)과 [수치·해시](../../faction-redraw/alliance/records/r347-130x/measurements.json)가 원본이다.

## 근거·판단

지정 외부 brief438–446만 직접 읽었다. 시작 master-plan1–290·Phase세부계획1–133·요청대장1–70(잘린R4–20 재독 보완), Step96·직전 Result/Ledger 전문을 확인하고 기존 승인 후속으로 편입했다. master는 기준 verifier1–325와 현재345행 전후diff 전체, Composition1–864, shipped_ornament_samples1–290, ornament_page_checks1–138, native_redraw1–462, preview_devil_gameplay1–149, native_redraw_verify1–735(누락398–441 보완), A work_log1–86·repair1–56·finalize1–39 및 B 반환3개 원문을 직접 대조했다. JSON의 presets/checks/input/output/comparisons/scope keys와 실물을 비교했고 원배율 비교3장·baseline UHD 그림을 직접 열었다. A/B의 다른 파일·창별 범위는 각 work_log와 audit_round1/2/3에 있다.

| 곳 | 영향도 | 이유·전 행 위치 |
|---|---|---|
| raised_step3·verifier·theme-extensions | 함께 고침 | 고리 복원·보호예외 제거·전체 aux 계약. 전 행=A work_log 수정 전 영향 지도 |
| 소비 견본·metadata·checks | 함께 고침 | 실제 출하 파일·Lua Apply 소비 결과 |
| HEAD·원본 master·geometry·manifest·Lua·합성/공용 검사·입력 생산자 | 확인만 | 좌표·층·alpha·금속·금선 및 양방향 호출 계약 보존 |
| preview_devil_gameplay | 확인만 | B의 지도 밖 연결. master/B 전문 확인·같은 WALL/hash/fit 소비 |
| 다른테마·troll·금지 파일·과거 기록 | 영향 없음·보존 | 시작 해시 최종 대조 |

원래 nonzero인 aux 밖 기존 경계89/131/739개는 보존했다. master/A 각각 전체 배열 대조에서 aux교집합0을 확인했다. 그 경계만 고정 HEAD nonzero·nongold·aux밖·canonical navyRGB/255로 검사하며 투명 영역·보호aux 예외는 없다. 기존 바탕alpha241에는 배경이14/255 기여한다. 구멍0을 완전 불투명으로 보고하지 않는다.

## 변경·생성 파일

기존 기능 산출17개=raised_step3·verifier1·theme-extensions1·소비PNG10·sample-sources1·checks1. master는 현재 계획2개·요청대장 R52 및 이번 기록·검수·Result/JSON·Ledger만 추가/갱신했다. 정확한17경로·해시는 measurements.output_sha256이다. 기존 결과는 보존했다. 시작 사본139개·baseline6381개는 work/alliance-r347-130x/before·baseline.json이며 최종 보호 판정은 [scope](../../faction-redraw/alliance/records/r347-130x/scope.json)다.

## 게이트

- 복원 mask 밖·금RGBA·기존 fringeRGBA 변화0, HEAD alpha0 영역 전체 숨은RGBA 차이0.
- 실제607/607 PASS·failed0·actual_Lua_Apply=True. 기존604 ID/순서 유지+내부 바탕3검사 추가. 실제 명령·rc·판정 줄=A work_log51–64. 전체 verifier1회만 실행했다. 초기 읽기 전용 probe의 StopIteration은 registry 누락으로 정정했으며 제품 변화 없었다.
- aux 전체 좌표 FHD[260,748,658,796), QHD[474,1056,936,1112), UHD[760,1636,1414,1716). native tile2/2/3개·BACKGROUND0·내부RGBA차이0. 원래 aux·모든page/full_button raw 보호겹침0, 보호 row override 없음.
- 안쪽 opening15920/19866/39240개는 모두alpha241. 완전투명구멍0·원게임 배경RGB 그대로인 화소0. 바깥 partial/uncovered 누출0이며 UHD[760,1696,1414,1716) 전체도0.
- 독립 B: 제품②1회(적대 항목 포함)·코드③ 연계/뜻/적대3라운드 각각 중대0·중간0·경미0. [Round1](handoffs/r347-130x/audit_round1.md)·[Round2](handoffs/r347-130x/audit_round2.md)·[Round3](handoffs/r347-130x/audit_round3.md). 재작업 없음. master가 인용 source·실물·실행 기록을 대조했다.
- master 입력90·출력17·비교6 해시 mismatch0. 변경 source git diff --check rc0. 최종 baseline6381개 중 허용 기존20개(A17+master3)만 변경, 나머지6361개 동일. 허용 밖 새 경로0·기존 파일 변화0·HEAD/index 유지.
- 기록 최종 검사에서 Path.with_suffix가 점을 포함한 이름을 줄여 PHASE_34.md/json 초안2개를 만든 것을 발견했다. 새 초안만 백업 후 정확한 PHASE_34.2_R347_130x_RESULT.md/json으로 이동해 정정했다. 기존 파일·제품 영향0, 최종 경로 검사 통과. 백업=work/alliance-r347-130x/result-name-backup.
- 실제 게임 관측·runtime model/effort/usage/input/cache/output/reasoning 미관측/미검증. 커밋·스테이징·푸시 없음.

## 다음

이번 지정 수정 완료. 전체 Phase·다른테마·실게임 확인 완료를 뜻하지 않는다. 결정 대기 없음. 후속 누적98.
