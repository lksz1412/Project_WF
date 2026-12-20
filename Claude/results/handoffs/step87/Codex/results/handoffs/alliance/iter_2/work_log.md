# Alliance frame repair

Full reads at entry covered brief.md 1–29, spec.json 1–821 (presets, rectangles, panel and ornament coordinates), 2026-12-20-alliance-plan.md 1–125, 87.1 detailed plan 1–5, REQUEST_LEDGER_phase87.1.md 1–7, TRIAGE_phase87.1.md 1–4, feedback_full_file_read_required.md 1–57, feedback_unit_loop.md 1–73 and visual-design SKILL.md 1–97, core_principles.md 1–143, accessibility.md 1–115, verification.md 1–50. Viewed all three complete whole images and all three frame references. Checked magnified joints and sampled channel profiles in memory with PowerShell 7 and python -B.

| Unit | Impact and action | Dependencies and checks |
|---|---|---|
| Mask coordinates | Subtract canvas origin once from half-open screen rectangles | Read-only spec and whole images. Preserve all seven openings, crest and entire ring interior. |
| Shoulder and rail | Replace the interrupted left silhouette from intact right art, turn bevels through both pillars, clear doubled inlay, unify weathered lower lip | UHD feeds two smaller fits. Include all outer corner pixels. Keep the end engravings. |
| Panel intersections | Smooth divider feet, stray seam pixels, corner flecks and penultimate status row | Native openings bound each change. Preserve four divider axes and the native lower texture. |
| Consumer | Three named RGBA strips only in alliance-output | Search for output names and ring keys found brief.md and spec.json. No existing outputs or additional local parsers to change. Master handles independent checks and ingest notes. |

## Repaint and inspection

- Read and checked the generation source across repaint.py 1–382. Ran `python -B Codex/results/handoffs/alliance/iter_2/repaint.py uhd` first. Adjusted the mirrored right blade's light, carried the silver highlight around a tangent saddle, modeled an open arch with radiused feet, sampled original worn steel for the cast corners, and extended the dark recess to each opening edge. Replaced the extra bright row with the recess and continued the frame's gold lip across the lower rail. Smoothed divider ends, end flecks, stray vertical lines and the fine dark status edge.
- Ran `python -B Codex/results/handoffs/alliance/iter_2/repaint.py qhd fhd` from the saved UHD. Fitted individual spans between native opening edges. QHD uses 218-pixel shoulders. FHD uses a tapered fit of the first 94 UHD shoulder pixels into 24 pixels and the blade into the remaining 23. A crop of only the first 94 pixels would lose the tip and scroll. Preserved one engraved curl and the native small streaks. Corrected a one-pixel antialiasing spill into the FHD pillar caught by an in-memory trial before saving.
- Each save checked the canvas, all seven rectangles, the full ring interior including separators, complete rectangular band opacity, and exact equality after decoding. Reviewed complete outputs at native scale on dark and light backgrounds and enlarged both junctions, all four divider heads and feet, and lower frame details. The dark status edge's red channel spans 21–27, 19–25 and 19–24 at the 1st–99th percentiles. No game test.

| Preset | Width × height | Ring pixels at alpha 255 | Repaired nonopaque samples | Bytes |
|---|---:|---:|---:|---:|
| UHD | 3840 × 536 | 172816 | 12414 | 419159 |
| QHD | 2560 × 392 | 82840 | 4432 | 311426 |
| FHD | 1920 × 338 | 52472 | 3780 | 206643 |
