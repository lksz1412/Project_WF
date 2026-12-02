# Step 81 review B — undead 02:16 / skyborne 02:19 / skyborne-horde 02:22 (a026e364deb2725e4, ~02:3x +0900), stored by master (condensed)

undead · PASS/PASS · identity yes · 0/0/2 — QHD corner lacks the pointed arch (weak identity at one resolution); surround bottom-edge pattern repeats every 64 px (FHD bright dots x 30+64k on rows 854–855; QHD wavy, reads as twisted rope) → master: fix before showing
skyborne · PASS/PASS · yes · 0/0/0
skyborne-horde · PASS/PASS · yes, clearly different from skyborne · 0/0/1 — deck_crest byte-identical to skyborne (spec §2.4 forbids crest changes → spec-level, decision queue)
Common: hud_parts 0, parts 18/18, run 8/8, all committed theme diffs empty, status strips PASS (contrast ≥ 6.31), verify 758/758 ×3, band line one y, no wedges/dots, no strip seams.
중간 (commit side): ce7412b2's ornaments.json already referenced undead/skyborne ornament TGAs not yet committed. Master: cdf5c24f + 28bd66e3 committed the three themes (first git add aborted on a missing path), then 910f4e87 the remaining records; only devil2's 6 product-path refs remain (staging; Claude's registration).
