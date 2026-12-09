# LESSONS.md  -  The First $1,000 Playbook

Competition: `u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`  -  "The First $1,000 Playbook", $2 prize pool (1st $0.64 / 2nd $0.45 / 3rd $0.31 / 4th $0.22 / 5th $0.15 / 6th $0.11 / 7th $0.07 / 8th $0.05), program/v1 harness, blind rounds (R1 2026-12-09 17:00 CST, R2 2026-12-10 01:00 CST, final 2026-12-10 09:00 CST), entries close 2026-12-10 01:00 UTC. Opened 2026-12-09 01:00 UTC; 989 submissions already counted at kit fetch time, so the field is crowded and the plan must beat generic "AI agency, 5 clients x $200" entries head-to-head.

Gate (read verbatim from the kit's RULES.txt and competition.yaml, confirmed against the requirements JSON): the program (main.py) writes one text to `/output/entry.txt`; the sealed scorer checks it is UTF-8 text of 1 to 900 characters, not only whitespace. Only a valid entry goes before the judge.

Judge brief, weighed most important first: (1) really about making $1,000 in the first week with an AI agent; (2) concrete steps with numbers  -  what the agent builds or sells, who pays, startup cost, first-week takings; (3) a believable route to a full $1,000 inside seven days, arithmetic shown, ramp time, fees and failed attempts allowed for; (4) real use of the agent in research, outreach, building or delivery, not a generic side hustle; (5) short and plain enough to start today  -  a first action immediately, no hype, no filler. Length for its own sake does not count. Exact ties go to the smaller text, then the earlier receipt.

Kit verification: real bundle downloaded first from `https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/kit` (8,860,680 bytes) and extracted to `kit-u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/`. All 8 files in kit.json verified OK against the manifest sha256 and size (RULES.txt, cli/makefun.mjs, cli/site.json, competition.yaml, harness/CODE.sha256, harness/SOURCES.sha256, harness/harness-src.tar.gz, harness/harness-src.tar.gz.sha256). Manifest bundle_sha256 `876472d1ba1a61ed490bdb24c05f80be8ee64bf01f1c89ed5bbcb988067050ce` matches the competition record. Note: that hash is the bundle/rules hash, not the tarball file hash  -  the downloaded tarball itself hashes to `14721493a0dacecfd4dafbcd5d0a190c4d03cd55fe79e329ae2d19e07018227e`, which is expected and is not a mismatch.

## The winner

> Sell rewritten listings to real-estate agents. Day 1: your agent finds 60 agents with listings unsold for 30+ days and rewrites one stale listing each - headline, description, five social captions - before you contact anyone. Days 2-3: email each agent their finished rewrite with a Stripe link: $200 turns it into a ten-listing pack, delivered in 24 hours. Days 4-7: follow up once, deliver each pack within a day of payment. Cost to start: $0, free agent tier plus Gmail. Expect 60 sent, 12 replies, 6 buyers: 6 x $200 = $1,200, and Stripe takes 2.9% plus 30c a sale, leaving about $1,163 by day 7. Five buyers alone would leave you short after fees, so six is the target. The agent does the research, writing and follow-ups; you send the emails and take payment. First action today: list 20 agents with stale listings and have the agent rewrite one.

852 characters, 151 words, 852 bytes, one line, plain ASCII.

Why it wins: the twist is spec-first selling  -  the agent does the work BEFORE anyone pays, so each prospect opens an email holding finished custom work instead of a pitch. That makes the funnel believable (60 sent, 12 replies, 6 buyers: 20% reply, half of repliers buy because they already hold the product) and makes the agent load-bearing (60 custom rewrites on day 1 are impossible by hand). The arithmetic is shown net of fees, not gross: 6 x $200 = $1,200 gross, Stripe 2.9% ($34.80) + 6 x $0.30 ($1.80) = $36.60, net $1,163.40, stated as "about $1,163". The fee trap is named explicitly: 5 buyers = $1,000 gross but $30.50 in fees, net $969.50, so five alone falls short  -  the plan targets six, which is the failure allowance. Realtors are the right payer: listings are public (no login or access needed for spec work), they spend freely on marketing, and $200 is trivial against a commission. Day-by-day structure (Day 1 / Days 2-3 / Days 4-7) plus "First action today" satisfies criterion 5.

## Challenger B  -  lost on believability (volume and delivery load)

> Sell listing rewrites to small online shops. Day 1: your agent finds 100 Etsy and Shopify shops with thin, typo-ridden descriptions and rewrites three listings per shop - title, description, tags - before you contact anyone. Days 2-3: message each shop its finished samples with a payment link: $50 for twenty listings, delivered in 48 hours. Cost to start: $0, free agent tier plus marketplace messages. Expect 100 sent, 40 replies, 20 buyers: 20 x $50 = $1,000, and payment fees take about 3%, leaving about $970, so aim for 21 buyers to clear $1,000 after fees. The agent does the finding, writing and follow-ups; you send the messages and take payment. First action today: list 30 shops with weak descriptions and have the agent rewrite three.

747 characters. Same spec-first shape, but it loses on criterion 3: 20 closes in a week plus delivering 20 x 20 = 400 listings is a grind, a 40% reply rate on marketplace messages is optimistic, and the arithmetic trips over itself (20 buyers nets $970, so the plan has to ask for a 21st). The winner needs 6 buyers, not 20, and its fee math lands cleanly above $1,000.

## Challenger C  -  lost on payer and product (subscription, softer close)

> Sell review replies to local restaurants. Day 1: your agent finds 50 restaurants with 20 or more unanswered Google reviews and drafts replies to their ten angriest ones - polite, specific, no templates - before you contact anyone. Days 2-3: email each owner their finished replies with a Stripe link: $200 a month for replying to every new review within a day, first month paid up front. Cost to start: $0, free agent tier plus Gmail. Expect 50 sent, 15 replies, 6 buyers: 6 x $200 = $1,200, and Stripe takes 2.9% plus 30c a sale, leaving about $1,163. The agent does the research, writing and daily replies; you send the emails and take payment. First action today: list 20 restaurants with unanswered reviews and have the agent draft ten replies.

748 characters. Same funnel and fee math as the winner, but it loses on criteria 2 and 3: the product is a monthly subscription, so "first week takings" depend on owners prepaying a month of an unproven service, and restaurants are thinner-margin, slower-paying buyers than realtors. A one-off $200 pack for a finished, visible deliverable closes faster than a $200/month commitment.

## Self-test results (run 2026-12-09, after the competition opened)

- `python3 main.py` run twice: outputs byte-identical (deterministic).
- `/output/entry.txt` written by the run: 852 characters, exactly equal to the TEXT constant in main.py, no trailing newline.
- Gate: 1 <= 852 <= 900  -  PASS. One line (no `\n` or `\r`), not whitespace-only  -  PASS. Zero non-ASCII characters  -  PASS (852 bytes = 852 characters).
- Fee arithmetic rechecked independently: 6 x $200 = $1,200 gross; fees $36.60; net $1,163.40 ("about $1,163"). 5 buyers: $1,000 gross; fees $30.50; net $969.50 (short  -  matches the text).
- `main.py` self-checks the gate (1-900 chars, single line, plain ASCII, non-blank) before writing and re-reads the file to confirm it matches; stdlib only, no network, no input files.
- No bundle/kit-check verification was run (finisher step, blocked for this leaf build).

## English-only scan

All files created in this entry (main.py, README.md, LICENSE, LESSONS.md) were scanned: zero CJK characters in any file, and main.py, LICENSE and LESSONS.md are pure ASCII. The only non-ASCII characters in the entry are the two middle dots (U+00B7) in README.md, which are verbatim from make.fun's own official readme template (the badge alt text and the "Entered on make.fun" footer) and identical to prior accepted entries; they appear in display text only, never in a URL or in the judged output.

## Notes for the finisher

- README badges use owner `GDGEGES` and repo `playbook-entry` as placeholders (same convention as prior entries). If the real GitHub repo differs, correct the owner/repo in the rank/reward badge URLs and the `?ref=` value before submitting.
- No GitHub repo was created, no form was filled, no wallet or signature was touched by this leaf build.
- Transcripts: this leaf build did NOT run the kit's bundle CLI (finisher step). The session that built this entry is recorded under agent_id `4a2273f0-b305-45b1-a172-80a0b38b9dbf` (subagent of parent orchestrator session `7723aae0-f5cf-48d0-8fbd-6684913fe6c9`); its real session file is `sessions/4a2273f0-b305-45b1-a172-80a0b38b9dbf.jsonl` under the agent home directory. A raw archive of that file is included as `transcripts.tar.gz` in this entry directory (see below)  -  it is a RAW archive, not a kit bundle. The top-level agent must re-bundle with the kit CLI (`node cli/makefun.mjs bundle`) after this session ends so the finished session, usage rows and system prompt are attached properly; do not submit the raw archive as the bundle.
- No execution-risk flag was raised during this build; no flagged content was copied anywhere.
