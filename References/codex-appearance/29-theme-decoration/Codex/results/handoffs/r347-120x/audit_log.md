중대 0 · 중간 0 · 경미 0

지정 범위의 제품·견본 검수 1회와 검사기 코드의 연계·뜻·적대 3라운드를 완료했다. 실제 diff는 발주된 제품 ②·코드 ③과 맞는다. 파일 생성·수정·삭제와 전체 시험 재실행은 하지 않았다.

- 실행 증거: `checks-02.log:1–15`의 `checks=604 passed=604 failed=0`, `RESULT PASS`를 JSON의 실제 604개 판정과 대조했다. 기록된 입력 SHA-256(파일 해시) 89개와 최종 산출물 해시 60개가 현재 실물과 모두 일치한다.
- 금선·알파: 27장 모두 HEAD 금선 RGBA 일치, 추가 금 core 0, 허용 고리 밖 알파·빈 영역 보존 판정이 남아 있다. 제작기의 `old_mask`와 검사기의 `head_reference`도 같은 기준이다. 아래 모서리 혹·솟은 단 금선 끊김은 지정 견본에서 재발견하지 못했다.
- 재질·밝기: 마스터와 사본은 바이트까지 같다. 작은 칸 지정 crop의 비금속 제외 밝기를 직접 계산하면 109.9041이며, 솟은 단은 FHD 112.2059 / QHD 113.9636 / UHD 106.7380이다. 모든 페이지의 기준 RGB 평균 오차 최대값은 5.9629로 ±8 안이다.
- 남색 고리: 기존 `protected-aux`를 없애거나 무조건 통과시키지 않았다. 검사기 105행은 `"navy_exact and aux_exact and outside==0 and not any(counts.values())"`를 요구한다. 실제 backing 내부 보존·고리 밖 침범·다른 ornament 겹침 검사와 `all-pages-protected`가 함께 남아 있다. 세 해상도 견본에서 주황 틈을 재발견하지 못했다.
- 기존 이음: 어깨 차이 최대 5.0696으로 ±6 안이며, 512 끝점 오차 0과 실제 corner seam 검사가 유지됐다. UHD TL 한 열 제거 검사도 인접 열 RGB 일치를 확인한다.

UHD 윗변 보정은 원천 무수정으로 판정하지 않았다. 실행기 `repair.py:100–104`의 열별 공통 RGB 보정과 실제 금속 9,952화소를 대조한 결과 불일치 0이었다. 평균 변화는 `[0.020096, 0.020197, 0.044313]`, 세로 bevel gradient 상관은 0.99999705, gradient 변화의 제곱평균제곱근은 0.0683이다. 최종 32px 평활 반진폭은 0.4813이다. 119개 채널값이 0으로 잘렸으므로 **완전 무손실이라는 표현은 부정확하다**. 내 판단으로는 마지막 429행의 주기 명암 제거에 한정된 보정이며, 새 무늬·노이즈·공간 변형의 근거는 발견하지 못했다. 1,580개 후보 탐색도 전체 원천 선택의 불가능성을 증명한 것으로 확대하지 않았다.

3라운드의 반증 범위는 다음과 같다.

1. **연계:** `additional_checks → verify_alliance → audit/scene/verify_pewter`, `Checks.add`, Lua `Apply`, 출하 TGA에서 견본으로 이어지는 흐름을 대조했다. 저장 견본 일치 검사와 crop 검사도 실제 기록에 존재한다.
2. **뜻:** 원문 407–430행과 기준 마스터·HEAD·새 측정값을 대조했다. 폐기된 145/neutral/shoulder donor 기준을 제거한 이유와 새 평균·흰 행·고리 기준이 요청과 맞는다.
3. **적대:** 고리 예외의 금선 밖 확장, backing 내부 침범, 다른 ornament 침범, 금선·알파 검사 누락, 저장 견본의 자기보고 통과를 반증하려 했다. 현재 산출물에서 반례를 확보하지 못했다.

지도 밖 연결은 `repair.py:15`의 `work/alliance-r347/worker/build_candidate.py`였다. master가 입력에 추가한 뒤 전문을 읽고 `old_mask`, `lookup`, `CORNERS`를 대조했다. 추가 결함은 없다.

읽은 범위와 창별 커버:

- 제공 AGENTS 전체, `D:/Projects/AGENTS.md:1–80`.
- 지정 검수 스킬 `1–95`, `96–138`; 검수 정책 `1–30`, `31–80`, `81–139`; 창 규율 `1–39`; 전문 정독 정책 `1–57`.
- 원 요청 `appearance-30-review-round1.md:407–430`.
- `alliance_redraw_verify.py:1–310`; 변경 전 파일은 AST 실차 판정과 unified diff로 비교.
- `shipped_ornament_samples.py:1–290`.
- `native_redraw_verify.py:1–250`, `251–500`, `501–735`.
- `ornament_page_checks.py:1–138`.
- `alliance_band.py:1–275`, `276–538`.
- `Composition.lua:1–425`, `426–853`.
- `repair.py:1–140`, `install.py:1–30`, `finalize.py:1–59`.
- 추가 연계 `build_candidate.py:1–245`, `246–478`.
- 작업 기록은 지정한 `47–61`, `71–77`만 읽음.
- JSON은 지정 source mean/SHA, 페이지·고리·보정값, 실행 판정·해시, scope gate 필드를 직접 확인했다. 각 창에서 신규 결함은 발견하지 못했다.

시각 검수는 출하 TGA 27장 전체 배열의 메모리 표시, 세 해상도의 gameplay·raised-step·좌우 corner·under-sword·opening corner 견본 18장, 마스터와 비교판 2장을 포함한다. 보호파일 2,255개 변경 0·허용 밖 변경 0·HEAD/index 유지 결과는 master의 `scope.json` 기록을 확인했으며 재실행하지 않았다.

실제 게임 관측은 미검증이다. 토큰 usage는 제공되지 않아 미관측으로 남긴다.
