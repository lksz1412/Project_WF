# Step 76 — Codex 테마 가지 인수

Phase 27 · 2026-11-26 19:20–19:45 +0900 · 요청 R252

## 재독
- Step 76 착수 전 Phase 27 세부 계획서 Step 76 행 재독(19:22).

## 수행
- Codex 가지 `codex/hud-redraw-20261126` 9313a13a 를 작업 가지에 합침(머지 커밋 893b1999 · 충돌 없음, `git merge-tree` 사전 확인).
- 작업 A(bada-a2-coder, 발주문 `handoffs/phase27/brief-76.md`): `References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` 새로(제품 실제 상태 · 윗변 12/16/24 유지 · 0px 미검증 · Codex 코드 변경 목록 · 경미 6) · `phase27-game-check.md` §19 · Codex `Composition.lua` 변경 정독 — 결함 없음, 코드 변경 없음. 기록 `iter_5/work_log-76.md`.
- 검수 B(bada-a3-reviewer, `brief-76-review.md`): 중대 0 · 중간 1 · 경미 4 — 보고 원문 `iter_5/audit_log-76.md`. 중간 1 = 인용 표기(19절 (c)/(d)) → master 가 단어 치환으로 고침(처리표 「Step 76」).

## 영향 지도
| 곳 | 유형 | 찾은 법 | 영향 | 이유 |
|---|---|---|---|---|
| CLAUDE_REVIEW.md:51, :71 | 같은 인용 | 검수 B + grep `19절` | 함께 고침 | 없는 기호를 가리킴 |
| phase27-game-check.md §19 :179, :180 | 가리켜지는 곳 | 정독 | 확인만 | 항목 이름이 그대로 있음 |
| work_log-76.md:82 | 기록 | grep | 영향 없음(기록) | 당시 기록 |

## 게이트
- 작업 A 기록: parts.py 17/17 · run.py 8/8 · hud_parts --check problems=0 · luacheck checked=7 failed=0 · build dry-run 부분(이 PC 에 upstream 추출본 없음 — 우회 계획 folders=30 files=3460, 패치 확인 실패 5건 = WeakAuras 원본 미추출).
- 서브 비용: A 304,636 토큰 · 48회 · 7분 49초 / B 299,703 토큰 · 35회 · 6분 48초.

## 결정 대기
- 전체 패치 확인에 upstream 추출 필요(extract.py) · Masque 가 나중에 만든 Normal 영역 감시 누락 가능(게임 §19 둘레 틀로 확인) · Codex index 3개는 Codex 기록 그대로 · 경미 4(검수 B).
