# Phase 32.3 작업 A 기록

## Step 85 · 등록과 런타임 합성

기준은 `f2d94155`다. 작성자는 Codex A2 작업 담당이며 커밋·푸시는 master가 수행한다. 기존 프리셋과 게임 폴더는 비교 기준이다.

### 수정 전 영향 지도

| 대상 | 유형·찾는 방법 | 영향도 | 판단 |
|---|---|---|---|
| Composition.lua의 PARTS_SHIPPED, readPanels, GetPartsPlan, GetSurroundPlan, watchDominos | 같은 수치와 호출 체인 전문 정독, crest/0.65/gap/GetNormal 검색 | 함께 고침 | 실제 등록, 우측 하단 문장, Onyx 가시 경계를 사용하는 최소 경로 |
| parts.py, run.py | 생산 함수의 호출자·잠근 시험 전문 | 함께 고침 | 기존 fallback 시험을 빈 등록 모형에서 유지하고 실제 39조합 경로 추가 |
| hud_parts.py | 등록 표 소비자·형식 검사기 전문 | 확인만 | Lua 등록 결과와 디스크 완성 세트 일치 |
| 새 TGA 660개 및 geometry/catalogue JSON | 입력 생산자와 구조 자료 | 확인만 | 필수 16개와 crest, 기존 PNG 및 고정 좌표 유지 |
| Masque Normal·Onyx Skins·Base Frame.tga·Utility | Onyx 크기·알파·공개 API의 입력·호출 대상 | 확인만 | 익명 Normal 리전과 부모 scale, crop 전 수치로 경계 계산 |
| Appearance.lua와 Dominos callbacks | 합성 호출자·부품 이동 갱신 | 확인만 | 기존 Apply, 바 이동·숨김·로드 완료 흐름 |
| build.py·install.json·manifest.json | 패키지 파일 소비자 | 확인만 | 최종 PitBull4 ZIP 엔트리와 TGA 실물 비교 |
| 다른 작업 사본과 과거 기록 | 쌍둥이 사본·기록 | 영향 없음 | 현재 Codex 사본에서만 통합 |
| 최종 렌더 도구·index | 새 소비 결과 | 함께 작성 | 실제 등록 Lua 경로로 3해상도와 13종 이미지·판정 기록 |

### 원문 읽기

- 발주문과 사용자 AGENTS 서브 몫 전문.
- Composition.lua 1–262·263–518, parts.py 1–330·331–659(출력 잘린 401–479 재독), run.py 1–끝, hud_parts.py 1–269.
- Phase32.3 계획 1–14 및 요청 대장 R250–254, 기준 index 1–54, artwork/index 1–41.
- Masque/Core/Regions/Normal.lua 1–266, Masque_Onyx/Skins.lua 1–308, Masque/Core/Utility.lua 1–끝.
- geometry와 catalogue는 schema·counts·presets·Onyx alpha·source SHA·부품 path/hash 구조 확인.

### 실행

통합 뒤 명령과 판정 줄을 이어 적는다. 원 출력은 전용 새 scratch 경로에 둔다.

### 복구 읽기와 추가 영향 판정

컴팩션 뒤 발주문·사용자 AGENTS의 서브 적용 범위와 현재 계획 1–14, 이 로그 전문을 다시 확인했다. Composition.lua 1–592, parts.py 1–350·351–끝, run.py 1–끝, Normal.lua 1–266, Utility.lua 1–끝을 재독했다. 정책 원문은 전문 정독·영향 지도·소유 범위·주석·런타임·단위 루프·git 보호·흐름 보호를 다시 읽었다. 한 번의 합친 출력이 잘린 부분은 해당 원문을 개별 출력으로 재독했다.

| 추가 연결 | 영향도 | 판단 |
|---|---|---|
| watchDominos의 Normal 메서드 훅 → PaintSurround | 함께 고침 | master의 성능 지적에 따라 같은 프레임의 144회 훅을 C_Timer.After(0) 1회로 묶음 |
| parts.py STUBS·Normal 재스킨 시험 | 함께 고침 | 지연 예약을 실제 큐로 실행하고 36×4 훅에서 예약·paint 각1회 확인 |
| 기존 Dominos 바 메서드/OnShow/OnHide/Layout callback | 확인만 | 기존 즉시 위치 갱신 계약 유지 |
| run.py 옛 통그림 시험의 입력 | 함께 고침 | 등록을 테스트에서 명시적으로 제외해 통그림 경로 의도를 분리 |
| final_runtime.py·실제 TGA·Lua 배치 | 신규 | 생산 등록을 덮지 않고 실제 Apply 반환 배치로 최종 PNG·JSON 작성 |

Masque의 `Normal.lua` 62–95는 Update_Normal에서 Texture와 GetTexCoords(Coords)를 적용한다. `Utility.lua` 145–152의 기본 좌표는 `SetTexCoord(0,1,0,1)`이다. 리전 GetTexCoord의 반환은 네 꼭짓점의 8값(UL 0,0; LL 0,1; UR 1,0; LR 1,1)로 식별하며 잘린/회전한 좌표는 crop하지 않고 기존 프레임 경로를 유지한다. 이 관계는 시험 리전에서도 8값으로 모형화한다. 실제 게임 안에서 관측한 결과로 표현하지 않는다.

### 구현 결과와 단위별 판정

- 등록 단위: 명시한 13종 목록에서 각 해상도의 필수16종을 등록하고 Devil 외36조합에만 문장을 등록한다. GetPartsPlan → paintParts → paintPlacements의 실제 경로39조합을 실행했다. 옛 GetPlan 시험은 run.py와 parts.py의 시험 입력에서만 부품 등록을 제외한다.
- 문장 단위: readPanels의 key/right/bottom을 읽어 chat3의 `right-crestSize`, `bottom-crestSize`에 놓는다. 36조합의 좌표와 실제 문장 TGA 알파의 우·하단 접촉을 함께 확인했다.
- Onyx 단위: 공개 Masque:GetNormal로 얻은 익명 리전, 정규화한 파일 경로, identity8좌표를 식별한 뒤 crop을 반올림 전에 적용한다. 리전 scale이 없으면 동일 버튼 scale을 사용한다. 0배율은 리전 또는 root를 사용할 수 없는 것으로 판정해 안전 경로를 택한다. 프레임·버튼의 위치·크기를 설정하는 코드는 추가하지 않았다.
- 갱신 단위: 기존 Dominos 바의 Layout/SavePosition/OnHide/OnShow/로드 완료 즉시 갱신을 유지한다. Normal의 네 메서드 훅만 C_Timer.After(0)과 pending으로 한 번에 묶는다. 36×4=144회 훅의 예약1·그 전 paint0·다음 프레임 paint1, 이후 프레임 재예약을 실행했다.
- 혼합 경계: fallback 사각형에 먼저 gap2를 넣고 merge margin은 border만 쓴다. 모든 fallback인 경우 기존 `border+gap`과 그룹 기준이 수학적으로 같다. 세 해상도에서 fallback+Onyx의 바깥 테두리가 정확히 접촉하면1그룹, 1픽셀 떨어지면2그룹이었고 모든 링 조각과 Onyx 가시 사각형의 교집합0을 확인했다.
- 렌더 단위: 새 final_runtime.py에서 생산 등록·실제 Apply·실제 TGA를 쓴다. PNG8개를 만들었으며 대표13종·UHD 접점 확대를 직접 열어 확인했다. 원본 artwork198개·geometry·TGA660개는 재생성하지 않았다.

### 실행 명령과 판정 줄

작업 위치는 `_local_only/codex-hud-redraw-20261126`이다. 원 출력은 도구 실행 기록 및 새 scratch `_local_only/hud-runtime-ej3rsuul`에만 두며 아래에는 판정 줄을 남긴다. ZIP 별도 직접 확인 출력은 `zip-verification.log`다.

| 실제 실행 | 판정 |
|---|---|
| `python -X utf8 -I Collection/tools/hud_parts.py --check` | exit0, `part files=660 problems=0 shipped table compared=True` |
| `python -X utf8 -I Collection/tests/composition/parts.py` | exit0, `lupa=2.8 cases=17 passed=17 failed=0`; 마지막 0배율 guard 수정 뒤에도 같은 판정 |
| `python -X utf8 -I Collection/tests/composition/run.py` | exit0, `lupa=2.8 cases=8 passed=8 failed=0` |
| `python -X utf8 -I Collection/tests/layoutv2/run.py` | exit0; 세 해상도와 UHD3862의 실제 preset request/reload·native geometry, Quartz·Aura·Grid2·PitBull4 연계 PASS |
| `python -X utf8 -I Collection/tests/chatsetup/run.py` | exit0, `lupa=2.8 cases=47 passed=47 failed=0` |
| `python -X utf8 -I References/codex-appearance/28-devil-structure/tools/final_runtime.py` | exit0, `runtime combinations=39 crest corners=36 Onyx gap=0 overlap=0 art hashes=660 preset hashes=3`; `final PNGs=8 game_observed=False registration_overridden=False` |
| final_runtime.verify_sources + verify_zip를 최종 ZIP에 직접 호출 | exit0, `ZIP paths=660 hash mismatches=0 composition=identical preset mismatches=0`; Core preset4개 일치 |
| `git diff --name-only f2d94155 -- Collection` | 제품/시험의 수정 경로는 Composition.lua·parts.py·run.py 3개뿐 |
| `git diff --check` | exit0, diff 오류 없음; 부모 소유 문건의 기존 LF/CRLF 안내만 출력 |

### 빌드 환경과 귀속

A가 공식 `python -I Collection/tools/build.py --variant pitbull4 --out-dir <새 scratch>/build`를 실행했을 때 추출 캐시가 없어 먼저 실패했다. Claude 사본의 `../claude-phase27/Collection/upstream`에서 manifest가 가리키는 누락33개 원본 트리만 현재 ignored `Collection/upstream`의 새 경로로 복사했다. 기존 입력은 덮지 않았고 extract 도구로 manifest·제품을 다시 생성하지 않았다. 다음 시도에서 GNU diff가 PATH에 없어 실패, Git usr/bin을 PATH 앞에 더한 뒤에도 diff 자체의 --version이 rc3221225794(0xC0000142), stdout/stderr 공백으로 시작 실패했다. A는 verify를 생략하지 않았고 이 상태를 즉시 master에 보고했다.

master는 실제 권한 검토로 GNU diff3.12·patch2.7.6의 --version exit0을 확인하고 프로세스에서 `os.devnull='/dev/null'`로 GNU 도구의 null 입력을 맞춰 공식 build.py를 실행했다. master 보고의 최종 ZIP은 `_local_only/hud-pitbull4-verified/DevilForever-0.1.5.zip`, 91,644,087 bytes, 30 folders / 3460 files / 3463 entries, exit0이다. 최종 sha256은 `d7e9882c42116f4e24fd29d29e7e62224771353344297285f27c0c7251af406b`다. 이는 master가 실행한 빌드이며 A의 빌드 성공으로 기록하지 않는다. A는 전달된 ZIP 실물을 별도로 직접 읽어660개 엔트리 해시·현재 Composition·프리셋4개 일치를 확인했다. master는 이전 기준 `ff6d38d5` 대비 Core/PitBull4/Dominos diff0도 보고했다.

### 읽기 범위 보충과 제한

추가·복구 전문은 Composition.lua 1–597(전문 읽은 뒤 추가 변경은 해당 diff와 호출부 재확인), parts.py 1–857(1–350·351–끝 및 새 시험 diff), run.py 1–244, hud_parts.py1–269, Normal.lua1–266, Utility.lua1–끝, Onyx Skins1–308, build.py1–391, patches.py1–336, brief1–129, 요청 대장1–끝, Phase32.3 계획1–14, 이 work_log1–끝이다. 초기 복구 절의 Composition1–592 표기는 전문 읽기 당시 경계에 대한 부정확한 행수였으며 여기의 전문 및 수정 diff 커버가 실제 근거다. 새 final_runtime.py1–190도 입력→Apply→TGA→이미지 및 ZIP 검사 함수 연결을 확인했다. 기존 paint.py는1–260을 탐색했으나 가져다 쓰지 않았고 판단 근거로 확대하지 않았다.

정책 원문 전문 커버: full_file_read_required1–57, change_impact_analysis1–65, code_ownership_scope1–83(출력 잘린 중간43–65와 뒤66–83 별도 재독), code_comment_discipline1–41, post_edit_runtime_verification1–46, unit_loop1–73, workspace_git_safety1–81, flow_interruption1–66. geometry/catalogue는 DB 자료 예외에 따라 schema·source SHA·39조합·660경로/hash·preset 대상 key를 Python으로 읽었다.

게임 폴더에는 쓰거나 게임 입력을 보내지 않았다. 게임 파일 실물의 전후 바이트 비교, 실제 게임 안의 버튼·Normal·필터링·채팅 가독성은 이 A가 수행한 것으로 세지 않는다. 최종 패키지는 재로그인 시 초기 Apply 경로, 이동·숨김·profile reload는 시험 모형에서 확인했다. 독립 검수·커밋·푸시는 master 몫으로 남는다.
