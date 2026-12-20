# 87.2-rev · R399
- [x] 87.2.3 (10–15 min) Compare reference shapes, inputs and old render. Revise only the two sword ornaments and attachment transitions at UHD first, derive QHD and FHD including optical simplification. Use local Python, no reference sampling. Each side shows the two uneven blades separated by open air, recognizable crescent throat and engraved steel. Match lighting. Compare before/after against the preserved ZIP.
- [x] 87.2.4 (3–6 min) Append the requested heading and provenance to NOTES, run unchanged verify_output.py against all revised files, record exact stdout and independent review. Report actual model, changed file sizes, stdout and appended section only.

| Location | Dependency and search | Action | Reason |
|---|---|---|---|
| sword-refs/ | SOURCE and both images, complete inventory | View only | Shape, no sampled reference pixels or unverified attribution |
| brief.md, spec, six inputs, iter_2/repaint.py | Prior renderer and coordinate source, text and path search | Check only | Origin, input provenance and bounds |
| alliance-output/whole-*.png | Original strip set preserved in iter_4/before.zip | Update | Replace paired single blades with hand-drawn split motif |
| iter_4/swords.py | Python renderer, no prior script in this folder | Create | Use previous repaired canvas, no shots or masks from refs |
| NOTES.md | Historical prefix in ZIP | Append | New section supersedes previous sword geometry only |
| verify_output.py and verification.txt | Complete script and prior output read, no other in-scope verifier or duplicate | Run unchanged, compare transcript | Recheck alpha including collar, RGBA for 21 openings and inner preservation |
| Records | Plan, ledger, existing handoff, previous results | Update current, preserve prior | Execute user feedback as a revision |

No game access, commits, deletion, or out-of-folder writes. All roles gpt-6.3-astra. P4 and P5 10 rounds including adversarial checks. Inspect at native scale and enlarged. Require distinct upper point, longer lower point, curved root, legible engraving and clean attachment without seams.

## R5 · Correction overrides the earlier R399 geometry and append rule
- [x] 87.2.5 (8–12 min) Treat both ends as one level reference divided lengthwise through the grip axis. Left shows only the upper, shorter, notched half pointed left. Right shows only the lower, longer engraved half with gold hook, pointed right. Same scale, illumination and placement. Tuck pommel and grip under the frame. Render UHD first and derive QHD and FHD. Do not copy reference pixels.
- [x] 87.2.6 (3–5 min) Replace the mirror, paired-blades and old FHD sword descriptions with one short Sword section. Include kingship, both origins and revised placement. Rerun the original verifier and independently review.

| Area | Search and dependency | Decision | Reason |
|---|---|---|---|
| SOURCE, both references, input strips and prior rendering | Full inspection and sword/filename search | Check only | Shape and surface, fixed canvas, common scale |
| Three current output images, NOTES | Backed up in iter_5/before.zip and byte-compared | Update | R5 supersedes prior twin emblems and attribution |
| iter_5/halves.py | New producer, explicit Python command only | Create | Draw complementary shapes. No other callers. |
| verify_output.py, spec, verification.txt | Existing consumer and saved gate | Run and compare | Enforce all openings and opaque rectangular bands |
| Logs and previous versions | Prior history, no duplicate active target | Preserve and add revision records | Keep old evidence. No effect on other parts. |
