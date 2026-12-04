중대 0 · 중간 0 · 경미 0

Round3 적대 검수 완료. 현재 입력·생성 경로·산출물에서 예외가 침범이나 불일치를 숨기는 반례를 발견하지 못했다.

- **다른 페이지·버튼 침범 은폐:** `alliance_redraw_verify.py:115–120`의 `"if name!=step['file'] or label!='aux'"`는 raised-step의 aux 항목만 제외한다. `"and not any(any(hits.values()) for hits in other_hits.values())"`는 그 페이지의 full_button과 다른 페이지의 모든 보호 구역을 유지한다. `ornament_page_checks.py:106`은 `"full_button"` 사각형을 zones에 넣는다.
- **원시 사전·개수 누락:** `alliance_redraw_verify.py:112–118`은 `"page_hits=row['observed']['pages']"`, `"raw=page_hits[step['file']]['aux']"` 및 manifest/runtime 개수를 직접 읽는다. 현재 생성 경로에서 필수 key가 없으면 예외가 발생하며, 값 누락을 빈 기본값으로 통과시키지 않는다. `native_redraw_verify.py:696–697`은 앞단 측정 실패도 `"passed=False"` 행으로 남긴다. callback 예외는 성공 보고로 바뀌지 않는다. 기존 실패 로그의 KeyError도 이 경로와 맞는다.
- **고리·금선·빈 backing 변화 누락:** `alliance_redraw_verify.py:89–90`의 `"np.array_equal(pixels[ring,:3],navy[ring])"`와 `"np.all(pixels[ring,3]==255)"`, `"aux_exact=np.array_equal(pixels[aux],before[aux])"`가 각각 RGB·alpha·backing RGBA를 확인한다. `:138–148`의 금선·alpha·padding 검사도 별도로 남아 있다. aux 고리 예외가 이 검사들을 대체하지 않는다.
- **샘플·기록 불일치:** `alliance_redraw_verify.py:219` 원문 `"same=np.array_equal(np.asarray(saved.convert('RGB')),np.asarray(sample))"`는 저장 견본을 실제 shipped TGA 재합성과 비교한다. Round1에서 확인한 입력 해시 89개·출력 해시 21개, 현재 checks와 실행 JSON의 바이트 일치 근거에도 미해소 불일치가 없다.
- **866화소 밖 확대·기존 변경 유실:** 앞서 읽은 `repair.py:36`, `:44–58`의 baseline 해시 확인, alpha 0 mask, 변경 mask 일치, mask 밖·금선·backing 보존 단언을 대조했다. 기존 실행 출력은 400/464/2화소와 보존 차이 0이다. 현재 파일 해시와 생성 사본 대조도 그 출력에 연결돼 있다.

이번 재독 범위는 `alliance_redraw_verify.py:78–149,210–221`, `ornament_page_checks.py:103–126`, `native_redraw_verify.py:49–55,691–731`이다. repair/finalize와 미변경 연결부는 같은 세션의 앞선 정독 및 기록된 기계 대조를 사용했다. 새 검사·생성·변이 시험은 실행하지 않았다.

이미 수행된 실행 게이트 근거는 `verify-fixed.log:14–15`의 `"checks=604 passed=604 failed=0 actual_Lua_Apply=True game_observed=False"` 및 `"RESULT PASS"`다. 실제 게임 관측과 모델 runtime/usage는 미관측이다.

**최종 상태: 코드 3라운드 및 제품② 국소 검수 완료, 미해소 중대 0·중간 0·경미 0.** 파일 쓰기·삭제·커밋 없이 대기한다.
