# Step 81 review B — horde (bada-b-auditor a026e364deb2725e4, ~20:55 +0900) — stored by master

horde · 구조 PASS · 종족 인상 borderline · 중대 0 · 중간 4 · 경미 3

## 구조 (재실행, cwd rf27, read only)
- hud_parts --check → `part files=660 problems=0 shipped table compared=True`
- parts.py → `cases=18 passed=18 failed=0` · run.py → `cases=8 passed=8 failed=0`
- status_strip_check.py horde → 9줄 PASS, 대비 FHD 11.66 · UHD 11.83/11.89, 합성 상태띠 alpha_min=255 세 해상도, `RESULT PASS`
- 승인 테마 diff(d4bcae92 devil · aca43980 orc · 2c1e73df tauren) 비어 있음 · 382a0d8d 대비 코드·시험·도구·geometry 비어 있음 · 문장 diff 비어 있음 · `ornaments approved entries PASS`
- horde_redraw_verify.py → `checks=734 passed=734 failed=0` · 고정 알파 차이 0 · 보호 구역 겹침 0 · 위 띠 몸통 투명 0.983/0.964/0.957 · 채팅 RGBA(26,15,11,92) · 맞댐 56/56 · 67/67 · 97/97 · 이음 통과

## 종족 인상 (명세 §3-2 호드 행)
| 항목 | 판정 | 본 것 |
|---|---|---|
| 재질·색(그을린 단조 철 #2A2522) | weak | 판·테두리 밝은 중간 회갈색, 매끈 — 불투명 픽셀 중앙값 surround_edge_top·deck_fill (80,69,58), deck_joint (80,68,62); 데빌 (46,45,43)·(52,49,47), 오크 (69,53,46)·(50,43,41) — 기준색의 약 두 배 밝음 |
| 삼각 가시 | weak | UHD 높이 15–20px 매끈한 원뿔(테두리 104px 대비) — 장식 징처럼 읽힘 (`endL.png`) |
| 가죽끈 X 묶음 | weak | 고른 굵기·가운데 하이라이트의 둥근 관(케이블) 꼴, 판 가장자리를 감지 않음 (`strap.png`) |
| 두 갈래 붉은 천 | weak | 평평한 붉은 불꽃 모양 하나 (UHD x 0–110, y 1796–1816) |
| 코너 판 | present | 단면 높고 끝으로 낮아짐 · 둘째 판 띠 보임 · 두께·닳은 모서리 약함 |
| 칸막이 | present | 다 있음 · 기둥이 밝은 회색 (81,75,70) |
| 끝 마감(아래로 접힌 철판) | missing | 접힌 면 없음 · 2–3px 선으로 가늘어져 끝남 |
| 상태띠 | present / 가죽 줄 weak | 가죽 줄 1px (`horde_redraw.py:83`) |
| 채팅 바탕 | present | RGBA(26,15,11,92) |

종합 borderline — 문장을 가리면 회색 금속 UI에 붉은 끈. 재질 품질이 승인 데빌·오크보다 눈에 띄게 낮음.

## 중간
- M1 재질·색이 흑철이 아니라 밝고 매끈한 회색 (위 실측) · index.md:53 「겹친 흑철 두 장」 은 과장.
- M2 가죽끈 X 가 둥근 관·케이블처럼 보임 (UHD 300–440, 1706–1816 및 대칭).
- M3 끝 마감의 아래로 접힌 철판 없음 (UHD x 0–60, y 1790–1820, 오른쪽 대칭).
- M4 FHD 에서 표지가 거의 안 읽힘 (`fhd-gameplay-sample.png` 0–55, 770–860 · band_cap_left fhd 48px 에서 세로로 잘림).

## 경미
1. 상태띠 가죽 줄 1px. 2. 칸막이 윗머리 장식 볼트와 코드 리벳 겹침 (FHD x 431–445, y 856–880). 3. FHD band_cap_left 가시 윤곽 계단 현상.

## 지도 밖 · Decision Queue
- 제품 Lua 에 장식 층을 그리는 코드 없음(`Appearance.lua:20-21` 옛 칸뿐) — 지금 설치하면 코너 판·가시·끈·천이 안 보임 (명세상 Claude 몫).
- 커밋 범위: rf27 에 호드와 무관한 변경(tauren-pilot/work_log.md, `.tmp-theme-checks-*`, proposal-join PNG, 진행 중 테마, 공유 ornaments.json).
