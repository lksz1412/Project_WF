# Step102 배치 비교 제작 기록

## 생성 전 영향 지도
| 연결 | 처리 | 영향 |
|---|---|---|
| 새 render-preview.ps1 → 42 preview·42 ends·42 meter·13 before·1 chat PNG | 함께 생성 | 정적 비교만 추가 |
| 39 hud.png·98/base·100/before4장·geometry | 확인만 | 원본·게임용 출력 쓰기 없음 |
| 지정 게임 캡처2장 → 바닥·UI 사각 추출 | 확인만 | 전체 캡처 배포 없음; 개인 채팅·이름 영역 제외 |
| 기존 metrics/checks·99/100 기록 | 확인만 | 통과한 게임용 그림 게이트 반복 안 함 |
| 같은 이름·소비자·사본·잠근 시험 | 확인만 | 새 preview/before/ends/meter/chat만 생성, 기존 계약 변경 없음 |
| 코드 호출 | 함께 확인 | renderer→background/UI→compose→ends/meter/chat→PNG 저장; UHD UI는 무배율 직접 배치 |
| 치환 한 줄 | 해당 없음 | 새 스크립트·새 PNG만 |

자연 단위: (1) 바닥·UI와 글자, (2) 전후·양끝·미터기, (3) 밝은 배경 채팅. 각 단위를 본문 재독·앞단 계약 대조하고 완성된 실제42조합 호출로 실행한다. 독립검수는 master 단계다.

바닥 지정 영역에는 가운데 캐릭터가 있어 같은 영역 왼쪽의 x290,y725,800×350만 쓴다. parent에게 알렸으며 가로세로 비율을 유지하라는 추가 지시에 따라 TextureBrush 반복·대칭 배치와 균등 배율을 사용한다. 4K 고정 UI3사각은 발주대로 원본 픽셀 무배율, 다른 두 규격은 각 해당 사각으로 축소한 같은 화면 예시다. 채팅과 상태 표시는 예시 문구다.

## 실행·판정
명령: pwsh -NoProfile -File Codex/results/handoffs/theme-fidelity-35/102/render-preview.ps1 -RunDirectory D:/Projects/Project_WF/_local_only/hud102-0w78q4fc
판정: CREATED 42 previews, 13 before, 42 ends, 42 meter and chat.
원 출력: D:/Projects/Project_WF/_local_only/hud102-0w78q4fc/run.txt. 실제 출력 준비 직후 검증과 이 결과 기록 전에 parent에게 경로를 보냈다.
명령: python D:/Projects/Project_WF/_local_only/hud102-0w78q4fc/validate.py (Pillow/numpy 읽기·대조만; 이미지 편집 없음).
판정: PASS 140 PNG: 42 preview, 13 before, 42 ends, 42 meter, 1 chat; all decode.
판정: PASS 42 native sizes; UHD original UI RGBA difference pixels=0; before/after UI difference pixels=0.
판정: PASS native ends difference pixels=0; meter button overlay pixels=0; 39 hud SHA256 matches Step101.
원 출력·수치: 같은 scratch/checks.txt, validation.json. 검증 파일 작성 명령에 잘못된 존재하지 않는 경로를 적은 첫 시도는 파일 생성 없이 실패했고 실제 scratch 경로로 바로잡았다. 바깥 경로에 생성·수정한 파일 없음.
명령: PowerShell Get-ChildItem으로 위 scratch PNG140개 열거 → 대상 경로 부재 사전 검사 → CreateDirectory·Copy-Item → Get-FileHash 원본/사본 대조.
판정: PASS 140 new PNG copies identical; existing outputs not overwritten.

원배율 검증은 preview의 양끝과 ends의 해당 사각을 모든42조합 전체 바이트로 비교했다. 4K 게임 UI3사각은 모든14테마에서 게임 캡처와 RGBA차이0이다. 모든 before/after는 UI사각 차이0이고 배경 생성·예시 문구가 동일하다. lower-res는 같은 캡처사각의 별도 native 배치 예시다. 미터기 UHD는 x3437,y77,403×113이며, 작은 규격은 버튼 가로폭과 겹치므로 위쪽 빈 영역으로 올려 FHD y0..59, QHD y0..67에 둔다. 버튼 내부 변경0을 실제 검사했다.

표시 확인: 입력 캡처2장·기존 troll-hud.png 전체, 생성 orc/fhd/ends.png·troll/uhd/preview.png·clear/fhd/preview.png·chat.png·alliance/qhd/meter.png 전체를 표시했다. 장식 양끝, 밝은 채팅 글자, 한국어 제목과 채팅·상태 예시 문구가 보인다. 모든 문자열은 실제 Malgun Gothic 픽셀 크기를 MeasureString으로 검사하여 지정 폭·높이를 넘으면 실행이 실패하도록 했다. 끝 비교는 원배율 화면 크롭이므로 본문 채팅/상태 문장이 화면 크롭 경계에서 일부 잘릴 수 있으나 제목·전후 라벨은 별도 영역에서 보존한다. 전체 문장은 preview에 있다. 오른쪽 채팅 문구는 문장 장식 자리150px(UHD)/65px(저해상도)를 비워 보존했다.

채팅 비교는 실제 orc/fhd의425×140 반투명 내부를 회색128/192/255 위에 그대로 합성하고 두 열의 글자 크기17px를 동일하게 했다. 왼쪽1px 그림자, 오른쪽1px 검정 윤곽선 예시이며 PNG하단에 실제 애드온 설정이 아님을 표시했다. 원래 HUD에는 문구·효과를 쓰지 않았다. clear는 floor/UI만 합성했고 빈 hud.png는 만들지 않았다.

## 읽기·단위 연결
같은 세션에서 전문을 읽은 master계획1–117, flow1–66, unit_loop1–73, code_comment1–41, runtime1–46을 유지했다. 이번에 102/brief1–7, Phase35.3계획1–4, 요청대장1–6, geometry1–134를 전문 읽었다. 99/exporter1–132·work_log1–64, 100/exporter1–135와 최신 work_log1–63은 같은 세션에서 전문으로 확인했다. 후속 반올림 결과와101 갱신기록까지 이미 실제 확인했다. 새 render-preview.ps1을 처음부터 끝까지 재독하고 Draw→UI/Compose→Ends/Meter 및 Chat→Save 호출을 실제42조합에서 실행했다. 자연단위1은 바닥·UI·글자 크기, 단위2는전후·양끝·미터기, 단위3은채팅 비교를 생성하고 전부 기계 게이트로 대조했다. 코드 주석에 이력 없음.

결과: Codex/results/theme-fidelity-35/{14themes}/{fhd,qhd,uhd}/{preview,ends,meter}.png 및 원본이 있는13조합 before.png, root/chat.png. 소유 새코드는 hand/102/render-preview.ps1, 기록은 work_log.md. 기존 hud.png·원본·설치본·다른 작업자 산출물 무변경, commit·삭제·외부호출 없음. 사용자가 보게 되는 것은 합성 비교이며 실제 게임 구동은 미검증. 남은 결정 대기 없음. 재호출 때 brief/이 기록/renderer/관련 입력을 읽고 같은 세션에서 수정한다.
정독 범위 보완: 최종 render-preview.ps1 1–34 전문. 생성 전후 영향지도·실행 명령·판정·입력과 결과 경로를 이 기록에 남겼다.
