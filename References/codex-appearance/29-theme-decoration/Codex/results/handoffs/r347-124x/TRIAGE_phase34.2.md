# Phase 34.2 · Step96 검수 처리표

## 이미 정한 것

- 사용자 지정866개 alpha0 화소만 canonical 남색·255로 채운다. 금선·금속·다른 alpha는 유지한다.
- 공용 aux는 원래 geometry 범위를 사용한다. 남색 고리만 RGB·alpha·backing 보존 조건으로 예외, raw count와 다른 보호 항목은 유지한다.
- 실제 stance hit 영역의 조건부 겹침과 visible texture·실게임 미검증을 구별한다. 실제 요소 겹침0은 사용자 요구가 아니며 최초 master 가정을 제거했다.
- 코드·다른 테마·과거 결과 수정이나 commit/stage/push로 범위를 넓히지 않는다.

## 검증 1 · 진행 중

| # | 라운드 | 결함(보고 원문 파일:줄 인용) | master 확인 | 판정 · 고칠 방향(원본 자리) | 근거 |
|---|---|---|---|---|---|

작업 A의 실제 verifier604/604 통과 후 독립 B에게 코드③ 연계→뜻→적대3라운드와 제품②1회 검수를 순차 발주했다. 검수에서 아직 발견을 반환하지 않았다. 미관측 usage를0으로 세지 않는다.

## 검증1 완료 · 2026-12-04T12:01:12+09:00

제품②1회·코드③3라운드 모두 중대0·중간0·경미0. 원문은 audit_round1/2/3.md다. master가 변경 branch·실제 출력·PNG를 대조했다. 제품/검사 코드에 추가 수정은 없었다.

| # | 라운드 | 관찰 | master 확인 | 판정 | 근거 |
|---|---|---|---|---|---|
|1|Round1|중간 scope에 이후 최종 생성된 checks가 빠짐|실제 hash 차이 확인|master 최종 scope 갱신으로 해소|최신 scope changed에 checks 포함, 허용밖0|
|2|Round1|지도 밖 complete_layer/art 소비|추가 source 입력으로 같은 B가 대조|인자·반환·합성 순서 일치, 수정 없음|native_redraw360–367·shipped97–121|

사용자 결정 대기 없음. 실제 게임·visible aux texture 겹침 미검증. 실제 usage 미관측. 소스 검토와 이미 실행한 출력 대조만 했으며 기존 검사를 반복하지 않았다.
