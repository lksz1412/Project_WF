# 36장 계획 초안 작업 기록 · iter_1

## 발주·범위

부모 발주: brief.md 전문과 지정 입력·규칙을 읽고 11섹션 계획 초안 및 이 work_log만 작성. 제품·게임 변경, 추가 스폰, commit, 삭제 없음. 다른 작업자의 변경 보존. 현장 확인과 기존 인계 본문 대조는 총괄 몫이다.

## 읽기 기록

아래는 실제 읽은 범위다. 최초 묶음 출력은 절단되어 규칙 파일들을 다시 나눠 읽었다. 절단된 출력을 전문 정독으로 계산하지 않았다.

| 파일 | 범위 |
|---|---|
| `D:/Projects/AGENTS.md` | 1~80 전문. hud35·_local_only·Project_WF에는 AGENTS.md 없음 |
| 사용자 제공 AGENTS와 부모 발주 | 대화 전문 |
| `live-themes-36/brief.md` | 1~4 전문 |
| `C:/Users/lksz1/.agents/skills/skill_LKS_original_plan-execution/SKILL.md` | 1~160, 161~291 전문 |
| 같은 스킬 `references/record-formats.md` | 1~91 전문 |
| 같은 스킬 `references/policies/feedback_unit_loop.md` | 1~73 전문 |
| `skill_LKS_original_communication-decisions/references/policies/feedback_flow_interruption.md` | 1~66 전문 |
| `skill_LKS_original_file-reading/references/policies/feedback_full_file_read_required.md` | 1~57 전문 |
| `C:/Users/lksz1/.codex/tools/banned_lexicon.json` | 처음부터 끝까지 전문 |
| `Codex/results/REQUEST_LEDGER_phase36.1.md` | 1~7 전문 |
| `Codex/results/REQUEST_LEDGER_phase35.3-rev.md` | 1~11 전문 |
| `Codex/plans/2026-12-21-theme-fidelity-plan.md` | 1~132 전문 |
| `Codex/results/theme-fidelity-35/README.md` | 1~40 전문 |
| `Codex/results/handoffs/theme-fidelity-35/TRIAGE_phase35.3.md` | 1~7 전문 |
| Claude `Step 79 — 아군·적군 오라 배치·무기 버프·Musca 1.22.0·경미.md` | 1~26 전문 |
| 설치본 `!DevilForever_Core/Theme.lua` | 1~263 전문 |
| 설치본 `DevilForever_Appearance/Appearance.lua` | 1~195 전문 |
| 설치본 `DevilForever_Skin_StatusStrip/ThemeSwitcher.lua` | 1~270 전문 |
| 설치본 `DevilForever_Appearance/WholeFrames.lua` | 허용된 배치 데이터 추출: 1~9,27,35,50~51,69,77,92~93,111,119,134~135,153,161,176~177,195,203,218~219,237,245,260~261,279,287,302~303,321,329,344~345,363,371,386~387,405,413,428~429,447,455,470~471,489,497,512~513,531,539. 데이터 외 전문 정독 아님 |

규칙 경로 중 스킬명만 표시한 행의 앞부분은 `C:/Users/lksz1/.agents/skills/`다. 설치본 앞부분은 계획의 게임 경로 `Interface/AddOns/`, Claude 앞부분은 brief가 지정한 worktree의 `Claude/results/`다.

## 근거·판단

- 확정: R58 “니 작업본으로 모두 확정하자.” 이전 계획 :128~130의 39장·트롤 포함·데빌2 제외를 보존한다. README :3 “게임에 설치하거나 설정을 변경하지 않았다.” 그러므로 합성본을 실게임 검증으로 쓰지 않는다.
- 확정: Theme.lua:27 `Theme.RETIRED = {troll = true}`, :36 devil2 선택. 목록 정비만이 아니라 등록·렌더링·저장 복원의 연계가 필요하다. Appearance.lua:168 `DevilForever_Composition:Apply(root, self.frames)`와 WholeFrames :5~6의 count/signature 조건이 근거다.
- 확정: R62 “시험 모드에서 생기면 실제 인게임 플레이에서도 생기는거야”. 겹침은 시험 모드라는 이유로 제외하지 않도록 실패 기준을 둔다.
- 근거 미발견: 현재 오라 겹침의 직접 원인과 clear의 구체 소비 경로. 지정 입력만으로 확정하지 않았다.
- 추정: 총 2~4시간. 실제 실행·검수·수정 시간은 미관측이다.
- 미검증: 현장·게임 쓰기 권한·실제 변환·실제 호출 시험·실전 전투. brief의 현장 상태는 전언으로 표기했다.

## 자연 단위 구성·자체검사

| 단위 | 읽기·구성·자체검사·앞 단위 정합·검증 시점·사유 |
|---|---|
| 목차·Summary·Ground Truth | R58~62와 이전 계획 전문을 먼저 대조. 새 36장·Step104~107과 현장 전언 구분. 실제 제품 실행에 의존하지 않는 문서라 형식 검사는 전체 초안 뒤 묶음 수행 |
| 제약·범위·변경·인터페이스 | 이전 확정 원본과 설치본 코드를 분리. 작업 한정 갈래, 선별 설치·백업, 오라 수정 선택, 등록과 소비 연계가 앞 범위와 일치하는지 검사 |
| 시험·가정 | 세 규격 오프라인/현재 규격 실게임 분리, 겹침 실패·39장 무손실·14선택·복구 대응을 검사. 미실행을 PASS로 쓰지 않음 |
| 이력·결정 | 이미 정한 디자인·역할을 재질의하지 않고 위치 수정 범위만 선택 가능하게 작성. 필수 10항목 대책과 직렬 분업 포함 확인 |

## 명령·출력·판정

1. `Get-Content`와 행 번호 출력으로 지정 입력·규칙을 읽었다. 최초 출력 절단 후 plan-execution 1~160/161~291 및 나머지 규칙 전문을 재출력했다. **판정: 지정 입력 읽기 범위 확보.**
2. `Get-Item`, `(Get-Content).Count`로 경로·행·크기 확인. Theme.lua 263행/9703B, Appearance.lua 195행/7432B, ThemeSwitcher.lua 270행/11422B, WholeFrames.lua 554행/60105B. **판정: 입력 실재.**
3. Python `Path.glob('*/*/hud.png')`로 39개, 테마 집합 devil/alliance/horde/human/dwarf/gnome/nightelf/orc/tauren/undead/troll/skyborne/skyborne-horde 확인. **판정: 확정 원본 파일 수 일치. 그림 내용·해시 불변 시험은 아직 미실행.**
4. Python으로 WholeFrames의 배치 키·행 추출. fhd top736/bottom1074/width1920, qhd1042/1434/2560, uhd1616/2152/3840. **판정: 기존 배치 규격 확인.**
5. `git -C _local_only/hud35 status --short`: 신규 요청 대장과 live-themes-36 발주 폴더만 미추적. 두 출력 경로 `Test-Path`/Python exists 모두 False. **판정: 신규 파일 생성이며 다른 작업물 덮기 없음.**
6. `Get-Date -Format o` 실제 관측: 2026-12-21T19:32:58.1155455+09:00. 소요 시간·모델 실제 사용량은 미관측.

## 반환 전 검사

계획 :1~131 및 이 기록 :1~64를 PowerShell로 전문 재독했다. Python 첫 재독 출력은 cp949 인코딩 오류로 중단되어 정독으로 계산하지 않았고 PowerShell 재출력으로 보완했다. 혼입 문자 2곳과 구분 기호 1곳, 두문자어 최초 설명을 고쳤다. 독립 검수는 부모가 발주하며 이 자체검사로 대체하지 않는다.

### 자체 수정 전 영향 지도

| 곳·유형 | 찾은 방법 | 영향도·이유 |
|---|---|---|
| 계획 :22,65~66,75,79,89 용어·문자 | 계획 전문 재독, 같은 API·RGBA 표기 대조 | 함께 고침. 혼입 문자 제거·첫 설명 위치 조정. 뜻·범위·값 동일 |
| 계획의 나머지 절·work_log | 전문 재독 및 제목·키 기계 검사 | 확인만. 문서 내부 참조이며 계약·외부 호출부·입력 생성부·쌍둥이 사본·잠근 시험 없음. 게임 제품은 영향 없음 |

### 총괄 추가 발주 반영

추가 입력은 직접 전달된 총괄 메시지 전문이다. field.md를 직접 읽은 것으로 기록하지 않는다. 총괄 메시지의 현장 관측(리로드 총4·원래 선택 복귀·시험 겹침·전투 미검증), 설치본 대조 20/16/3, 모의 검사 38px 및 개수 일치 가정 271조합 0, 실제 전투 별도 컨테이너와 Update/Layout/Forever 경로 분석을 전달 출처로 분리했다. 기본안을 PitBull4/Modules/Aura의 표시 개수·줄 높이 최소 변경으로 구체화했고 보류 시 테마만 설치·겹침 미해결 보고로 연결했다. push/merge 없음 반영. 제품 소스 변경은 수행하지 않았다.

| 영향 지도 추가 | 영향도·이유 |
|---|---|
| 계획 Ground Truth·구조 맵·제약·Implementation Changes·§11 | 함께 고침. 현장 근거 갱신과 오라 수정 범위·선별 설치·권한·보류 대안의 연동 |
| Test Plan·Non-goals·단계 목차 | 확인만. 원래 0겹침 기준과 최소 오라 변경·위치 점검 범위 안이며 미해결 보고를 완료로 바꾸지 않음 |
| field.md | 확인 필요. 총괄이 별도 작성. 이 초안은 메시지만 입력으로 받아 해당 파일 실물을 읽지 않았으므로 최종 검수에서 대조 필요 |

### 추가 입력 전문 정독과 정정

총괄이 field.md 생성을 알린 뒤 해당 파일 1~13 전문을 직접 읽었다. :3~7의 리로드·캡처·모의 검사·파일 대조 수치와 한계를 계획 근거에 연결했다. 제품 원천을 직접 읽은 것으로 확대하지 않았다. 위의 field.md 미독은 당시 상태이며 현재 해소됐다.

마지막 총괄 지시에 따라 Step104는 기존 현장 기준 및 사본의 모의 수정 검증, Step107은 설치 후 현장 비교로 분리했다. 오라 보류를 선택하면 기존 겹침은 미해결 보고하면서 검증된 테마 설치는 허용하는 경계를 검증 본문·Step107·§11에서 일치시켰다. 앞 영향 지도의 계획 관련 절은 함께 고침, 제품·원본·다른 기록은 영향 없음이다. 혼입 문자와 세미콜론을 함께 점검했다.

최종 검사: `python -X utf8 -`에서 11섹션 이름·순서, Step104~107, 14종 목록, 금지 낱말, 일본어·한자 혼입, 세미콜론을 검사했다. 출력은 `PASS sections=11 steps=104-107 choices=14 banned_terms=0 mixed_script=0 semicolons=0`, 계획 134행이다. 첫 금지어 검사는 “확정본” 안의 부분 문자열을 오탐하여 실패했고, 한국어 낱말 경계 검사로 교정해 통과했다. 게임·이미지·제품 실행 게이트의 PASS가 아니다.

최종 산출은 계획 1~134행과 이 기록이다. 변경한 절은 앞의 전문 재독 범위 및 이후 patch의 해당 문구를 대조해 자체검사했다. 요청 대장·field.md·기존 결과·제품 파일은 수정하지 않았다. 두 산출물만 신규 생성했고 commit·push·merge·게임 조작·제품 소스 변경·삭제·추가 스폰 없음. 독립 검수 전 초안으로 반환한다.

## R64 추가 발주 · 수정 전 영향 지도

같은 담당으로 받은 추가 발주와 R64를 전문 재독했다. 재독 범위는 D:/Projects/AGENTS.md:1~80, brief.md:1~4, REQUEST_LEDGER_phase36.1.md:1~9, field.md:1~13, 현재 계획:1~134, 이 work_log:1~91 및 부모 메시지 전문이다. 앞 발주에서 읽은 규칙은 계속 적용하며 compaction은 없었다. 부모는 기존 슬롯의 확정 그림 16장 형식 변환·백업·전달·기존 얼라이언스 이름으로 리로드를 별도로 진행 중이라고 알렸고 설치 성공은 아직 미확인이라고 명시했다. R64 원문은 “야 확정본으로 바꿔야지 왜 그대로 설치본 그대로야”다. R63은 Skydive 협업 가능성 질문이며 담당 변경으로 해석하지 않는다.

수정 전 Python tempfile.mkdtemp로 새 임시 폴더를 만들고 계획과 work_log의 사본을 보존했다. 작업 중 삭제하지 않는다.

| 곳·유형 | 찾은 방법 | 영향도·이유 |
|---|---|---|
| 목차·Summary·Ground Truth·Phase Range | 계획 전문과 R64 대조 | 함께 고침. 기존 16장 전달과 신규 제품 연동을 분리하고 설치 성공 미확인·실제 상태 대조·칼 없는 얼라이언스 우선 확인 명시 |
| 제약·구조 맵·Non-goals·Implementation Changes·Interfaces | 계획 전문의 39장 변환·선별 설치·출력 소비 경로 대조 | 함께 고침. 기존 20장 유지, 별도 전달 16장 중복 설치 제외, 신규 트롤 3장 및 테마 연동 중심으로 출력 범위 정정 |
| Test Plan·Assumptions·Correction History·§11 | 39장 검증·14선택·설치 전제의 같은 값 전수 검색과 전문 대조 | 함께 고침. 39장 최종 무손실 대조는 유지하고 중복 설치 금지·미확인 처리·최신 기준 복구를 연결 |
| 제품·확정 원본·R64 대장·field.md·구판 결과 | 발주 범위 및 기록 경로 대조 | 확인만. 이 역할은 계획·work_log만 수정. 외부 호출부·입력 생성부·쌍둥이 사본·잠근 시험은 현재 문서 수정에 없음. 구현 때의 제품 영향 지도는 기존 계획대로 별도 수행 |

판정: R64와 총괄 별도 전달 진행은 확정된 지시·전달 상태다. 실제 16장 설치 성공·리로드 결과는 미검증이며 완료로 기록하지 않는다. 새 36장 첫 확인에서 실제 상태를 대조한다.

### R64 반영 결과와 자체검사

계획 1~137행을 수정 후 다시 전문 읽었다. 원래 39장 일괄 변환·설치 표현을 트롤 3장 신규 변환과 테마 연동으로 고치고, 16장 별도 전달·일치 20장 유지·현재 상태 우선 대조를 Summary부터 §11까지 연결했다. 39장 최종 무손실 대조·14종 전환은 유지한다. 복구는 16장 전달 뒤 확인한 최신 기준에서 본장 변경만 되돌리도록 정해 앞선 전달을 덮지 않게 했다. 혼입 문자도 제거했다. 게임 조작·제품 파일 변경은 수행하지 않았다.

수정 전 `rg -n '39장|16장|20장|변환|설치|얼라이언스|R6[0-4]'`로 같은 값·표현의 전수 위치를 대조했다. 수정 후 `python -X utf8 -` 검사 출력은 `PASS sections=11 steps=104-107 R64_scope=aligned prior16=not_reinstalled prior20=preserved troll3=new choices=14 mixed_script=0 semicolons=0`, 계획 137행이다. 검사 대상은 문서 형식·명시 조건이며 실제 설치 성공 검사가 아니다. 변경 전 임시 사본은 실행 출력의 `BACKUP` 경로에 남겼다. 삭제·추가 스폰·commit·push·merge 없음. 독립 검수 전 갱신 초안으로 반환한다.
