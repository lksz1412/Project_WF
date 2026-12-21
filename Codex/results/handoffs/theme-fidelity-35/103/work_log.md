# Step 103 작업 기록

## 소유와 읽은 범위
- 소유 파일은 viewer.template.html 및 이 work_log.md 두 개다. 원본·게임·다른 작업자 파일은 읽기 전용이며 commit은 master 몫이다.
- 사용자 제공 AGENTS 지침 전문, D:/Projects/AGENTS.md 1~80행, brief.md 1~4행 전문을 읽었다. Project_WF 및 hud35의 루트 AGENTS.md는 없다.
- feedback_flow_interruption.md 1~66행 및 feedback_unit_loop.md 1~73행 전문을 읽었다.
- 2026-12-21-theme-fidelity-plan.md 1~124행, 2026-12-21-theme-fidelity-phase35.3-rev-세부계획.md 1~5행, REQUEST_LEDGER_phase35.3-rev.md 1~4행, theme-fidelity-35/README.md 1~40행을 읽었다.
- visual-design/SKILL.md 1~97행, core_principles.md 1~143행, accessibility.md 1~115행, web_page.md 1~300행, verification.md 1~50행, banned_lexicon.json 전문을 읽었다. web_page.md 65~190행은 출력 절단 해소를 위해 별도로 다시 읽었다.
- horde/uhd/preview.png, orc/fhd/before.png, 00-game.png는 view_image로 시각 구성만 확인했다. 텍스트 전사와 이미지 편집은 하지 않았다.

## 수정 전 영향 지도
| 필수 연결 | 대상 | 처리 |
|---|---|---|
| 같은 값·용어 | README의 14종·3규격·이전 13쌍·실변경 8쌍 | selector와 순회 목록에 반영 |
| 읽고 파싱하는 쪽 | master 패키징의 assets JSON·edition·noscript·webtokens 치환 | 발주 계약 그대로 보존 |
| 입력 생산 | 기존 preview/before/meter/chat PNG | 읽기 전용, 원본에서 브라우저 canvas crop |
| 쌍둥이 사본 | 모바일 경량판·무손실판 | 하나의 템플릿을 master가 패키징 |
| 잠근 시험 | node --check 및 master 실제 브라우저 검사 | 서브는 구문만 검사 |
| 호출 관계 | DOM 이벤트 → 상태 → render → canvas drawImage | 같은 선택 상태로 전후·전체·미터기 갱신 |
| 치환 한 줄 꼴 | __ASSETS__ → JSON, __FALLBACK__ → 정적 markup, __EDITION__ → 짧은 이름, __WEBTOKENS__ → 지정 CSS | 각 1회, 다른 placeholder 없음 |

## 자연 단위와 판정
1. 화면 구조·스타일 단위는 제목·비교·탐색·하단 참고 순서로 구성한다. 모바일 위아래, 데스크톱 좌우 비교 및 44px 조작부를 사용한다.
2. 자료 상태 단위는 변경 8쌍·동일 5쌍·신규 8개·나머지 원본 유지로 구분한다. before가 없는 자료에는 보정 전을 만들지 않는다.
3. crop·전환 단위는 동일 좌표·동일 배율을 사용한다. 이미지 원본 가로세로 비율을 보존하고 스크롤 영역 안에서 확대한다.
4. 실행 단위는 inline JavaScript를 stdin으로 node --check한다. 실제 브라우저 실행·시각·색 게이트는 master 담당으로 미실행 상태다.

## 결정 대기
없음. 아래 첫 구현 기록 뒤 실제 화면 검사 반영 기록이 현재 상태다. 상세 crop은 원본 좌표로 수행하며 현재 기본은 유동적 화면 맞춤이다.

## 코드 확인과 실행
- viewer.template.html 1~140행 및 141~271행을 편집 뒤 직접 읽어 화면 구조 → 이벤트 → 상태 → render → crop → paint 호출을 대조했다. 변경 목록은 README 30~35행과 일치하며 beforeSet은 README 14~23행의 실제 이전 자료 13개와 일치한다.
- 자연 단위 1은 헤더·선택·주요 비교·전체 배치·접힌 참고로 구성했고 원본 토큰 삽입 자리를 1개 남겼다. 단위 2는 고정 변경 목록과 beforeSet을 사용하여 동일 data URL에도 원본 유지 상태를 보존한다. 단위 3은 drawImage에 같은 crop을 전달하며 좌우 스크롤과 전후 전환을 연결했다. 변경 이동은 타우렌 1440·4K의 상태띠와 얼라이언스 4K의 접점 확대를 자동 선택한다.
- 마지막 증분은 1080 장식의 기본 1.5배를 실제 확대 선택 값으로 표시하고, 채팅 예시를 원배율 스크롤로 표시했다. 수정한 59·147~149·216·225·239행을 다시 확인했다.
- 실행 명령은 PowerShell here-string을 `python -`로 실행하여 inline script를 추출하고 `subprocess.run(['node','--check'], input=inline_js, ...)`로 stdin에 전달했다. 새 임시 폴더를 실행마다 만들었고 삭제하지 않았다.
- 첫 실행 판정 `PASS node --check exit 0`. 원 출력 경로 `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{da4e77a3-ae46-4fe8-b8b3-441dcd0e2f6d}/Temp/hud35-step103-2lbgaaup/node-check.txt`.
- 증분 뒤 실행 판정 `PASS node --check exit 0`. 원 출력 경로 `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{da5c8042-d8e3-46c1-bbe2-ab4221c4965c}/Temp/hud35-step103-final-dx9jvp5y/node-check.txt`.
- placeholder 확인 결과는 `__WEBTOKENS__`, `__EDITION__`, `__FALLBACK__`, `__ASSETS__` 각 1개다. 다른 placeholder는 없다.
- 브라우저 실제 실행, 색 대비·채도·면적 검사, 화면 넘침·터치·육안 판정은 발주에 따라 master 담당이며 이 서브는 미실행이다. JavaScript 구문 통과를 브라우저 동작 통과로 보고하지 않는다.

## master 브라우저 확인용 조작
- 이 절은 첫 구현의 검사 안내이며, 현재 변경값은 아래 실제 첫 화면 검사 반영 기록을 따른다.
- 첫 화면은 호드 4K 왼쪽, 나란히 비교, 원배율이다. 모바일은 BEFORE 위 AFTER 아래, 768px 이상은 좌우다. 가로로 긴 crop은 각각 옆으로 밀 수 있고 전후 위치가 함께 움직인다.
- sticky 이전/다음은 8쌍을 순환한다. 호드 4K → 1440 → 1080 → 오크 1080 → 타우렌 1080 → 1440 → 4K → 얼라이언스 4K 순서다.
- 부위 탭은 왼쪽·오른쪽·상태띠·전체다. 키보드 좌우 화살표·Home·End로 탭을 이동한다. 전체는 화면 맞춤이 기본이며 확대 selector에서 원배율 이상으로 바꿀 수 있다.
- 터치 전환에서는 그림, 버전 라벨, 보정 전 보기 버튼을 눌러 같은 자리에서 전환한다. 키보드는 라벨·버튼으로 조작한다.
- 14종과 3규격 자유 선택을 지원한다. 동일 5쌍은 원본 유지와 실제 before/after 비교, 신규 8개는 신규 배치 단독 표시, 나머지는 원본 유지 단독 표시다.
- 얼라이언스 4K 왼쪽의 안쪽 접점 버튼은 x440 y107의 96×80 영역을 3배 이상으로 표시한다. 8쌍 이동으로 도착하면 자동 선택한다.
- 하단 전체 배치 다음 접힌 미터기와 채팅 예시를 열 수 있다. 화면 테마 selector는 시스템·다크·라이트다. 기본 핀치 확대를 막지 않았다.
- 반환 뒤 대기한다. master의 검사 보고가 오면 이 세션에서 해당 파일을 다시 읽고 수정한다.

## 실제 첫 화면 검사 반영
- master가 확보한 수정 전 사본을 복원 지점으로 사용한다. phone35-cache1/test1/phone.png를 시각 확인하여 상단 조작부가 비교 그림을 밀어내는 배치를 확인했다.
- 영향 지도 증분은 header·선택·sticky 순회·tabs·비교 본문·하단 tools 및 crop/paint/render/event 연계다. assets 생산자·기존 그림·다른 출력은 확인만 하며 수정하지 않는다.
- 같은 값 검색은 BEFORE/AFTER·counter·원배율·fit·edge·clear 표시를 템플릿 내 전부 대조하여 함께 수정한다. 호출 체인은 render→loadImage→paintAll→paint와 region/zoom 선택이다. master 브라우저 검사는 변경 템플릿을 재패키징한 화면으로 수행한다.
- 수정 후 viewer.template.html 1~280행 전문을 다시 읽었고, 마지막 증분 97·119·147행을 추가 대조했다. 두 소유 파일 밖 수정은 없다.
- 제목과 작은 화면 모드 선택을 한 줄에 두고, 테마·해상도 선택 및 sticky 순회·부위 탭 다음에 바로 비교 그림을 배치했다. 설명·배율·비교 방식은 그림 아래로 이동했다. 중복 선택 이름은 화면에서 숨기고 스크린리더용으로 보존했다. 영문 전후 제목은 제거했다. 카운터는 변경 1 / 8 형식, 해상도는 1920×1080 등 실제 크기만 표시한다.
- 왼쪽·오른쪽 기본은 화면 맞춤이다. crop 전체 폭과 176px 높이 상한 중 작은 배율을 사용하여 찌그러짐 없이 맞춘다. FHD는 x0 또는 반대쪽 끝, y26, 170×104다. 원배율 선택은 실제 1배다. 명시적 1.5·2·3배를 유지한다.
- 타우렌 QHD/UHD 변경 이동은 상태띠 왼쪽 280/320px 초점으로 설정한다. 얼라이언스 UHD 변경 이동은 [406,80,114,82] 접점과 명시적 3배를 설정한다. 오른쪽 접점은 x=3840-406-114로 반전한다. 접점 버튼과 배율 selector는 각각 실제 상태를 표시하며 임의 최소배율 강제는 제거했다.
- clear는 selector와 상태에 장식 없음으로 표시한다. 원본 유지 5쌍은 data URL 동일 여부와 무관하게 고정 자료 목록으로 구분한다. Image Promise 캐시를 사용하고 그림 디코드 후 라벨·canvas를 같은 실행 안에서 교체한다. 이미지 객체 동일성을 전후 의미 판정에 사용하지 않는다.
- 수정 실행 명령 `python -` → `subprocess.run(['node','--check'], input=inline_js, ...)`. 판정 `PASS node --check exit 0`. 원 출력 `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{ae482224-a7ae-4916-951e-5b38420e60de}/Temp/hud35-step103-layout2-ekcpgcxl/node-check.txt`.
- placeholder 네 개는 각각 1회다. 브라우저 실측은 master 담당으로 미실행이며 390×844에서 두 그림 동시 표시·320px select 잘림·터치 동기 스크롤·얼라이언스 좌우 접점·원배율 표시를 재패키징하여 검사해야 한다.

## 자동 전환 검사 후 증분
- master가 실제 터치 8쌍 및 390px 전후 동시 표시 통과를 보고했고, 42개 조합 순회 중 devil/fhd 상태 실패와 aria-busy 시점 수정을 요청했다. 이 보고를 서브 자체 실행으로 기록하지 않는다.
- 수정 전 연결은 render 진입→이미지 await→취소 token→오류 및 완료 aria-busy, loadImage의 cache 생성·재사용, paintAll의 현재 표시 mode와 각 canvas다. 상태띠 crop은 paintAll 입력이므로 함께 수정한다. 원본 자료·패키징·기존 결과는 수정하지 않는다.
- 변경 후 130~245행을 직접 다시 읽었다. render는 await 이전 busy를 설정하고 최신 token만 오류·완료에서 해제한다. imageCache는 최근 4개 Promise로 제한하며, paintAll은 현재 보이는 canvas만 그리고 숨긴 버퍼는 1×1로 줄인다. 상태띠 폭은 UHD 440px, QHD/FHD 344px다.
- 실행 명령 `python -` → `subprocess.run(['node','--check'], input=inline_js, ...)`. 판정 `PASS node --check exit 0`. 원 출력 `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{79567db1-f15c-43a3-9ed9-360cf2a7fcef}/Temp/hud35-step103-busy-k1ure8qd/node-check.txt`.
- 수정 템플릿은 297행이다. 새 브라우저 검사는 master 담당으로 미실행이다. 후속 검수 수정은 이 세션이 이어받으며 현재 결정 대기는 없다.
