# Recent 30-Day Research

## When to use

- Use when the user asks what people have said recently about a person, company, product, event or trend, especially with triggers like 近30天舆情, 最近大家怎么说, 热点追踪, 竞品口碑 or 会前调研.
- Use before a meeting, purchase, content decision or product build when fresh community signal matters more than evergreen documentation.
- Use discovery mode when there is no fixed topic and the user asks what is exploding in a domain; return ranked candidate topics with momentum instead of one deep brief.
- Do not use as a substitute for primary-source verification of facts, prices, law, medical or financial claims; community consensus is signal, not proof.

## Frame the run

- Restate the topic, the exact date window (default: today minus 30 days to today, in the user's timezone) and the decision the research should inform.
- Resolve identity before searching: canonical name, aliases, X handles, GitHub repos, subreddits, hashtags, YouTube channels, ticker or company domain. Ambiguous names get one clarifying question only when the wrong entity would waste the run.
- Expand into several query variants: exact name, name plus controversy or launch terms, comparison form (X vs Y) when relevant, and the Chinese and English forms when both communities discuss it.
- Decide the source set up front and say which sources are actually available in this environment; never claim a source was searched when it was not.

## Gather in parallel

- Search independent sources in parallel rather than serially: Reddit threads and top comments, X posts, YouTube titles plus transcripts, Hacker News, TikTok/Instagram/Threads when reachable, GitHub issues/PRs/releases for technical topics, Polymarket odds for forecastable events, arXiv for research topics, and ordinary web/news coverage as one signal among many.
- Prefer depth over titles: read top comments with vote counts, transcript passages, and full threads for the highest-signal items instead of collecting only headlines.
- For company topics, add the company's own careers page and recent patent filings as leading indicators, and flag only roles or filings that hint at something unannounced.
- For product topics, add marketplace ratings and written reviews when reachable, and separate verified-owner complaints from marketing copy.
- Record for every kept item: source, author or community, date, URL, engagement numbers as retrieved, and a one-line claim. Engagement counts are time-sensitive; stamp them with the retrieval date.

## Score and cluster

- Rank by social relevancy, not SEO relevancy: a heavily upvoted thread or a high-view video with substantive comments outweighs an unread blog post or a press release.
- Score each item on engagement, relevance to the question, and freshness inside the window; down-rank duplicates, reposts, engagement bait and single-source rumors.
- Merge the same story across platforms into one cluster instead of reporting it three times; note where platforms disagree, because disagreement is itself a finding.
- Treat prediction-market odds as priced expectations with volume, not as facts; report the odds, the move inside the window, and the market's resolution criteria when it matters.
- Label every claim as verified fact, community consensus, single-source report, or speculation, and keep those labels visible in the synthesis.

## Synthesize the brief

- Lead with what matters, not with a source-by-source dump: a short headline summary, then clustered findings in ranked order.
- Attach inline citations to the specific post, thread, transcript or page behind each claim; do not end with an unlinked source list as a substitute.
- Quote sparingly: one short representative quote per cluster, with author and link, translated when needed. Never reproduce long copyrighted passages.
- Include a numbers line per cluster where useful: thread and video counts, top engagement, odds movement, price or star-count change over the window.
- Close with implications for the user's decision, open questions, and 2-3 concrete follow-up searches or actions.
- Save the brief with its evidence table in the workspace when the user may reuse it, dated, so later runs can diff against it instead of starting over.

## Working with Muse tools

- Use `browser.search` with the news vertical for dated coverage and ordinary queries for entity resolution, aliases and official pages; use `browser.open` to read the actual thread, transcript page or article before quoting it.
- Use `social.search` for Instagram, Facebook and Threads discussion; it does not cover X, Reddit or TikTok, so do not present its results as those platforms.
- Use the `realtime_x_research` skill for the X lane when X reaction is central.
- Run independent searches in the same turn where possible, and keep each query narrow enough that results stay inside the date window; add explicit date terms or site filters when the engine returns stale pages.
- Verify any surprising claim against a second independent source or the primary page before putting it in the headline summary.

## Optional upstream engine (untested here)

- The method above is distilled from mvanhorn/last30days-skill (MIT, verified 2026-12-27), a Python 3.12+ engine with Node and yt-dlp that searches 15+ sources in parallel and scores by engagement.
- Keyless floor per its README: Reddit with comments, Hacker News, Polymarket, GitHub, StockTwits, plus company patents and careers pages; arXiv, Techmeme and Yahoo Finance via free CLIs its setup installs.
- Paid or account-gated lanes: X via official API bearer token, browser session, or third-party keys; TikTok/Instagram/Threads/Pinterest/LinkedIn/YouTube comments via a ScrapeCreators key (free tier then pay-as-you-go); LinkedIn and Amazon reviews via a treg key billed per call; Perplexity and Brave keys for synthesis and web search.
- Risks to state before any install: browser-cookie lanes read the user's logged-in sessions, so ask explicit consent and never load raw cookie or key values into context; reranking may send the topic and snippets to whichever reasoning provider key it finds in the environment; setup offers third-party signups; scraping lanes can conflict with platform terms and accounts can be rate-limited or flagged.
- This engine has not been installed or run in this workspace. Do not run its install scripts or setup wizard without the user's explicit go-ahead in that conversation; until then, execute the method with Muse's own search tools and say so.

## Limitations

- Engagement ranking amplifies loud communities; quiet expert consensus and non-English or closed-platform discussion are underrepresented unless explicitly searched.
- Date windows leak: search indexes surface old pages with new timestamps, so check the date on the page itself.
- Deleted, private, region-locked and login-walled content is invisible; absence of discussion is not evidence of absence.
- Counts, odds and rankings change after retrieval; re-run before acting on stale briefs.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [last30days-skill on GitHub](https://github.com/mvanhorn/last30days-skill) for the upstream engine, source matrix, key requirements and data-handling notes. Re-verify version, costs and terms there before any install.
