# Step 87 brief — Alliance bottom HUD repaint (Codex, gpt-6.3-astra)

Work folder (read inputs, write outputs): `D:\Projects\Project_WF\.claude\worktrees\adoring-hypatia-000557\Claude\results\handoffs\step87\`

## Goal (from the user)
Review the current alliance bottom-HUD image and repaint it so the whole thing reads as ONE continuous piece: no discontinuities, no cut/broken look between pieces, and no steps (단차) between the band, the action-bar surround ring, the shoulders on both sides and the rest of the frame. The user explicitly wants the current discontinuous and stepped look removed.

## Keep the concept
Keep the current alliance concept, palette, materials and ornaments (swords, crest, rivets, shoulders) recognisable. An earlier free redraw was rejected by the user because the original looked better — so this is a careful repair/continuation of today's art, not a new design.

## Inputs (read only)
- `alliance-input/whole-fhd.png`, `whole-qhd.png`, `whole-uhd.png` — today's whole image per preset at the exact canvas size (band + deck + pane backing + surround ring + shoulders + joins + all ornaments).
- `alliance-input/frame-*.png` — frame parts only, for reference.
- `alliance-input/spec.json` — canvas size/origin, openings (chat panes, minimap, Dominos bar 1–3 button rects), ring outer/inner, panels, ornament boxes, keep-out rules.

## Hard rules (the ingest gate rejects the image otherwise)
1. Output size per preset = exactly the input canvas size (the cropped HUD strip: fhd 1920x338, qhd 2560x392, uhd 3840x536 as in spec.json) — NOT full-screen size.
2. Every pixel inside every opening in spec.json (chat panes, minimap, bar 1–3 button rectangles) stays byte-identical to the input.
3. Inside the ring band (ring outer → inner), every pixel that is fully opaque in the input stays fully opaque.
4. Known defect to fix: alliance has a transparent gap between its painted ring and the bar openings — 1 px in fhd/qhd, 2 px in uhd. Close it with ring art right up to the opening edge (without entering the opening).
5. Chat-pane, Dominos and minimap specs must be kept exactly: no art may move, shrink or cover any opening.
6. Same light direction and one material language across the whole image; shoulders must flow into the ring and the band with no seam or height step.

## Output
Write `alliance-output/whole-fhd.png`, `whole-qhd.png`, `whole-uhd.png` (RGBA PNG, exact sizes) plus `alliance-output/NOTES.md` (what you changed and where). Make uhd first, derive qhd/fhd at their exact sizes while still obeying rules 1–5 per preset.

## Limits
Write only inside the `step87` work folder above. Do not touch the repository, the game folder or any other file. No commits. Claude ingests and checks the result.

