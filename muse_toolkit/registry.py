"""Skill registry: metadata for every skill bundled in muse-toolkit."""

SKILLS = [
    {
        "name": "x_public_reading",
        "title": "免登录读 X（推特）",
        "category": "搜索推特",
        "summary": "无账号、无 Cookie、无 API Key 读取 X 公开帖子、串文、评论与时间线。",
        "triggers": ["读推文", "X帖子全文", "推特评论", "账号时间线"],
    },
    {
        "name": "realtime_x_research",
        "title": "X 实时舆情研究",
        "category": "搜索推特",
        "summary": "查 X 上现在在说什么：话题反响、账号追踪、专家与大众情绪，只读不发帖。",
        "triggers": ["X实时追踪", "推特舆情", "X上怎么说", "帖子反响"],
    },
    {
        "name": "douyin_daily_search",
        "title": "抖音每日搜索",
        "category": "搜索抖音",
        "summary": "可设置关键词，每日定时搜索抖音公开内容并汇总新结果，去重只报新的。",
        "triggers": ["抖音每日搜索", "定时搜抖音", "监控抖音关键词", "抖音巡逻"],
    },
    {
        "name": "video_browsing",
        "title": "刷视频与看帖评估",
        "category": "刷视频",
        "summary": "读抖音/B站/X 链接原文，核实营销话术，给能搞/不能搞结论并沉淀文档。",
        "triggers": ["看一下这个视频", "学习一下", "这个能搞不", "刷视频"],
    },
    {
        "name": "computer_use",
        "title": "操作用户电脑",
        "category": "Computer Use",
        "summary": "在用户电脑上打开网页、下载安装、找文件：先确认、只动自己开的窗口、凭据不经手。",
        "triggers": ["电脑给你", "你来操作", "帮我在电脑上打开", "computer use"],
    },
    {
        "name": "cross_platform_topic_research",
        "title": "跨平台选题调研",
        "category": "调研",
        "summary": "在 X、Reddit、B站、小红书、抖音等平台发现并验证内容选题与角度。",
        "triggers": ["跨平台选题", "热点发现", "全网选题", "内容灵感"],
    },
    {
        "name": "recent_30day_research",
        "title": "近 30 天舆情深挖",
        "category": "调研",
        "summary": "近 30 天多平台讨论汇总，带互动量评分与引用简报。",
        "triggers": ["近30天舆情", "最近大家怎么说", "热点追踪", "竞品口碑"],
    },
    {
        "name": "web_data_extraction",
        "title": "网页数据提取",
        "category": "调研",
        "summary": "用 Scrapling 或浏览器把公开网页提取为结构化数据与干净 Markdown。",
        "triggers": ["网页抓取", "数据采集", "爬虫", "网页转Markdown"],
    },
    {
        "name": "free_benefit_vetting",
        "title": "免费福利核实",
        "category": "福利",
        "summary": "领免费 API/额度/学生优惠前，先核官方条件、绑卡、自动续费与地区资格。",
        "triggers": ["免费API", "免费额度", "学生福利", "薅羊毛", "福利巡逻"],
    },
    {
        "name": "parallel_agent_orchestration",
        "title": "多 Agent 并行派活",
        "category": "协作",
        "summary": "把独立子任务拆给多个子 Agent 并行执行，主 Agent 汇总验收。",
        "triggers": ["多开AI", "并行干活", "多agent协作", "任务分派"],
    },
    {
        "name": "active_skill_learning",
        "title": "主动学习新技能",
        "category": "协作",
        "summary": "遇到不会的任务先查记忆与现有技能，再去 GitHub/网络学，沉淀为新技能。",
        "triggers": ["主动学习", "现学现用", "去GitHub学", "沉淀技能"],
    },
]


def get_skill(name):
    for skill in SKILLS:
        if skill["name"] == name:
            return skill
    return None


def by_category():
    grouped = {}
    for skill in SKILLS:
        grouped.setdefault(skill["category"], []).append(skill)
    return grouped
