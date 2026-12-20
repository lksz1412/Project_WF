# 87.2.1 delivery checks

Read step87/brief.md 1-29, alliance-input/spec.json 1-821, 2026-12-20-alliance-plan.md 1-123, phase87.2 detailed plan 1-5, REQUEST_LEDGER_phase87.2.md 1-7, handoffs/alliance/brief.md 1-18, TRIAGE_phase87.2.md 1-4, iter_2/work_log.md 1-22 and repaint.py 1-382. Read feedback_full_file_read_required.md 1-57, feedback_code_comment_discipline.md 1-41 and feedback_post_edit_runtime_verification.md 1-46. Viewed all six input images and three output strips in full.

| Unit | Input and result |
|---|---|
| Notes | Checked both inherited UHD flecks against adjacent pixels with `python -B -` in PowerShell 7. Created alliance-output/NOTES.md, then verify_output.py. No image edits or game test. |
| Verification | The standalone verifier reads the spec and native strips from its own directory. Ran `python -B verify_output.py` via subprocess.run with stdout captured as bytes. Exit 0. Wrote those bytes to alliance-output/verification.txt and compared all 736 bytes with stdout. |
| Review | Read NOTES.md 1-9, verify_output.py 1-106 and verification.txt 1-7. All 21 openings and the full bar interiors including separators were identical. All 308128 ring pixels were opaque, including corners and the 1/1/2 px collars. |
| Record | An encoding error left this new log empty. Confirmed zero bytes and appended ASCII text. |
| Follow-up | Expanded NOTES.md to cover the rail gradient, original grain, divider feet, vertical seam pixels and bottom edge. Checked lines 1-11 against rail() and lower() in repaint.py and the repair log. Images, verifier and transcript unchanged. |
