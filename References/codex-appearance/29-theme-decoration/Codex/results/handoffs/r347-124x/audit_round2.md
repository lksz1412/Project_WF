중대 0 · 중간 0 · 경미 0

코드③/P3 Round2 뜻·사양 검수 완료. 요청의 확대·축소나 기록의 뜻 반전을 발견하지 못했다. Round3는 수행하지 않았다.

반증 시도와 근거:

- **866화소보다 넓게 고치는지:** `repair.py:44` 원문 `"mask = band & (before[:, :, 3] == 0) & ~gold"`는 지정 두 행의 기존 alpha 0만 선택한다. `:49–51`은 `"navy = source[75+(yy % 20), 450+(xx % 330)]"`와 `"after[mask, 3] = 255"`다. 측정값은 FHD 400/QHD 464/UHD 2이며, QHD 좌표도 사용자 brief `:434`의 x474–935/y1056 및 다음 행 2화소와 일치한다. `:53–58`의 단언과 앞 라운드에서 확인한 로그·해시는 금선·기존 불투명·backing·mask 밖 보존을 뒷받침한다.
- **고리 예외가 aux 전체 면제로 바뀌는지:** `alliance_redraw_verify.py:213` 원문 `"cfg_g=dict(g,desired_surround_outer=outer)"`에는 aux 대체가 없다. `:116`의 `"if name!=step['file'] or label!='aux'"`와 `:119–120`의 `"and navy_exact and aux_exact and outside==0 and raw==overlap"` 및 다른 겹침 0 조건은 남색 고리만 예외로 둔다. `:124`의 출력 사양 `"only exact canonical raised-step navy ring is exempt from aux overlap; raw counts retained"`는 실제 조건과 맞는다.
- **geometry·backing·실제 위젯을 혼동해 겹침 0으로 단정하는지:** `finalize.py:68`은 `"yes when a stance button exists with positive hit width and hit height"`로 조건부 겹침을 기록한다. `:70–72`는 실제 치수·stance 개수·겹침 화소를 `None`, 보이는 texture 겹침을 `"unmeasured; full widget/hit rectangles do not determine icon or texture alpha"`, 실게임 관측을 `False`로 둔다. backing 겹침 0과 fixture 버튼 36개의 겹침 0을 실제 aux 위젯 전체의 겹침 0으로 확대하지 않았다.
- **HEAD와 이번 작업 전 baseline을 섞는지:** `alliance_redraw_verify.py:20–21`은 고정 revision `fa8ee389e3ee41fd2ebcac1af9f49030ed9ab859`를 읽고, `repair.py:36–37`은 이번 작업 전 파일의 baseline 해시를 확인한다. 검사기의 `added_alpha` 2,796/4,256/9,000은 HEAD 대비 전체 고리 값이고, 이번 `changed_pixels` 400/464/2와 다른 기준이다. 두 값을 이번 수정량으로 혼동한 기록은 발견하지 못했다. 금속·금선·padding 검사의 기존 조건도 유지돼 있다.
- **금지 범위 확대:** 앞 라운드의 실제 파일 대조와 최신 scope를 근거로 삼았다. `unauthorized=[]`이며 코드·제품에 추가 변경은 없다. 지도 밖 연결로 추가된 `native_redraw.py`의 소비 계약에서도 이번 관점에 새 불일치는 없다.

이번 라운드 재독 범위:

- 사용자 brief `432–436`
- `alliance_redraw_verify.py` `15–39`, `42–149`, `184–221`
- `repair.py` `22–114`
- `finalize.py` `55–89`
- measurements의 세 preset `changed_pixels·rows·geometry_aux·backing·보존값`, checks의 `R347-raised-navy-ring.added_alpha`, 최신 scope의 `unauthorized`

나머지 미변경 구간은 Round1 전독 및 당시 확인한 검사 604개 식별자·순서, 입력/출력 해시 대조를 사용했다. 기존 검사·생성기·변이 시험은 실행하지 않았다. 실제 게임 runtime과 모델 runtime/usage는 미관측이다. 파일 쓰기·삭제·커밋 없음. Round3 발주 대기.
