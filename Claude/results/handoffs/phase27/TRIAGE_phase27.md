# Review findings triage — Phase 27

## Already decided (carried into every later brief)

- Theme switcher art is made by Claude with code (Allura glyphs + gold gradient, outline, shadow), not by Codex (R152–R154).
- Arrow fallback blanks the four attached texture objects with `SetTexture(nil)` instead of `ClearNormalTexture` — the client's accepted call is not confirmed offline (work A decision, Step 51).
- Two animation groups (image, text) keep the existing test contract `text.animation` (work A decision, Step 51).
- `patches.py` / `build.py` are run on this PC through a scratch wrapper that sets `os.devnull = "/dev/null"`; the tools are not changed in Phase 27 (pre-existing Windows issue at `Collection/tools/patches.py:140`, outside scope).

## Step 51 review (2026-11-24 20:39, audit_log-51.md)

Result: 중대 0 · 중간 0 · 경미 4. Master checked the quoted lines `ThemeSwitcher.lua:159–161` (BLEND highlight) and `:228–231` (login in combat) against the file: quotes match. No fix round; the unit ends.

| # | Grade (confirmed) | Finding | Decision |
|---|---|---|---|
| 1 | minor | Pushed image is mostly covered by the hover image while pressing (brief §1 + §2-1 combination) | List for final report; Step 53 screen check looks at it |
| 2 | minor | Login-in-combat dim is not visible because the panel shows only after combat | List; spec line kept |
| 3 | minor | Outline touches the top/bottom edge of the name draw area; prev/next shadow not mirrored | List |
| 4 | minor | work_log says Skin.lua full read; reviewer checked grep lines only | Record only |

## Step 52 review (2026-11-24 20:52, audit_log-52.md)

Result: 중대 0 · 중간 3 · 경미 5. Master checked each quote against the files:
- M1 confirmed: `phase27-game-check.md:33` formula uses `f:GetBottom()` (distance from the screen bottom); `Presets/fhd.lua:272` `["anchor"]="BOTTOMRIGHT"…["PosY"]=776`; `Grid2/GridLayout.lua:882` `local y = (a:find("BOTTOM") and f:GetBottom()*s)`; the expected 304/452/762 and 347/541/904 are measured from the screen top (1080−776 = 304).
- M2 confirmed: `install_local.ps1:178` mirror per folder, `:187` post-copy compare, `:199–201` catch prints one ERROR line only — a failure after the first mirror leaves a half-installed game without saying so or printing the restore commands.
- M3 confirmed: `Presets.lua:304–306` clears edit values on preset restore and `:323–327` rewrites addon values after `/dfp go`, so the check list's "go back to the original preset" (`phase27-game-check.md:4`, `:38`, `:70`) overwrites user settings.

Impact map (master):

| Place | Effect | Reason |
|---|---|---|
| `phase27-game-check.md:33` measure formula | fix | M1 — measure from the screen top (screen height − bottom) so it matches 304/452/762 · 347/541/904 |
| `phase27-game-check.md:38` and any other line that compares a "물리 px" y value | fix (check all) | same basis as :33 |
| `install_local.ps1:165–201` (mirror loop, post-copy compare, catch) | fix | M2 — once a game write has started, a failure must print that the game folder is partly changed, the backup path and the exact restore commands, and exit 1 |
| `install_local.ps1:29–32` help restore text, `phase27-game-check.md:13` restore lines | check only | must stay equal to the new failure message |
| `phase27-game-check.md:4`, `:38`, `:70` (and any other "되돌린다" after `/dfp preset`/`/dfp go`/`/pb4`/`/q3`/Grid2 option changes) | fix | M3 — say these steps rewrite settings in WTF; the way back is: close the game and copy the §0 WTF backup back (the install does not touch WTF, so this returns every setting to the state before the check) |
| `phase26-step47-check.md` | no effect (record) | older brief, numbers are right; it has no formula |

Minor 1–5: list for the final report, not fixed.

Already decided: the release folder set (incl. Hekili) is installed unchanged — R153 excludes Hekili work, not the Hekili folders (work A DQ2, reviewer agrees).

### Step 52 re-check (2026-11-24 20:57, audit_log-52-recheck.md)

중대 0 · 중간 0 · 경미 2 (list). M1–M3 closed. Record note: the Grid2 PosY line is `Presets/fhd.lua:730`; the ":272" above came from the reviewer's numbering slip (this triage section is a record and stays as written).
Fix round decisions (work A): measure from the screen top `h − GetBottom()·scale / PixelUtil.GetPixelToUIUnitFactor()`; restore text built by one function `Get-RestoreText` for help and failure output.

## Step 58 — user check R158 (diagnosis iter_2/diag-58.md)

Master checked: ThemeSwitcher.lua:81–82 SetText before SetFont (:197) + BugGrabber "Font not set" → confirmed. SexyMap.lua:211 stack in BugGrabber → confirmed. V2.lua:100–112 focus x = xPlayer+w+timerGap → confirmed not centred.
Already decided (with reason): Grid2 above the quest tracker (R158 latest user words supersede R148) · square cells 44/58/88 · V2 folded into base presets, names kept (Composition/switcher/Party depend on names) · focus centred, symmetric gaps · one aura table for player/target/focus, focus own layout (pets unchanged — user) · target-pet chain added · HUD art fixed in code first, bar surrounds above Onyx · switcher SetText moved into apply() · SexyMap error fixed in our file.

## Step 58 review 1 (B, a2531127) — 중대 0 · 중간 1 · 경미 5
- M1 check list x formula mixes UIParent units and Grid2 frame units (`phase27-game-check.md:33`, `GridLayout.lua:880` rule) → master: confirmed by the quoted lines; fix together with round 2.
- Minor 1–5 → list for the final report (comments in fhd/V2.lua, "/dfp go" hint before auto reload, count==0 placement, FUF Quartz V2 copy unverified).

## Step 58 re-check (B, 5389bbf9) — 중대 0 · 중간 0 · 경미 2
- M1 + R160 items 1–3 confirmed fixed. Minor: check list :38 still says square cells for both New and Old; Old profile keeps dfLayoutRevision=2 (harmless now) → final report list.

## Step 58 round 3 (HUD art) — stopped by A before any change
- Art is hand-painted per theme (13 × 3 sizes × top/deck = 78 pictures), no repeatable strips; all sizes are stretched (deck 2.24/2.58/2.89 : 1), so no correct-aspect source to cut; bar surround is part of the painted band. Options a new art / b hand cut table / c keep → user decision (asked 2026-11-25).

## Step 59 review (B, 7797ed71) — 중대 0 · 중간 1 · 경미 4
- M1 ring does not follow a bar dragged in Dominos config: drag end calls `owner:StopMovingOrSizing()` / `owner:Stick()` / `owner:UpdateWatched()` (Dominos_Config/overlay/dragFrame.lua:311–313); hooked list `BAR_METHODS` (Composition.lua:64–65) has none of them → master confirmed. Impact map: Composition.lua BAR_METHODS + hook (fix) · tests/composition/parts.py (add drag case) · appearance-27-hud-parts.md §2/§4-4 (check only — promise stays true after fix).
- Minor 1–4 (fade not followed, readBounds call order, ring paint failure keeps parts, tail bar empty slots inside ring) → final report list.

## Step 60 review (code ③, 3 rounds) — 2026-11-25

Report: same B, critical 0 · medium 1 · minor 4. Master checked the quoted lines in `Collection/AddOns/Chattynator/Skins/Main.lua:20–31,55–62` and `Skins/DevilForever.lua:191–193`.

| Finding | Master verdict | Fix (what · why) |
|---|---|---|
| M1 — `RegisterSkin(..., true)` auto-enables Devil skin for profiles that already used Chattynator (`Skins/Main.lua:23–31` sets CURRENT_SKIN when `disabled_skins[key]` is absent) | Confirmed. Conflicts with "Devil skin default only on first run" and with the seed's "kept" rule. Skin changes apply only at PLAYER_LOGIN (`Skins/Main.lua:42–52`; live switch commented out :63–72), so the decision must be made before `Skins.Initialize` | Same A: auto-enable only when the profile is untouched by the same rule the seed uses, decided before `Skins.Initialize` so the first session already shows it; a used profile keeps its skin. Why: keep user choices (R167 seed rule) |
| Docs/lists outside the first scope (A's open questions): `Collection/install/설치안내.md:54`, `Collection/data/feature-map.md` describe the native chat; `tests/install/verify_archives.py` must-ship list lacks Chattynator; Prat-3.0 still "start" for Phase 4 in `extract.py` | Impact map 함께 고침 (user-facing text and release checks must match what ships) | Same A in the same change; Prat → comparison so the registry names Chattynator as the chat start addon |
| minor 1–4 (combat re-seed skips layout follow; no retry when bridge not ready; per-character DB vs account profile; early return before unregister) | Minor → final report list | not fixed |

Already decided (carry to next briefs): window split R167; system/loot/money/errors in window 1; storage off on seed; seed once per Chattynator profile; never overwrite user changes; Prat not shipped.

## Step 61 review (code ③, 3 rounds) — 2026-11-25

Report: same B, critical 0 · medium 1 · minor 2. Master checked `Presets/V2.lua:195–222`.

| Finding | Master verdict | Fix (what · why) |
|---|---|---|
| M1 — `profileState` reads a profile without `dfLayoutV2` (never written by the collection) as "Old, revision 0", so the first-login re-apply overwrites a user's own PitBull4 profile with the Old preset (`V2.lua:202–204`, used at :210–217) | Confirmed. R185 means "re-apply the New/Old the profile already uses"; a profile the collection never wrote has none; earlier rule keeps such profiles ("existing settings kept") | Same A: re-apply only when `dfLayoutV2` is a boolean (collection-written profile); test case for a foreign profile (no flag) → nothing; fix the test that locked the old behaviour |
| minor 1 (tried mark set before Restore), minor 2 (ReloadUI from timer without hardware input unverified) | Minor → final report | not fixed |

Already decided (carry): R175 over R173 for the tab row; re-apply also resets Quartz bar spots and Grid2 cells of the active version (development overwrite, R162).

## Step 62 review (code ③, 3 rounds) — 2026-11-25

Report: same B, critical 0 · medium 1 · minor 2. Master checked `Presets/V2.lua:253`, `ThemeSwitcher.lua:254–260`, check list :70, :115–116.

| Finding | Master verdict | Fix (what · why) |
|---|---|---|
| M1 — first-login notice says pressing the status strip version switch applies the reserved re-apply; for an Old profile the switch (shows Old while the revision is old) cancels the `-v1` reservation and applies New | Confirmed. The notice sends an Old user to the wrong version | Same A: notice and check list name only `/dfp go` for applying the reservation (the switch stays as a normal "go to the other version" control, still never blocked) |
| minor 1 (refit also moves a window dragged under an old rule — accepted default, R188), minor 2 (IME refresh only once per session; principle unverified) | Minor → final report | not fixed |

Re-check: text-only fix (notice and check list wording); master confirmed `V2.lua:252` and no remaining "버전 전환(New/Old)을 누르면" in V2.lua or the check list (word-level change, master check per §3).

## Step 63 review (code ③, 3 rounds) — 2026-11-25

Report: same B, critical 0 · medium 1 · minor 2. Master checked `Presets.lua:691–695, 765`.

| Finding | Master verdict | Fix (what · why) |
|---|---|---|
| M1 — the deferred Dominos/Grid2 part (`layoutRevision.due`) survives a user request made in between (New/Old switch, `/dfp preset`+go): ready step takes the user's request first (`if not request and type(due)…` :693), `due` is cleared only at :695 (unregistered name) and :765 (auto request finishing), so a later load writes the old version's Dominos/Grid2 values over the user's choice | Confirmed. A user's explicit request must supersede the automatic catch-up | Same A: when a non-auto request is taken (or written) the pending `due` is dropped; test: catch-up → switch to Old → next loads keep Old in all four targets |
| minor 1 (catch-up reads only `profiles.Default`, not the character's `profileKeys`), minor 2 (Quartz off → its share not caught up later) | Minor → final report | not fixed |

## Step 64 (Musca) + Step 69 — master decisions before review (2026-11-26 08:22 +0900)

| Item | Decision | Why (intent) |
|---|---|---|
| Details windows dragged by the user after Step 68 | Moved once to the R235 stack (collection-made windows only); user-created windows stay alone | R235 names the new spot explicitly; the "user-moved stays" rule protects choices the user did not revise |
| fhd stack best fit (two ~37 px bodies above the bar row) | Accepted default; final report | the R235 rule leaves no taller space on fhd |
| Stack overlaps the right theme ornament (all presets) | Accepted; final report | the user's rule puts the stack there |
| Chat height (R234) | No code change; evidence = saved windows fit the inner rect, remaining mismatch is theme art without the structure border (Codex redraw); check list §17 | work_log-60 "Step 69" (b) |
| Musca version | 1.21.0 (approved) shipped; 1.22.0 exists — final report | R232 approval named 1.21.0 |
| `WeakAurasSaved` in /dfp save/restore | Not included (A default); final report | account-wide aura data; user choice |

## Step 73 — Codex 13 themes review (review B a026e364deb2725e4, P4 ③ 10 rounds) — master triage 2026-11-26

Report: `iter_5/audit_log-73.md` (C0 · M4 · m6). No work A in this step: the art and code belong to Codex's branch (read only, not merged); confirmed findings go to the user and, if the user says so, to Codex.

| No. | Finding | Master check (original text / rerun) | Decision |
|---|---|---|---|
| M1 | Codex docs say the registration table is filled only in the test runtime / 3-px gap / crest in the centre, but HEAD code ships all 13×3 parts, corner crest, 0-px surround | `artwork/index.md:37` quoted line confirmed; `Composition.lua:57-68` fills `PARTS_SHIPPED` for 13 themes | confirmed 중간 — docs stale; installing this branch changes the screen |
| M2 | Chat panel top border opaque 12/16/24 px, not 6/8/12 | rerun: `artwork/horde_fhd_overlay.png` x=100 alpha runs `(853,866,255)…(1046,1052,255)`; `devil_uhd_overlay.png` `(1808,1832,255)…(2112,2124,255)`; cause lines `paint.py:281`, `:303` confirmed | confirmed 중간 — art against R216–R218 / brief 28 §8 (or docs, if intended — user/Codex to decide) |
| M3 | Codex changed Composition.lua beyond `PARTS_SHIPPED` (new `C_Timer.After`, `hooksecurefunc` on Masque Normal regions, Onyx detection, margin) | `git diff ff6d38d5..9313a13a -- Composition.lua`: 94+/14−, `C_Timer.After` and `hooksecurefunc(normal, method, …)` lines present | confirmed 중간 — out of brief scope; needs Claude code review before any merge |
| M4 | "Onyx 0 px" stated as fact; `gap_px` is a constant list, check is circular model | `final_runtime.py:183` `"gap_px": [0] * 4, "overlap_px": [0] * 4` confirmed | confirmed 중간 — game check item stays open |

Minor 1–6: listed in the report; to final report.

## Step 76 — take over Codex HUD branch (work A a43427c3c098f28e3, review B a2416c4f78dd10923, P1 code ②) — master triage 2026-11-26

Report: `iter_5/audit_log-76.md` (C0 · M1 · m4). Work A changed no code (reading found no defect); review B found none in code.

| No. | Finding | Master check | Decision |
|---|---|---|---|
| M1 | CLAUDE_REVIEW.md:51, :71 cite 「19절 (c)」「(d)」 but §19 bullets have no letters | `grep -c "([a-f])" phase27-game-check.md` = 0; lines 51/71 quoted confirmed | confirmed; plain wording fix by master (label → bullet name 「단축바 1–3 둘레 틀」, 「상태띠 글자」 · bullets at :179, :180) · what/why: point to the bullet by its own title so the reader opens the right item · no re-check needed (word substitution) |

Minor 1–4 → final report. Already decided (added): Codex index files stay as Codex wrote them; Claude's note beside them is the correction (R252).

## Step 77 — Codex decoration brief (work A a2a415ded67a80c0c, review B a2416c4f78dd10923, P5 ②) — master triage 2026-11-26 20:05

Report: `iter_5/audit_log-77.md` (C1 · M2 · m2). Master checked brief :52, :86 and `paint.py:14`, :383, :626, :633 — quotes match.

| No. | Finding | Decision (what · why) |
|---|---|---|
| C1 | alpha frozen for every part except `band_cap_*` → no room for the old ornaments (sizes ~90–160 px) | confirmed 중대. Fix: add an optional per-theme **ornament layer** — new TGA parts Codex draws freely (shape, alpha) at named anchors (screen left/right end, each divider top and foot, chat/minimap panel outer corners), size limits per resolution, may overhang the band body and borders, must not cover chat message areas, bar-surround inner rect, minimap inner rect or the status text row; frame parts keep their alpha. Placement code = Claude after Codex returns (R162). Why: user wants decoration back (R252 ③) while the structure stays fixed |
| M2a | band body above the bars closed | confirmed. Fix: allow sparse trim in the band body outside the bar surround, most of the body stays see-through (default ≥ 75 % alpha 0 — R252 ② 「비치는게 더 좋다」); user may change (final report) |
| M2b | status zone RGB frozen | confirmed. Fix: colour-only motifs allowed in the α162 zone, alpha unchanged, low contrast so status text stays readable (game check §19) |
| M3 | copied tools need `geometry.json` (and `catalogue_report.json`) in the 29 folder | confirmed. Fix: brief tells Codex to copy those two files from 28 into 29 as frozen inputs before running; 28 folder untouched |

Minor 1–2 → final report (not fixed). Same work A fixes all in one change; same review B re-checks changed units.

### Step 77 re-check 1 (20:18) — C0 · M1 · m3 (report in chat transcript; N1 skyborne-horde §4 row :132 does not fit; minor: per-pixel diff needs old TGA, luminance pixel set, manifest path base)
- N1 confirmed by master (anchor boxes vs action inner rect numbers quoted in report). Decision: keep action-inner forbidden rect; rewrite only that §4 row (same A, fix round 2). Trend C+M: 3 → 1.

### Step 77 re-check 2 (20:24) — C0 · M0 · m1 (y 850–856 hidden under the surround ring — minor, final report). Converged: C+M 3 → 1 → 0.

## Step 72 — aura order + dispel border (review B a2416c4f78dd10923 in this session, P1 code ②) — master triage 2026-11-26 20:40

Report: `iter_5/audit_log-72.md` (C1 · M0 · m3). Master checked `Update.lua:214-218`, `:869-885` and `Forever.lua:6`, `:244-275` — quotes match; debuffs on Forever always go to the native container (no restriction check), the highlight filter runs only in `update_auras` / the disabled-debuff iterator.

| No. | Finding | Decision (what · why) |
|---|---|---|
| C1 | dispel border never shows on Forever: native debuff path skips `HighlightFilter` | confirmed 중대. Fix by work A (this session's A2 a43427c3c098f28e3 — the Step 72 A ended with the old session): make R247 work on Forever. Default approach: after the native debuff update, when `db.highlight` is on and the unit's aura data is readable, run the highlight over the readable debuffs (`HighlightFilterIterator` or equivalent); in the restricted (secret combat) state, use a secret-safe path only if the client/Forever code shows one (find it in the Forever code / PitBull4 Forever.lua / Blizzard API files in References); otherwise keep the last readable result or clear it — say which and why. Tests that run the path (not only stored values). Check list §18 and `feature-map.md:47` say exactly what works (in/out of combat). Why: R247 「디버프는 해제가능한것만 그렇게 띄워주면」 must be delivered on the target client |

Minor 1–3 → final report. Already decided (added): Step 72 aura order, catch-up, HideBlizzard `aura` stand (no defect found).

### Step 72 re-check 1 (20:58) — C0 · M1 · m2 (report kept in the session transcript; core quoted here)
- M1: in-combat ring is created/configured only while restricted (`Forever.lua:423-426` gate, then container/group/anchors/restyle), but ForeverUnitFrames — the cited evidence — says 「its anchors are set out of combat … Containers are made and configured out of combat only」 (`Forever_Unit_Frames-0.65.2/ForeverUnitFrames/Elements/Dispel.lua:20-22`) and 「Refused while auras are secret (the buttons lock): tried again after combat」 (`:174-175`). Master checked both quotes. Confirmed 중간 (tier 추정 — client behaviour from another addon's comment).
- Decision: same work A prepares the ring out of combat (container, group, anchors, texture styled while readable; in combat only SetUnit/Show/SetEnabled if those are allowed by the same evidence — else prepared and shown out of combat with the client toggling by aura); retry after combat when a restyle was refused; no per-update forced reconfigure while restricted; calls that may be protected in combat guarded. Test: a stub that refuses anchor/style calls while restricted. 함께 고침: `설치안내.md:66` and `feature-map.md:47` must not state the in-combat border as a fact (unverified in game) — minor 1 folded in as a map place. Minor 2 → final report. Trend C+M: 1 → 1 (same finding area, different cause — not oscillation: the first was "no path", this is "path set up at the wrong time").

### Step 72 re-check 2 (21:20) — C0 · M0 · m2 (filter or highlight changed during combat: ring stays until combat ends, possible second border — minor, final report). Converged: C+M 1 → 1 → 0.

## Step 78 — aura arrangement survey (A1 ad62bc1f0db2dac97, review B a2416c4f78dd10923, P5 ②) — 2026-11-26 22:10

Review 1: C0 · M1 · m3 (oUF_P3lim target miscounted as debuffs-nearest — master checked p3_main.lua:457, :473). Fixed with minor 2–3 folded in (already-settled PQ-WF-78-2/-3 closed from uhd.lua:520-522, :521, :556 and pb4_Options.lua:77-105). Re-check: C0 · M0 · m1 (1-1 row wording :49 — final report). C+M 1 → 0.

## Step 79 — R258–R260 (work A a43427c3c098f28e3, review B a2416c4f78dd10923, P1 code ③) — master triage 2026-11-27 03:58

Report: `iter_5/audit_log-79.md` (C0 · M1 · m2). Master checked `uhd.lua:457`, `:599` (focus layout = copy of "데빌 파티", 24/24) and `Update.lua:930-932`.

| No. | Finding | Decision (what · why) |
|---|---|---|
| M1 | focus gets friend/enemy order but no size difference (layout 24/24); docs claim the sizes | confirmed. Default: keep focus sizes as R182 (「소환수 버프 디버프랑 동일크기로 동일 높이로」 — the user's earlier specific choice for focus) and apply only the order; fix §20, feature-map:47, 설치안내:66 to say focus follows the order at pet size. User may choose own/all-large for focus (final report decision queue). Why: R182 is a specific focus rule, R259 is general — specific kept until the user says otherwise |
| m1 | pooled buff control keeps `noCooldownCount` | fix (R258 「경미 해결」 — user ordered minor items fixed) |
| m2 | `frame.unit` vs `frame.best_unit` for reaction | fix: one unit source (`best_unit or unit`) for order, size and border |

Review coverage gap: reviewer did not read `Update.lua`, `Forever.lua` whole, the test diffs, or the ForeverUnitFrames evidence files — re-check must read them in full.

### Step 79 re-check 1 (04:15) — C0 · M0 · m2 (weapon timeLeft 0 hidden + per-tick rebuild; pet-cast debuffs counted as mine). Converged C+M 1 → 0. Both minors sent to the same A as fix round 2 (R258 「경미 해결」).

### Step 79 re-checks 2–3 (04:25, 04:35) — minors fixed in rounds 2–3; last re-check C0 · M0 · m0.

### Step 77 brief minors re-check (04:55) — C0 · M0 · m4 (two line numbers shifted by Step 79 edits, §4 skyborne-horde visible rows, §5.3 (다) measuring surface) — all four are plain substitutions/one-clause additions: master fixed directly (Composition.lua:439, CLAUDE_REVIEW.md:70, visible 856–866 inside the ring, (다) measured on the composite at all three resolutions).

## Step 81 — Codex spec appearance-30 (writer a2a415ded67a80c0c, review B a2416c4f78dd10923, P5 ②) — 2026-12-02

Review 1: C0 · M2 · m3 (divider status rows vs approved tauren/alliance; contact gate on product-only ornaments) → fixed by writer. Re-check: C0 · M1 · m0 (left contact column x1 vs x1−1, orc_pilot.py:177,:181) → plain substitution by master (left = x1−1 FHD 54/QHD 228/UHD 432, right = x2). C+M 2 → 1 → 0.

### Step 81 theme reviews 1 (20:33–21:20) — horde borderline (M4) · alliance PASS · human yes (M2) · dwarf borderline (M3). Root cause shared by horde/human/dwarf: drawn by code (native_redraw polygons + uniform noise) instead of the ImageGen sketch-to-render used for the approved devil/alliance (prompt-set.json). Master decision: Codex job task-mx60ohmr-7xvbsc cancelled at 21:2x (stuck after dwarf, phase failed / reconnecting); resume the same thread with `Collection/codex-briefs/appearance-30-review-round1.md` (method = ImageGen sketch-to-render for every theme; redo horde/human/dwarf; alliance untouched). Why: the user rejected code-drawn art ("유치원 슈퍼마리오") and R270 requires race identity.
