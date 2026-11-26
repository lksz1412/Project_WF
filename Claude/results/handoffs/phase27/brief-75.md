# Brief — Step 75: Devil UI forum posts (Inven board 1636) as layout reference (R249)

User request (R249, quoted): "https://www.inven.co.kr/board/wow/1636 여기에 있는 게시글들이랑 다운로드 버튼으로 받는 https://wow.inven.co.kr/dataninfo/addonpds/detail.php?idx=45 이 두가지를 참고해라. 저 6.1 알파라고 되어 있는애가 진짜 찐 근본이다."

## Question
What do the Devil UI forum posts say about the UI's layout and how people set it up — especially buff/debuff placement on player/target/focus/party, dispel display, chat/action bar/minimap arrangement, theme/art, resolution presets, and complaints or tips? Which posts are by the author vs users, and which version they refer to (6.1 Alpha vs others).

## Sources and rules
- Read the board list pages of https://www.inven.co.kr/board/wow/1636 (as many pages as hold Devil UI posts; note how many pages/posts exist) and open the posts that discuss layout, setup, versions or problems. The idx=45 detail page (version notes, comments) too.
- Every claim carries its post URL (and date/author nickname as shown). Tier per claim: 확정 (read on the page) / 추정 / 근거 미발견. No guessing; if a page needs login or is blocked, say so.
- Text only — do not download attachments or run anything. Images: describe only if the post text explains them; image reading is out of scope.
- Use WebFetch / web search. You may spawn one bada-a4-helper (low) for mechanical page fetching; you read the pages yourself before using a claim.

## Output
- `Claude/results/handoffs/phase27/forum-75-devil.md` (Korean): post table (URL · date · author · version · topic · what it says, short) → summary by topic → "우리 배치와 맞춰 볼 점" (3–5, compared with: player/friendly = buffs nearest, own buffs large, debuffs all large above; hostile = debuffs nearest, own debuffs large, buffs all large above; heights by actual rows; dispel border on PitBull4/Grid2; top-right game buff frame hidden; weapon enchants on the player frame). No implementation.
- Work log `Claude/results/handoffs/phase27/iter_5/work_log-75.md`: pages fetched (URL list), what was blocked, decisions.

## Boundaries
A1 analyst of Phase 27 Step 75 (research only). Commit = master. Write only the two files above. Nothing in Collection/, no game folder. No false attribution. No deletes; scratch in a new folder. Memory norm (read first): `C:/Users/lksz1/.claude/BADA_HUB/feedback_confirmed_items_policy.md`.
