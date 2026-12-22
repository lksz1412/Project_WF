# Step 112 — Threat input contract and impact map

## Done
Work branch fast-forwarded to `b782e47f`. Input contract, stage rules, drawing path and test list written in `handoffs/phase38/brief.md`.

## Basis
Master plan read whole. API documents: threat, secret predicate, StatusBar, frame, region, font string entries. Layout.lua 1-345 whole, Details_TinyThreat.lua up to its options table, Details core/plugins.lua 1-about 400 and plugins_raid.lua 40-240, Core.lua 1-348, install.json whole. Source ranges are listed in the master plan.
Threat unit: ThreatClassic2 (core.lua:695) and NKThreat (Display.lua:2660) both divide by 100, so the meter does too. Tiny Threat does not divide on Forever, because IsTimewalkWoW is false there (Details fw.lua:168).

| Place | Effect | Reason |
|---|---|---|
| DevilForever_DetailsLayout/Layout.lua, tests/detailslayout | change in 118 | puts the threat plugin in window 2 |
| install.json, tools/extract.py | change in 118 | hand-kept addon lists |
| manifest, Registry.lua | regenerate in 118 | generated |
| feature-map.md, tests/core, tests/layoutv2, tests/install/verify_archives.py | check in 118 | name the layout or the folder list |
| Installer/ReleaseCatalog.json | check only | installer is on hold |
| Details, Details_TinyThreat | none | not changed |

## Files
Phase 38.1 detail plan, brief, this file, request ledger, master plan state.

## Gate
Contract table has no empty cell. No code yet.

## Next
Step 113. 2026-12-22T09:11:45+09:00
