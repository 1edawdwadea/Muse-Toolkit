"""Build public search URLs for the platforms the skills cover.

These are plain search-page links a human or agent can open and read.
No login, no cookies, no anti-bot bypass: if a platform shows a login
wall, report that instead of working around it.
"""

from urllib.parse import quote_plus

PLATFORMS = {
    "x": "https://x.com/search?q={q}&src=typed_query&f=live",
    "douyin": "https://www.douyin.com/search/{q}",
    "bilibili": "https://search.bilibili.com/all?keyword={q}",
    "youtube": "https://www.youtube.com/results?search_query={q}",
    "github": "https://github.com/search?q={q}&type=repositories",
    "xiaohongshu": "https://www.xiaohongshu.com/search_result?keyword={q}",
    "weibo": "https://s.weibo.com/weibo?q={q}",
    "zhihu": "https://www.zhihu.com/search?type=content&q={q}",
    "reddit": "https://www.reddit.com/search/?q={q}&sort=new",
}


def search_url(platform, query):
    if platform not in PLATFORMS:
        raise ValueError(
            "unknown platform %r; choose from: %s"
            % (platform, ", ".join(sorted(PLATFORMS)))
        )
    query = (query or "").strip()
    if not query:
        raise ValueError("query must not be empty")
    return PLATFORMS[platform].format(q=quote_plus(query))
