# Step 94 · 호드와 얼라이언스

2026-11-28. R41에서 데빌 외관을 확정하고 두 진영의 작업을 지시했다. 제품 기준은 `d4bcae92`, 구획은 `9313a13a`, 미술 원화는 `477eb062`다. [요청 대장](REQUEST_LEDGER_phase34.2.md)

## 시작 시 정한 작업과 영향 범위

| 단위 | 제작 범위와 확인 방법 |
|---|---|
| 데빌 승인 | 세 해상도 기존 제품 해시를 고정하고 승인 기록을 마스터·세부계획·미술 색인에 반영한다. |
| 호드 | 승인 데빌의 넓은 단면·매끈하게 떨어지는 실루엣에 오크의 흑철·적갈색·닳은 쇠빛을 입혀 좌우를 새로 그린다. 붉은 바탕은 면과 테두리가 이어지게 쓴다. |
| 얼라이언스 | 자기 원화의 가늘고 긴 잎새 양각과 은빛 곡면, 남색 안쪽 면과 가는 금선을 이어 그린다. 양끝·가로대·세로 기둥·상태띠를 같은 재질로 연결한다. |
| 직접 바꿀 곳 | 두 테마의 기본 부품·양끝 장식, 이 두 행의 장식 목록, 29번의 새 원화·제작 도구·검수 기록·미리보기. 두 진영의 채팅은 원화에 맞는 단색 반투명, 상태띠는 각자의 바탕으로 전폭 마감한다. |
| 고정값과 읽는 쪽 | 기존 `deck_crest` 6장, 3개 프리셋, 29번 고정 좌표, 게임 Lua와 다른 11테마의 제품은 해시로 대조한다. 실제 Apply 배치에서 채팅3 우하단 70%×70% 문양, 기능 영역 침범, 4픽셀 세로 간격, QHD 15·UHD 113픽셀의 별도 가로 연결을 검사한다. |
| 전달 | 세 해상도의 실제 부품 합성과 UHD 전체·원배율 양끝을 각각 제시한다. 풀 게임 화면 확인은 Claude 인계 범위다. |

## 현재 제품과 모바일 견본

| 진영 | UHD 하단 전체 | 원배율 | 다른 해상도 |
|---|---|---|---|
| 호드 | [하단 전체](../../faction-redraw/horde/uhd-gameplay-sample.png) | [왼쪽](../../faction-redraw/horde/uhd-gameplay-left-1x.png) · [오른쪽](../../faction-redraw/horde/uhd-gameplay-right-1x.png) · [우하단 문장과 상태띠](../../faction-redraw/horde/uhd-gameplay-footer-right-1x.png) · [원화와 비교](../../faction-redraw/horde/uhd-concept-comparison-1x.png) | [FHD](../../faction-redraw/horde/fhd-gameplay-sample.png) · [QHD](../../faction-redraw/horde/qhd-gameplay-sample.png) |
| 얼라이언스 | [하단 전체](../../faction-redraw/alliance/uhd-gameplay-sample.png) | [왼쪽](../../faction-redraw/alliance/uhd-gameplay-left-1x.png) · [오른쪽](../../faction-redraw/alliance/uhd-gameplay-right-1x.png) · [우하단 문장과 상태띠](../../faction-redraw/alliance/uhd-gameplay-footer-right-1x.png) · [원화와 비교](../../faction-redraw/alliance/uhd-concept-comparison-1x.png) | [FHD](../../faction-redraw/alliance/fhd-gameplay-sample.png) · [QHD](../../faction-redraw/alliance/qhd-gameplay-sample.png) |

호드는 승인 오크의 적갈색을 데빌식 철판의 접힌 면 안쪽에 넣었다. 은빛에 가까운 닳은 모서리, 흑철 가로대, 적갈색 홈이 있는 세로바와 어두운 구릿빛 스터드가 하단으로 이어진다. 채팅 바탕은 승인 오크와 같은 `#1A0F0B`다. UHD 첫 그림은 접합부가 10픽셀 높아 양쪽 금속면을 다시 그렸다. [호드 원화와 생성 지시](../../artwork/faction-redraw/horde/prompt-set.json)

얼라이언스의 넓은 은빛 면을 따라 가는 금선이 남색 면을 감싼다. 잎새 세 갈래는 좌우 바깥 끝에서 은빛 양각으로 모인다. 채팅색은 원화의 왼쪽 채팅 면에서 가장 많이 나온 `#0B1422`를 골랐다. UHD 양끝은 433픽셀 너비일 때 높이가 각각 108픽셀이 되도록 다시 그렸다. 가로대에서 같은 광택점이 64픽셀마다 도드라져, 긴 방향의 광택을 줄이고 금선과 두께 방향의 명암을 살렸다. [얼라이언스 원화와 생성 지시](../../artwork/faction-redraw/alliance/prompt-set.json) · [가로대 원배율](../../faction-redraw/alliance/uhd-rail-center-1x.png)

## 실제 부품 검증

- 두 테마마다 새 원화 3장, 변경된 기본 부품 48장과 좌우 끝 장식 6장이다. 진영 문장 3장씩은 `9313a13a`와 바이트가 같았다. 마스터가 114개 제품 파일의 해시와 여섯 원화의 해시를 대조했다. 기준점·프리셋·다른 테마 제품은 이번 변경 목록에 없었다. [호드 부품 목록](../../faction-redraw/horde/generated-tga-sha256.json) · [얼라이언스 부품 목록](../../faction-redraw/alliance/generated-tga-sha256.json)
- 실제 Lua 배치에서 기본 부품을 다시 조립해 여섯 합성의 모든 픽셀이 기록된 기본 부품 이미지와 같은지 확인했다. 두 테마 모두 채팅색의 불투명도는 92/255이고, 우하단 진영 문장은 가로·세로 각각 70%가 보이며 원래 알파 최댓값은 55/255다. 상태 글자 뒤에는 진영별 색을 전폭에 칠했다. 구획 원본의 바탕 알파 162/255, 마지막 금속선 255/255를 확인했다. [호드 검사](../../faction-redraw/horde/checks.json) · [얼라이언스 검사](../../faction-redraw/alliance/checks.json)
- UHD 외벽에 알파 150/255 이상으로 맞닿은 줄은 왼쪽·오른쪽 순서로 호드 100·102, 얼라이언스 103·103이다. 허용 장식과 추가 연결을 얹은 모형에서 두 진영 모두 버튼·채팅·기능 영역 침범은 0픽셀이다. QHD 양끝 각 15픽셀, UHD 양끝 각 113픽셀은 애드온에 넘길 추가 연결 그림이다. [호드 기본 부품](../../faction-redraw/horde/uhd-parts-dark.png) · [호드 지정 장식](../../faction-redraw/horde/uhd-official-dark.png) · [얼라이언스 기본 부품](../../faction-redraw/alliance/uhd-parts-dark.png) · [얼라이언스 지정 장식](../../faction-redraw/alliance/uhd-official-dark.png)
- 두 진영의 어깨·기둥·가로대·스터드는 각각 자기 해상도의 새 원화에서 가져왔다. 한쪽 원화와 결과의 실제 픽셀을 담은 원배율 비교는 [비교 도구](../../tools/faction_concept_comparison.py)에서 재현할 수 있다. 배경·버튼·채팅 예시는 R219 화면을 이용한 합성이다. 게임 클라이언트에서 장식 층 연결과 글 가독성을 확인하는 일은 Claude 인계에 남는다.
- 공용 배포 검사에서 부품 660장이 모두 규격을 만족했다. 구성 시험은 18/18·8/8, 제품 검사는 테마별 220/220이다. 승인 데빌을 별도 경로에 다시 만들어 배포 부품 54장과 기술 견본 34장이 기존 파일과 바이트까지 일치하는지 대조했다. [배포 대조 결과](../../faction-redraw/delivery-check.json) · [데빌 재현 결과](../../faction-redraw/devil-compatibility.json) · [시험 명령과 실제 출력](../../faction-redraw/work_log.md)

대화 원문 12913행 `2026-11-28T13:23:40.191Z`부터 마감 전까지 실제 사용자 발화는 요청 대장의 R41 한 건이었다. 마감 전 다시 읽은 범위는 마스터 1–256행, 세부계획 1–86행, 요청 대장 1–58행, 직전 데빌 작업 기록 1–160행, R40 보고 1–86행, 이 기록의 기존 1–32행, 두 진영 기술 설명 1–42행과 작업 일지 1–49행, 검수 처리표 1–81행이다. 작업 가지와 최근 다섯 커밋을 확인했고, 직전 대비 줄 수가 줄어든 계획·기록은 없었다. 작업 기준 재확인 범위는 전역 지침 1–153행, 프로젝트 상위 지침 1–80행, 복구 원본 1–98행, 화면 보고 1–87행, 흐름 1–66행, 계획 1–291행, 분업 1–292행이다.

2026-11-28 22:54 한국 시각에 독립 검수 결과를 받았다. 요청 접수 뒤 약 31분으로, 착수 시 예상은 45–90분이었다. 열 관점 검수에서 남은 중대·중간·경미 결함은 각각 0건이다. 두 진영의 외관은 개별 견본으로 확인받고, 게임 안의 표시와 장식 연결은 Claude에게 넘긴다. [독립 검수와 실제 측정](handoffs/theme-redraw/TRIAGE_phase34.2.md)
