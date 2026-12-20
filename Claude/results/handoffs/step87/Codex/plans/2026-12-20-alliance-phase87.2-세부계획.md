# 87.2 · Delivery verification
R3 approved local pixel processing and verification. Use only step87. No game access, deletes or commits.
- [x] 87.2.1 (4–6 min) Describe repairs accurately in alliance-output/NOTES.md. Then create verify_output.py at step87 root, run against the real strips, save exact stdout as alliance-output/verification.txt. Verify full native RGBA, seven named rectangles per preset, 1/1/2 px collar and all of outer minus inner, plus full inner preservation. Fail with nonzero exit.
- [x] 87.2.2 (5–8 min) Independent review against source files, command and saved evidence. Compare input checksums, check paths and sizes of every file and provide complete NOTES.md and verification output.
Gate: 21 unchanged openings, exact native strip sizes, 308128 fully opaque ring pixels including corners, zero gap, and accurate transfer record.
