# Step 72 — 오라 순서·해제 테두리

Phase 27 · 코드 2026-11-26 18:35–18:44(이전 세션 A2) · 검수·수정 20:33–21:20(이 세션) · 요청 R245–R247

## 수행
- 이전 세션 작업 A: 대상 = 디버프 바로 위·버프 그 위, 내 캐릭터 = 버프 바로 위(그대로), 오른쪽 위 게임 버프 창 숨김(HideBlizzard `aura`), 해제 가능 디버프 테두리(`!H`, 종류별 색, `border`), layout revision 8→9, 점검표 §18 — 기록 `iter_4/work_log-60.md` 1356–1453 · 커밋 9769efeb.
- 이 세션 검수 B(a2416c4f78dd10923): 중대 1 — Forever 에서는 디버프가 게임 쪽 표시로 넘어가 해제 테두리 코드가 디버프를 못 봄(`audit_log-72.md`). master 원문 확인 `Update.lua:214-218`, `:869-885`, `Forever.lua:6`, `:244-275`.
- 작업 A(이 세션 a43427c3c098f28e3) 고침 1차: 전투 밖 읽을 수 있는 디버프로 테두리 + 전투 중 게임 쪽 고리. 재검수 1: 중간 1 — 고리를 전투 중에만 만들어 근거(ForeverUnitFrames `Dispel.lua:20-22`, `:174-175`)와 반대. 고침 2차: 고리는 전투 밖에서만 만들고 맞춤, 전투 중엔 `SetUnit`/`UpdateAllAuras` 만, 기본 필터면 전투 안팎 모두 게임 쪽 고리. 재검수 2: 중대·중간 0 · 경미 2.
- 기록: `iter_5/work_log-72fix.md`(1·2차) · 처리표 「Step 72」.

## 영향 지도 (요약 — 전 행은 work_log-72fix 각 차수)
| 곳 | 영향 |
|---|---|
| `PitBull4/Modules/Aura/Update.lua`·`Forever.lua`·`Highlight.lua` | 고침 |
| `patches/PitBull4.patch` | 다시 만듦 |
| `tests/pitbull4runtime/run.py` | 새 시험 |
| 점검표 §18 · `설치안내.md:66` · `feature-map.md:47` | 고침(전투 중은 게임 확인 전) |
| layoutv2·firststart·core 시험 | 확인만(통과) |

## 게이트
- pitbull4runtime 21/21 · pitbull4 6/6(upstream 읽기 전용 우회) · layoutv2 46 · luacheck 3/0 · patch verify failures=0 · build dry-run pitbull4 30/3460 · fuf 32/3404(작업 A 기록).
- 서브 비용: A 1·2차 합 ~511k 토큰(누적) · B 재검수 ~518k(누적).

## 결정 대기
- 전투 중 고리는 게임 미확인(점검표 §18) · 접속하자마자 전투면 그 전투엔 테두리 없음 · 전투 중 필터/강조 끄기는 전투 끝까지 고리 유지(경미) · 무기 강화 아이콘 표시 없음(이전 DQ1) · `border` 굵기 게임 미확인.
