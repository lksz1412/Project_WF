# Phase 32.3-rev · Step 86 · 작업 A

2026-11-26 16:20 +09:00. 작업본은 codex-hud-redraw-20261126, 복원 기준 f59c85a6이다. 이 작업자가 변경한 제품 입력은 Composition.lua와 36개 deck_crest.tga다. 제작·검증 도구와 연결 시험은 아래 지도에 적었다.

## 수행·판단

기존 원천의 알파 경계를 자르고 기존 종횡비를 유지하여 유효 영역 128·160·224픽셀에 맞췄다. resize한 전체 그림의 좌상에서 가로·세로 각각 round(70%)만 잘라 유지했다. 이 crop을 유효 영역의 우측 하단에 포장한다. crop 후 실루엣 알파 경계를 다시 자르지 않아 투명 픽셀까지 위치 계산에 들어간다. 알파 최대55를 유지한다.

제품 GetPartsPlan은 채팅3의 오른쪽과 아래에서 공통 border를 뺀 안쪽 모서리에 배치한다. 문장이 프레임 픽셀을 덮지 않아 프레임이 온전하게 보인다. 기존 대체 경로 함수는 동일하다. Devil은 기존 무문장이다.

자연 단위는 생성 함수와 문장 파일, 제품 배치와 기존 두 시험, 실제 등록 경로 검증기로 나눴다. 생성 뒤 624개 비문장 부품을 catalogue의 변경 전 SHA와 대조하고 제품 실행 시험으로 이어 갔다. 생성·배치가 한 결과를 이루므로 실행은 36개 생성 후 묶어서 진행했다.

## 영향 지도

사전 지도는 ../brief.md 전문이다. 실제 파일을 읽고 다음 연결을 보강했다.

| 곳 | 유형 | 찾은 방법 | 영향도 | 이유 |
|---|---|---|---|---|
| Composition.lua GetPartsPlan, paintPlacements, Apply | 같은 위치 규칙·호출자·피호출자 | 파일 1–597행 및 deck_crest 검색 | 함께 고침 / 호출 흐름 확인 | 배치 2행만 변경. 원배율 UV와 반환 구조 동일 |
| paint.py crest_part, write_parts, compose_overlay, validate | 생성자·소비자 | 파일 1–643행, crest_part·outer bottom-right 검색 | 함께 고침 | 70% 실 crop과 내측 모서리 합성·픽셀 대조 |
| final_runtime.py runtime, render, verify_sources, verify_zip, main | 읽는 쪽·패키지 검사 | 파일 1–190행, 수정 diff·호출체인 | 함께 고침 | 원천에서 독립적으로 crop을 재구성해 36개 전체 픽셀 및 배치 확인 |
| composition/parts.py optional 및 production 시험 | 잠근 시험 | 파일 1–857행, 두 anchor 식 | 함께 고침 | 기대값을 내측 에지로 갱신하고 17개 시험 실행 |
| hud_parts.py, Crests.lua, geometry.json, Themes/Crests 원천 | 입력 생산·규격 | 도구 1–269행, Crests 1–17행, JSON 키·프리셋 panel/border 추출, 원천 RGBA 읽기 | 확인만 | 동일 원천·canvas·내측 좌표 사용 |
| preview.py composition_harness, draw_onyx | 생성기 연계 | 1–543행 | 확인만 | 실제 Composition→parts.py 진입과 Onyx 표시 |
| catalogue_report.json sha256, crest_crop_revision | 생성된 사본·소비자 | JSON 키·660 SHA·13테마 실제 추출 | 함께 고침 | 36개 현재 SHA와 공통 crop 규칙 기록 |
| artwork의 *_report.json·역사 PNG 및 이전 ZIP | 쌍둥이 사본·기록 | catalogue 함수와 발주 범위 대조 | 영향 없음 | 최초 제작 당시 기록으로 보존. 최신 그림은 final-runtime |

## 실행 출력

36개 생성과 SHA 대조는 저장소 루트에서 아래 명령을 실행했다.

```powershell
@'
import hashlib, importlib.util, json, tempfile
from pathlib import Path
root=Path.cwd(); p=root/'References/codex-appearance/28-devil-structure/tools/paint.py'
spec=importlib.util.spec_from_file_location('crest_paint',p); paint=importlib.util.module_from_spec(spec); spec.loader.exec_module(paint)
report_path=root/'References/codex-appearance/28-devil-structure/artwork/catalogue_report.json'; report=json.loads(report_path.read_text(encoding='utf-8'))
old=report['sha256'].copy(); sources={}
for theme in paint.hud_parts.THEMES:
 if theme=='devil': continue
 for preset in paint.hud_parts.PRESETS:
  size=paint.hud_parts.load_parts()['size'](preset,'deck_crest')
  image,receipt=paint.crest_part(size,theme)
  path=paint.APPEARANCE/'Themes'/theme/'Parts'/preset/'deck_crest.tga'
  data=paint.hud_parts.tga_bytes(image); path.write_bytes(data)
  key=path.relative_to(root).as_posix(); report['sha256'][key]=hashlib.sha256(data).hexdigest(); sources[key]=receipt
assert len(sources)==36
unchanged=[key for key in old if not key.endswith('/deck_crest.tga')]
assert len(unchanged)==624
for key in unchanged: assert hashlib.sha256((root/key).read_bytes()).hexdigest()==old[key],key
report['crest_crop_revision']={'visible_fraction':[.70,.70],'anchor':'chat3 inner bottom-right','sources':sources,'unchanged_required_parts':624}
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PASS generated_crests=36 unchanged_required=624 metadata_hashes=660')
'@ | python -X utf8 -I -
```

판정 · exit 0, generated_crests=36 unchanged_required=624 metadata_hashes=660. 뒤에 중복 receipt 36개를 줄이려고 crest_crop_revision.sources만 제거했다. SHA는 동일하다.

`python -X utf8 -I Collection/tests/composition/parts.py`

판정 · exit 0, lupa=2.8 cases=17 passed=17 failed=0. fallback·원배율·칸막이·Onyx·실제 등록 및 옵션 문장 위치 시험 포함.

```powershell
$out=python -I -c "import tempfile; print(tempfile.mkdtemp(prefix='hud-crest70-'))"
python -X utf8 -I References/codex-appearance/28-devil-structure/tools/final_runtime.py --output $out
Write-Output $out
```

판정 · exit 0, runtime combinations=39 crest corners=36 Onyx gap=0 overlap=0 art hashes=660 preset hashes=3. 출력 PNG 8개. 원 출력은 sandbox Temp의 hud-crest70-a7k653fb다. 36개 각각의 70% crop 전체 픽셀과 실제 내측 경계를 검증했다.

```powershell
@'
import importlib.util, json
from pathlib import Path
p=Path('References/codex-appearance/28-devil-structure/tools/paint.py'); spec=importlib.util.spec_from_file_location('paint',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
b=json.loads((m.REFERENCE/'geometry.json').read_text()); m.validate('horde',b)
'@ | python -X utf8 -I -
```

판정 · exit 0, parts=660 format_errors=0 chat_interiors=9 shared_borders=12 no_stretch=3 round_rivets=3. 호드의 세 해상도 문장 픽셀 일치와 채팅3 합성 알파 최소92·최대128 이하를 확인했다.

Master의 추가 발주에 따라 FHD 개별 13종도 저장한다. 기존 호드 FHD 저장을 재사용하고 다른 12종을 FHD 분기에 저장했다. 출력 count를 20으로 고쳤다. 보고서 키는 verified_art_files다.

```powershell
$out=python -I -c "import tempfile; print(tempfile.mkdtemp(prefix='hud-crest70-individual-'))"
python -X utf8 -I References/codex-appearance/28-devil-structure/tools/final_runtime.py --output $out
(Get-ChildItem -LiteralPath $out -Filter '*.png').Count
Write-Output $out
```

판정 · exit 0, runtime combinations=39 crest corners=36 Onyx gap=0 overlap=0 art hashes=660 preset hashes=3. final PNGs=20 game_observed=False registration_overridden=False. 실제 PNG 개수20. 원 출력과 그림은 sandbox Temp의 hud-crest70-individual-g50k1_gt다.

## 읽은 범위

- 발주문 전문, Phase32.3-rev 세부계획1–7, 요청대장1–9, 사전 brief1–14, master plan 늘 지킬 제약21–32행.
- change-control/SKILL1–23, change_impact_analysis1–65, post_edit_runtime_verification1–46, code_ownership_scope1–83, code_comment_discipline1–41, unit_loop1–73, full_file_read_required1–57, flow_interruption1–66행. unit_loop는 묶음 출력이 잘려 개별 재호출로 전문을 확인했다.
- Composition.lua1–315,316–597. paint.py1–330,331–643. parts.py1–235,236–505,506–857. final_runtime.py1–190과 수정 diff/호출체인. hud_parts.py1–240,241–269. preview.py1–210,211–410,411–543. Crests.lua1–17행.
- JSON은 데이터 예외로 catalogue 키·13테마·660SHA 및 geometry 키·3프리셋 chat3 inner/outer/border·source path를 추출했다. 원천11개 TGA는 생성과 독립 검증에서 실제 알파 경계 및 RGBA 픽셀을 읽었다.

## 이어받을 상태

제품 코드와 36개 문장은 master에게 빌드 준비 완료로 전달했다. 공식 빌드·최종 ZIP 바이트 검증·최종 미리보기·독립 검수는 master 단계다. 게임 안 필터링과 글 가독성은 미검증이다. 결정 대기 항목은 없다. 이 작업자의 commit·push·설치·원천 수정은 없다. work_log 첫 작성 시 중첩 PowerShell here-string 구문 오류가 발생했으나 파일에 쓰기 전에 parser에서 멈췄고 apply_patch로 기록을 생성했다.
