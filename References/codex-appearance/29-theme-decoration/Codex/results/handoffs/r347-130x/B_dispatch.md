# 독립 검수 B 발주

`bada-a3-reviewer` · `/root/alliance_130x_review` · 읽기 전용. 파일 수정·쓰기·commit·stage·push·추가 sub 금지. 제품②/P4/연계1회(적대 항목 포함)와 검사기·대응설정 코드③/P3/연계·뜻·적대3라운드. 첫 발주는 Round1 연계만이며 같은 B를 재개해2·3을 순차 수행한다. 반증 중심, 빈 통과 금지, 파일:줄·원문 인용·실제 영향·등급 제안·읽은 범위·지도 밖 연결 보고.

원문은 외부 brief438–446행 및 사용자 현재 요청이다. 전체 발주 범위·영향 지도는 이 폴더 dispatch.md와 같으며 A의 work_log 전부·이전 보고·계획 문건은 검수 입력에서 뺀다. 작업 기록은 work_log의 실행 출력51–64행만 받는다. 이미 통과한 verifier607개는 반복하지 않고 기록/입출력 해시로 판정한다. 기록 누락·실제 산출 불일치일 때만 필요한 검사를 수행한다. 새 변이 시험 금지.

## 입력 파일

- alliance_redraw_verify.py 전체345행과 시작 사본, theme-extensions.json과 시작 사본.
- 실제 raised_step3장과 시작 사본·고정 HEAD, 이번 measurements 데이터·비교PNG6개·실제 소비 PNG10개·sample-sources/checks.
- 연계 전문: shipped_ornament_samples290·native_redraw_verify735·ornament_page_checks138·native_redraw462·alliance_band538·Composition864·hud_parts286·composition/parts948·final_runtime218. 큰 파일은 약500행 창으로 순차 읽는다.
- geometry/ornaments/OrnamentsData의 해당 데이터·canonical master의 hash/좌표. JSON 등 데이터는 필요한 key/값을 추출한다.
- scratch repair56·finalize39행은 재현·입출력 대조용. 원천 generator를 재실행하지 않는다.

## 판정 고정

HEAD alpha0 추가 고리만 복원하며 aux 밖 원래 nonzero R347 경계89/131/739개는 보존한다. 이를 무근거로 되돌리지 않는다. 고리 보호 예외는 제거하며 기존 geometry·page·full_button raw 검사는 그대로다. 바탕alpha241은 기존 파일이며 구멍0과 배경의14/255 기여를 구별한다. 누출은 별도 측정이고 실측0이다. 사용자 금지 파일·다른테마·troll·이전 기록 보존, 실게임 미관측. 모델·effort·usage 원시값이 없으면 미관측으로 적는다.

필수 원본 읽기는 설치 skills의 full_file_read_required, review-chunking와 chunked_review/review_chunk_discipline, change_impact_analysis 전문이다. 작업 중 정리 삭제·파괴 명령 금지. 허위 attribution 금지. 결함은 master가 원문 대조 후 같은 A에 묶어 반환하며 같은 B가 재확인한다.

## Round2 재개 발주

관점은 코드 뜻·의도 하나다. 첫 커버를 유지하며 바뀐 단위와 연계부를 필요한 만큼 다시 읽고 실제 사양·경계 보존·계층·alpha 의미·누출 진단을 대조한다. 제품②·코드연계 및 통과한 verifier는 반복하지 않는다. 지도 밖 연결 preview_devil_gameplay.py를 확인만 입력으로 추가하고 전문 첫 커버한다. master가 native_redraw1–462와 preview 전문을 확인했으며 WALL=(160,22,1590,226)과 CAPTURE_HASH, 같은 합성 crop/fit 계약을 대조했다. 새 source 변경·앞단 재시험·범위 확대 없음. Round3은 별도 재개한다.

## Round3 재개 발주

같은 B가 코드 적대 관점 하나로 종료 검수한다. 빈 opening, aux 누락·중복·원점/UV, 숨은 보호예외, fringe의 금/aux/alpha0 침범, alpha241 해석, 누출/focus 경계와 금속 보존을 반증한다. 기존 전독을 바탕으로 다른 경계 창으로 재독하며 이미 통과한 verifier·제품 검수·앞 두 관점은 반복하지 않는다. 새 입력·변이 시험·파일 쓰기·추가 sub 없음. 중대·중간 발견이 있으면 전체 보고 뒤 같은 A가 묶어 고치고 같은 B가 재확인한다.
