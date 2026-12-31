# Realtime X Research

## When to use

- Use when the user asks what X (Twitter) is saying right now: triggers include X实时追踪, 推特舆情, 海外资讯, X上怎么说, 帖子反响, or checking replies and quotes to a specific post or account.
- Use for first reactions to a launch or announcement, early bug reports, tracking named accounts, and gauging expert versus crowd sentiment on X specifically.
- Muse's built-in `social.search` covers Instagram, Facebook and Threads, not X. Never present those results as X coverage; use this skill's routes for the X lane.
- This is read-only research. Never post, reply, like, repost, follow or DM as part of it.

## Frame the search

- Pin down topic keywords plus likely hashtags, the accounts that matter, and an explicit date range; default to the last 7 days for reactions and the last 30 days for trend questions.
- Write both English and Chinese query variants when the discussion spans both, and include the exact product, person or event name plus one controversy or launch term.
- Decide what evidence counts before searching: original posts, quote posts, replies, or all three, and how many posts make a pattern versus an anecdote.

## Route A: Grok Build x_search (needs account, untested here)

- The upstream method (kgmkm/muse-grok-x-search, MIT, verified 2026-12-27) calls xAI's Grok Build CLI from Muse and uses its built-in hosted `x_search` tool to search public X posts.
- Requirements per its README: Grok Build CLI installed from the official installer, and an eligible account (SuperGrok or X Premium family plan, or an `XAI_API_KEY`). First use needs a one-time device-code sign-in approved by the user with their own X account; credentials stay in the user's environment and must never be shared or pasted into chat.
- Prompt the CLI with a scoped, read-only instruction: topic, date range, accounts if any, and an explicit ban on write actions; ask for each post's date, account, short summary, engagement counts and URL.
- Known failure modes from the repo: sessions expire and need device-code re-sign-in; some accounts never get the hosted `x_search` tool exposed server-side (free tier reportedly returns no tool), and no local config fixes that; Grok Build 2.x unified builds do not support X search, standalone 1.x does; a scoped search took about 26 seconds in the author's test and consumes subscription allowance, so keep searches narrow and infrequent.
- Results are Grok's summaries, not raw posts. Open the original post URLs before quoting or acting on anything important.
- This route has not been installed or tested in this workspace, and no Grok/X account is connected. Do not install the CLI or start sign-in without the user's explicit go-ahead in that conversation; if they approve, use the secure credential flow and their own account only.

## Route B: no-key fallback with Muse tools

- Use `browser.search` with site-scoped and name-scoped queries to find indexed X posts, threads and coverage quoting them; use the news vertical when the question is about a breaking event.
- Use `browser.open` on specific public post URLs the user supplies or search returns, and read the post itself rather than trusting snippets.
- Cross-check X claims against `social.search` (Instagram, Facebook, Threads), news coverage and primary sources, and label which platform each signal actually came from.
- State the coverage gap plainly: without Route A, results are limited to indexed and publicly readable posts, reply and quote completeness is not guaranteed, and counts may be stale.
- For a known account's recent posts, a user-supplied profile or post link plus search-indexed mirrors is more reliable than keyword search alone.

## Report structure

- Lead with the overall reaction in two or three sentences, split by camp when opinion is divided.
- Then list the posts that carry the signal: date, account, one-line summary, engagement as retrieved, and URL. Group by theme (praise, bugs, criticism, memes) rather than pure chronology when volume is high.
- Separate first-hand reports from commentary and jokes; flag coordinated or bot-like amplification when the pattern is obvious, without accusing named accounts on thin evidence.
- Quote minimally and credit account plus URL; paraphrase the rest.
- Close with what changed over the window, what to watch next, and the exact follow-up search that would settle open questions.

## Verification and limits

- Engagement counts, follower numbers and even post text can change or be deleted; stamp retrieval time and re-check before publishing anything based on them.
- X sentiment is not public opinion: it overweights English-speaking, highly online and algorithmically amplified voices. Say so when the user might generalize.
- Screenshots of posts are weaker evidence than live URLs; treat unverifiable screenshots as claims, not facts.
- Respect platform terms: no credential sharing, no automated write actions, no bulk scraping beyond what the approved route provides.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [muse-grok-x-search on GitHub](https://github.com/kgmkm/muse-grok-x-search) for the upstream skill, requirements, troubleshooting and terms review. Re-verify eligible plans and CLI version support there before any setup.
- [Grok Build](https://x.ai) for the official CLI and plan information. Confirm current pricing and X search availability there, since the repo notes beta terms may change.
