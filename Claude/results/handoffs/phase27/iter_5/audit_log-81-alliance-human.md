# Step 81 review B — alliance, human (bada-b-auditor a026e364deb2725e4, ~21:00 +0900) — stored by master

alliance · 구조 PASS · 종족 인상 yes(승인한 방향 그대로) · 중대 0 · 중간 0 · 경미 1
- 검수 중 파일 변화 없음(4519 파일 SHA-256 시작·끝 같음).
- hud_parts --check problems=0 · parts.py 18/18 · run.py 8/8 · status_strip_check alliance: 세 부품 alpha_min=255, 명암비 최소 FHD deck_cap_right 5.63 / UHD deck_fill 6.18, 합성 255, RESULT PASS · 승인 3종·코드·문장·장식 목록 diff 0 / PASS.
- `git diff --stat 2ed5e5f5 -- …/Themes/alliance` 0줄 · ornaments.json alliance 항목 = 2ed5e5f5 · alliance_redraw_verify checks=638 passed=638 · 고정 알파 차이 0(리벳 = 투명 빈 부품, 명세 예외) · 보호 구역 겹침 0 · 몸통 투명 0.983/0.972/0.973 · 채팅 RGBA(11,20,34,92) · 맞댐 60/60·72/72·104/104 · 이음 통과.
- 승인 방향 대조: 은빛 어깨·잎 세 장·가는 금선·은빛 불투명 상태띠·채팅 #0B1422 α92·리벳 없음(R44) 모두 있음.
- 경미 1: UHD 코너·칸막이 1:1 견본은 2ed5e5f5 보관 견본에서 잘라낸 것(`alliance_redraw.py:16-29` 해시만 확인) — 판정 영향 없음.

human · 구조 PASS · 종족 인상 yes · 중대 0 · 중간 2 · 경미 2
- 구조: 위와 같은 실행 결과 · status_strip_check human 255 / 명암비 5.85–5.97 / 합성 255 / PASS · human_redraw_verify checks=734 passed=734 · 고정 알파 0 · 보호 구역 0 · 몸통 투명 0.968/0.933/0.927 · 채팅 RGBA(16,26,42,92) #101A2A · 맞댐 51/51·61/61·89/89.
- 종족 인상: 흰 석회암·남청 천·금 테·성가퀴·아치 창·돌 줄눈·깃발·계단식 성벽·칸막이·끝 마감·상태띠 있음 · 망루 원통 weak. 종합 yes(스톰윈드 인상) · 깃발에 사자 문양 없음.
- M1 그림체가 장난감 성 같음 — UHD 망루 x 330–440, y 1660–1800 · 계단 성벽 x 0–330 · 면이 거의 단색, 깊은 그늘·닳은 흔적 없음, 둥근 성가퀴 — 승인 오크·데빌과 그림체가 다름 (검수자 의견).
- M2 반쪽 원통 망루가 평평한 상자로 보임 — 좌우 둥근 그늘 없음, 줄눈 휨 1–3px.
- 경미: 돌 기둥 위 금빛 리벳(#BDA767) 재질 어색(UHD x 1901–1917, y 1836·2120) · 맨 왼쪽 성벽 끝 그늘 조각(x 0–20).
- 지도 밖: 장식 층 그리는 제품 코드 없음(Claude 몫) · 커밋 때 human 파일만 골라 담기.
