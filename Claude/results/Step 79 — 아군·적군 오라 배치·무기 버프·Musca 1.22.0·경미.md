# Step 79 — 아군·적군 오라 배치·무기 버프·Musca 1.22.0·경미

Phase 27 · 2026-11-27 02:45–04:40 +0900 · 요청 R258–R260

## 재독 · 복구 읽기
- 02:40 컴팩션 복구 지침 주입 → 규칙 파일 재독: 헌법(세션 시스템 프롬프트 판) · `feedback_communication_style.md` 1–88 · `feedback_flow_interruption.md` 1–65 · 스킬 plan-execution·multi-session-orchestration 다시 부름 · 6-check ① 세션 기록 사용자 메시지 대조(경계 0, 빠진 메시지 = 「남은 지시사항 정리」 → R257 로 기록). 세부 계획서 Step 79 행 작성 후 착수.

## 수행
- master: Musca Auras 1.22.0 내려받음(CurseForge file 9817695, 8,158,079 B, SHA256 9800f624…, 사용자 승인 R258 「신버전 따라가」) · SOURCE.txt 추가.
- 작업 A(a43427c3c098f28e3, 발주 `brief-79.md` + 덧붙임 R259·R260): 내가 건 버프 크게 · 무기 강화 버프(C_Item.GetWeaponEnchantInfo, 전투 중 일반 아이콘 + 버프 묶음 한 줄 위) · Musca 1.22.0 교체 · 아군/적군 배치(아군 = 버프 바로 위·내 것 큼·디버프 전부 큼 / 적 = 디버프 바로 위·내 것 큼·버프 전부 큼 · 바깥 묶음은 실제 줄 수 바로 위 · 전투 중 바깥 묶음은 안쪽 묶음에 걸어 둠) · 경미 사항(Step 72·73·76·78) · 점검표 §20 · revision 11.
- 검수 B(a2416c4f78dd10923, `brief-79-review.md`, 코드 ③): 중간 1(주시 대상 크기) · 경미 2 → master 결정(주시 = R182 소환수 크기 유지, 순서만) → 고침 1–3차 → 재검수 3회, 마지막 중대·중간·경미 0. 보고 `iter_5/audit_log-79.md` · 처리표 「Step 79」.

## 영향 지도 요약 (전 행 = `iter_5/work_log-79.md` 각 절)
| 곳 | 영향 |
|---|---|
| PitBull4 Aura Layout/Update/Forever · patch | 고침 |
| Presets fhd/qhd/uhd/V2 · Registry · WeakAuras* · manifest | 고침 |
| Composition.lua(fileID) | 고침 |
| 시험 layoutv2·pitbull4runtime·composition·core | 고침 |
| 점검표·feature-map·설치안내·CLAUDE_REVIEW·survey | 고침 |

## 게이트 (작업 A 기록)
luacheck 0 실패 · patch verify failures=0 · layoutv2 46 · pitbull4runtime 27/27 · pitbull4 6/6 · firststart 30 · core 110 · composition 17·8 · genregistry 최신 · build dry-run 30/3460 · 32/3404.

## 결정 대기
- 주시 대상에도 내 것 큼·전부 큼을 줄지(R182 vs R259) · 파티 프레임은 그대로 · 전투 중 배치·무기 아이콘은 게임 확인 전(§20) · 반응 판정은 UnitIsFriend.
