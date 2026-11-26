# Step 85 독립 검수 결과

검수 B `/root/runtime_b` · 코드 ③의 세 관점 · 중대 0, 중간 0, 경미 0. 실제 모델·토큰은 미관측. 검수 파일 수정 없음.

| 관점 | 실물 검증 |
|---|---|
| 연계 | Composition 58–68은 13×3 등록, parts.py 677–693은 실제 등록 Apply, 통그림 시험은 테스트에서만 등록 제거. Masque Normal 256–266의 공개 반환과 Composition 330–350 사용을 대조. 원본 Onyx TGA 128×128, 알파 [8,8,120,120). 지도 밖으로 Dominos ButtonThemer와 LAYOUT_LOADED를 읽고 충돌 연결을 발견하지 못함. |
| 뜻 | Composition 306–307의 우측·하단 수식 확인. 원배율 tile/clip, Onyx identity 좌표, fallback 조건 연결 확인. 최종 PNG 8개 육안 확인. Horde FHD 바탕 alpha92, 문장 alpha bbox (32,3,128,128). report 39행·36문장·네 변 0px 확인. |
| 적대 | 실제 Masque Skin_Normal을 이용해 객체 교체 반증. native→새 custom Onyx 예약1·paint1·FHD outer-left55, custom→다른 텍스처 예약1·누적 paint2·fallback outer-left52. 혼합·0배율·숨김·다른 좌표와 훅 144회 묶기 연결 확인. |

교차 대조: 작업 트리 Composition SHA `482de010868ee933f39ac3909d98a63d2a6b65d2e43be6a9ee7013314612c4b5`, ZIP `d7e9882c42116f4e24fd29d29e7e62224771353344297285f27c0c7251af406b`. CRC·660개 TGA 전수 해시·기준 배치 diff는 마스터 수행분이다.

직접 읽은 줄 범위는 Composition 1–597, parts.py 1–857, run.py 1–244, final_runtime.py 1–190, 최종 index 1–19, work_log 1–84, Masque Normal 1–266·Utility 1–229·Defaults 1–325·Onyx Skins 1–308, Appearance 1–192, toc 1–13, Crests 1–18, buttonThemer 1–111, Dominos.lua 1–985, hud_parts.py 1–269, 사용자 지시와 지정 검수·정독·흐름 정책이다. JSON은 39 runs와 패키지·소스 해시 키, PNG는 8개를 직접 확인했다. 실제 게임 경로 반환, native 좌표와 로그인 순서·필터링·가독성은 미검증이다.
