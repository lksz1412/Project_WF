# 테마 다시 그리기 기준 파일 목록 — 구획 = 9313a13a · 컨셉 = 477eb062

사용자 판정(R266): **9313a13a 구획 규격 준수 우수 · 477eb062 컨셉 우수.** 새 그림은 9313a13a 의 구획·두께·부품 규격을 그대로 지키고, 겉모양(종족 컨셉·재질·장식)은 477eb062 의 종족 원화를 따른다.

경로는 모두 이 작업 폴더의 실제 파일이다(작업 가지 `claude/adoring-hypatia-000557`).

## 1. 구획 규격 — 9313a13a (Codex 가지 `codex/hud-redraw-20261126` · 우리 가지 합침 커밋 `893b1999`)

- 지금 가지의 테마 폴더: 9313a13a 와 같음 · `hud_parts.py`: 같음 · `Composition.lua`: 다름(뒤에 Claude 가 파일 ID 한 줄을 고침 — 구획 규격과 무관)

### 1-1. 규격을 정하는 코드·도구·좌표

- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/DevilForever_Appearance/Composition.lua` — PART_SIZES · REQUIRED_PARTS · PARTS_SHIPPED · 부품 배치
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/tools/hud_parts.py` — 부품 규격 검사(`--check`)
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/geometry.json` — 해상도별 구획 좌표 · 칸 사각형 · 단축바 둘레
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/index.md` — 구획 표 · 테두리 6/8/12 · 칸막이 14/18/26 · 칸막이 중심 x
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/artwork/index.md` — 부품 13종 × 3 해상도 설명
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/final-runtime/index.md` — 실행 합성 설명
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/CLAUDE_REVIEW.md` — Claude 검수 메모(실제 상태 · 지난 판 흠)
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/tools/paint.py` — 부품 그리기 도구
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/tools/preview.py` — 구획 미리보기 도구
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/tools/final_runtime.py` — 제품 배치 실행 합성 도구
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/!DevilForever_Core/Presets/fhd.lua` — 1920×1080 단축바·채팅·미니맵 위치
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/!DevilForever_Core/Presets/qhd.lua` — 2560×1440
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/!DevilForever_Core/Presets/uhd.lua` — 3840×2160
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-27-hud-parts.md` — 부품 규격 발주문
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-28-devil-structure.md` — 구획 발주문
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/codex-briefs/appearance-29-theme-decoration.md` — 장식 층 발주문(자리·금지 구역·검사)

### 1-2. 구획 미리보기 (9313a13a)

- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/final-runtime/themes_13.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/layout_fhd.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/layout_qhd.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/layout_uhd.png`
- 테마별: `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/final-runtime/<테마>_fhd_light.png` · `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/28-devil-structure/artwork/<테마>_<fhd|qhd|uhd>_<light|dark>[_bottom].png`

### 1-3. 부품 그림 (해상도마다 17개 · 13 테마 × 3 해상도 · devil 은 deck_crest 없음)

경로 꼴: `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/DevilForever_Appearance/Themes/<테마>/Parts/<fhd|qhd|uhd>/<부품>.tga`

부품: `band_cap_left.tga` · `band_cap_right.tga` · `band_fill.tga` · `deck_cap_left.tga` · `deck_cap_right.tga` · `deck_crest.tga` · `deck_fill.tga` · `deck_joint.tga` · `rivet.tga` · `surround_corner_bl.tga` · `surround_corner_br.tga` · `surround_corner_tl.tga` · `surround_corner_tr.tga` · `surround_edge_bottom.tga` · `surround_edge_left.tga` · `surround_edge_right.tga` · `surround_edge_top.tga`

## 2. 컨셉 — 477eb062 (Codex Phase 22·24, 11-20)

- 지금 가지의 `References/codex-appearance/22`·`24`: 477eb062 와 같음

### 2-1. 종족 원화 13종 (컨셉의 원본)

- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/devil-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/alliance-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/horde-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/human-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/dwarf-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/gnome-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/nightelf-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/orc-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/tauren-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/troll-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/undead-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/skyborne-whole.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/skyborne-horde-whole.png`
- 그릴 때 쓴 지시문: `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/22/racial-masters/prompts.md`

### 2-2. 원화로 만든 화면 목업 (13종 × 3 해상도 = 39장)

경로 꼴: `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/screens/<fhd|qhd|uhd>-<테마>.png` · 설명 `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/index.md`

- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/orc-troll-forsaken.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/alliance-races.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/tauren-skyborne.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/faction-and-devil.png`
- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/References/codex-appearance/24/racial-appearance/nightelf-detail.png`

### 2-3. 그때 게임에 넣은 그림 (컨셉 참고용 · 세 해상도 모두 2048×256 / 2048×512 한 벌을 늘려 써 나사가 찌그러짐 — 규격은 1절)

경로 꼴: `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/DevilForever_Appearance/Themes/<테마>/Composition/<fhd|qhd|uhd>_<top|deck|deck_reviewed>.tga` · 문양 `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Collection/AddOns/DevilForever_Appearance/Themes/Crests/<테마>.tga`

## 3. 오크 기준 모음

- `D:/Projects/Project_WF/.claude/worktrees/adoring-hypatia-000557/Claude/results/handoffs/phase27/orc-history/` (`index.md` 에 커밋·원본 경로·크기)
