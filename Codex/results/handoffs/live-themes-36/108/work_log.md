# 108 하단 단축바 작업 A

범위: Skin.lua 및 이 폴더의 시험·기록. 기존 수정은 보존하고 commit·게임 조작·설치는 총괄 몫이다. 복원 기준 ff8096f9, 편집 전 Skin.lua의 git diff 없음을 확인했다.

변경 목록: 관리 중인 4·5번 8열/12버튼의 절대 위치·크기·간격만 보정. 5번 4+8 분할 유지. 수동 변경·다른 개수는 보정 제외. 프리셋 revision·계정 입력은 보존.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Skin.lua managedGeometry/applyGeometry/applyTail | 같은 규칙·양방향 호출 | 전문 및 dfGeometry/dfTail/dfPixel 전수 검색 | 함께 고침 | 기존 서명 검사 뒤 4·5만 절대 계산, Layout 후 tail 적용 |
| Core/Presets/fhd,qhd,uhd.lua의 Dominos fragment | 입력 생성 | 실제 Onyx coverage·insets·geometryKeys·메뉴 위치 대조 | 확인만 | 세 규격 정상 입력 계약 보존, revision 변경 없음 |
| Dominos/core/buttonBar.lua 및 core/frame.lua | 호출자·피호출자 | Layout/RestorePosition/RestoreAnchor 전문 | 확인만 | 실제 Layout으로 버튼 배치, 저장 scale 및 x/y로 복원 |
| Masque_Onyx/Skins.lua | 시각 크기 입력 | Normal 40 및 preset coverage 대조 | 확인만 | 기존 40/36 ×112/128 비율 재사용 |
| Collection/tests/layoutv2/run.py 및 composition/parts.py | 기존 시험·소비자 | Skin.lua/DominosFrame/apply 검색 및 연계 본문 | 확인만 | 기존 시험 약화 없이 연계 case 실행, 새 시험은 이 폴더 |
| 다른 Skin.lua·프리셋 사본 | 쌍둥이 사본 | rg --files 및 dfGeometry/dfTail 검색 | 영향 없음 | 하단 두 바를 다루는 제품 스킨은 대상 한 파일 |
| 테마 그림·계정·게임·기존 기록 | 이웃 규칙·기록 | brief 및 계획 경계 | 영향 없음 | 편집·설치하지 않음 |

## 정독 기록

- 발주문 및 제공 AGENTS 지침 전문. 활성 루트 아래 별도 AGENTS는 rg --files에서 Dominos/Chattynator 하위만 확인(해당 제품은 읽기만).
- change-control/SKILL.md:1-23, feedback_change_impact_analysis.md:1-65, feedback_code_ownership_scope.md:1-83, feedback_code_comment_discipline.md:1-41, feedback_post_edit_runtime_verification.md:1-46.
- feedback_flow_interruption.md:1-66, feedback_unit_loop.md:1-73, feedback_full_file_read_required.md:1-57.
- 2026-12-21-live-themes-plan.md:1-145, phase36.2-세부계획.md:1-9, REQUEST_LEDGER_phase36.2.md:1-16, TRIAGE_phase36.2.md:1-5, 108/brief.md:1-11.
- Skin.lua:1-176, Dominos/core/buttonBar.lua:1-369, core/frame.lua:1-1263, Masque_Onyx/Skins.lua:1-308.
- fhd.lua/qhd.lua/uhd.lua:1-768. Dominos 입력:298-434. 나머지 fragment는 하단 보정 입력이 아니며 수정하지 않음.
- composition/parts.py:1-1230, layoutv2/run.py:1-836(출력 한계 구간은 추가 읽기로 보충). 편집 후 Skin.lua:1-205, check_layout.py:1-170 및 이 기록 전문.

## 구현 선택

관리 서명 비교 뒤 정상 8열/12버튼·TOPLEFT·분할 여부를 확인한다. 저장된 물리 버튼 크기(48/56/80 또는 보정 후 47/54/77)로 기존 세 배치만 식별한다. 새로운 API 없이 기존 Dominos 메소드와 픽셀 단위를 사용한다. 좌표·간격·scale을 절대값으로 다시 쓰고 서명도 함께 갱신하므로 반복 적용 시 누적하지 않는다.

## 실행 판정

명령: `python Codex/results/handoffs/live-themes-36/108/check_layout.py --existing`

판정: rc=0, PASS 7줄 및 RESULT 1줄. 3규격 각 24개 버튼의 고유 좌표와 8열×3행·바5 4+8 분할·상단1~3 보존, 각 5회 배율 변경과 70회 테마 callback, 반복 Skin 로드가 통과했다. 전달된 실저장값은 x1929·y1838/1917/1996·77px·간격2px로 보정됐다. 수동 x·7열·11버튼 보존, 전투 중 연기와 PLAYER_REGEN_ENABLED 적용, 기존 `actual_core_cycle_clear_and_pet_edges_restore_without_residue`가 통과했다. 기존 layoutv2는 이 스킨을 실행하지 않는 다른 배치 시험이므로 전체 재실행하지 않았다.

실행 화면 원 출력 사본(도구 응답에서 복사, 시험 재실행 없음): `C:/Users/lksz1/AppData/Local/Packages/openai.codex_2p2nqsd0c76g0/AC/#!sandbox.{5229957e-4193-4d84-a98c-611f3985c4ff}/Temp/wf108-evidence-so8fnp8a/terminal-output-copy.txt`. 스크래치는 휘발이므로 위 판정 줄을 증거로 보존한다.

명령: `git -c core.whitespace=cr-at-eol diff --check -- Collection/AddOns/DevilForever_Skin_Dominos/Skin.lua`

판정: rc=0, 공백 오류 0. 최초 기본 diff-check는 기존 CRLF(Carriage Return Line Feed, Windows 줄바꿈)를 trailing whitespace로 표시해 HEAD의 176/176줄 CRLF와 대조했다. 잠시 LF로 대조한 뒤 제품의 기존 CRLF로 복원했으며 실행 당시와 제품 바이트의 줄바꿈 형태는 같다. 전역 git 설정 변경 없음. 소유 범위 밖 HANDOVER의 공백 표시는 수정하지 않았다.

단위 루프: applyLowerGeometry의 새 절대 계산을 기존 managedGeometry와 applyGeometry에 연결하고, applyTail에는 정상 개수 조건만 추가했다. 편집 후 본문에서 apply→applyGeometry→RestorePosition/RestoreAnchor→Layout→applyTail 경로를 대조했다. 원래 주석·함수명·버튼 순서·계정 설정은 보존했다. 신규 함수는 바로 아래 applyGeometry에서 사용한다. 제품 diff는 30줄 추가·1줄 삭제다.

실제 클라이언트 렌더링·전투 보호 엔진은 이 시험으로 검증하지 않으며 총괄의 게임 확인 대상이다. 신규 계산은 초기 side 및 보정 side만 인식하므로 정상 관리 입력 외 값은 건너뛴다.

결정 대기: 없음.
