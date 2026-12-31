# Cross-Platform Topic Research

## When to use

- Use this skill to discover and validate content topics across platforms, such as finding what to post about, which angles are heating up, or how the same topic plays on Chinese and global platforms.

- Use `recent_30day_research` instead when the user wants a sourced brief on what people said about one topic over the last 30 days, with engagement scoring across news, Reddit, X, YouTube and prediction markets.

- Use `realtime_x_research` or `x_public_reading` instead when the question is only about X, such as the latest posts, one thread, or one account.

- Use `social_media_competitor_research` instead when the target is specific competitor accounts, outlier posts against their baseline, comment mining on known posts, or ad library teardown.

- Use this skill when the deliverable is a ranked topic list with angles and evidence, not a verdict on one topic or one account.

## Pick platforms by audience

- Cover Chinese platforms first for Chinese audiences: Xiaohongshu notes and comments for consumer taste, Bilibili search, hot list and subtitles for video topics, Weibo, Zhihu, Douyin and Baidu hot lists for breaking heat, and V2EX for developer and product discussion.

- Cover global platforms for overseas or tech topics: X for real-time reaction, Reddit threads and comments for depth, YouTube search and subtitles for proven video demand, and GitHub issues and releases for developer tools.

- Add vertical sources only when they match the topic, such as Xueqiu for stocks, LinkedIn or job boards for careers, and podcast transcripts for long-form expert views.

- State the platform set and why before collecting, and drop platforms that cannot change the ranking.

## Collect evidence

- Search each platform with the topic plus two or three variants, such as the Chinese name, the English name, a pain-point phrase and a comparison phrase. Record the exact queries used.

- Capture titles, opening hooks, publish time, visible engagement, top comments and, for video, subtitles or a transcript summary. A title alone is weak evidence.

- Prefer existing Muse routes first: `browser.search` and `browser.open` for public pages, `social.search` for Instagram, Facebook and Threads, the Instagram, Threads and Facebook connectors for account data, and `x_public_reading` for public X posts.

- Treat login-walled platforms honestly. Xiaohongshu, Reddit, X search, Facebook and Instagram generally need a logged-in session for full search and comments, Bilibili subtitles may need login, and speech-to-text needs a Groq or OpenAI key. Report which platforms were only sampled through public indexes.

- Never copy browser cookies, reuse a personal login state in a third-party tool, or ask the user to hand over credentials to unlock a platform. If the user wants a login channel, they log in themselves through an approved flow, ideally with a secondary account.

- Keep collection read-only and low volume. Do not post, like, comment, follow or message while researching, and stop on rate limits or challenges.

## Cluster and rank topics

- Deduplicate the same story across platforms, then cluster by angle, such as pain point, controversy, tutorial demand, comparison, news hook or meme format.

- Score each angle on cross-platform spread, freshness, comment intensity, evidence quality, audience fit and production cost. A topic hot on one platform only is a signal, not proof.

- Separate proven demand from noise by checking whether comments ask follow-up questions, whether multiple independent creators covered it, and whether engagement beats each account baseline rather than raw totals.

- Flag saturation when many similar posts already exist, and name the gap a new post could fill, such as a missing Chinese explainer, a hands-on test or an updated version.

- Keep source links for every claim in the ranking so the user can open the original post, thread or video.

## Present the result

- Deliver a short ranked list where each topic has a working title, the angle, the platforms where it is heating up, two or three evidence links, the audience it fits and a suggested format.

- Mark confidence per topic and name the coverage gaps, such as login-walled platforms sampled only through search indexes or subtitles that could not be read.

- Offer the next step for the top topic, such as a hook draft, a script outline or a deeper `recent_30day_research` brief, without starting production unasked.

## Source and verification

- Learned on 2026-12-27 from Panniantong/Agent-Reach at https://github.com/Panniantong/Agent-Reach, an MIT licensed project that routes one agent across about 14 channels including Bilibili, V2EX, GitHub, YouTube, web search, Xiaohongshu, Xueqiu, Reddit and X.

- Its channel tiers informed the platform matrix here: Bilibili, V2EX, GitHub, YouTube and web work without login by default, Xiaohongshu, Reddit and similar channels need login, and X, Facebook and Instagram are experimental because anti-scraping is stricter.

- Agent-Reach itself was not installed or tested in this environment. Its local form copies a site login state from the user browser into a dedicated browser, which this skill deliberately does not adopt. Its cloud form is a paid hosted service and was not evaluated.

- Beware lookalike packages and sites. The project warns that a same-name PyPI package is unrelated, so verify the GitHub repository before trusting any install route.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for public profiles, posts, comments and insights when a topic needs Instagram evidence.

- [Threads](/opt/hatch/connectors/threads/CONNECTOR.md) for Threads profiles, posts and search evidence.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Facebook pages, posts and groups evidence.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Agent-Reach on GitHub](https://github.com/Panniantong/Agent-Reach) for the channel list, login requirements per platform and licence. Verify current platform coverage there before promising a channel works.
