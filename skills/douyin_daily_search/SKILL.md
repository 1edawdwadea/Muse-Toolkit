# douyin_daily_search

每日定时搜索抖音公开内容，可设置搜索关键词，汇总新结果。

## When to use
用户说：抖音每日搜索、定时搜抖音、监控抖音关键词、抖音巡逻、设置搜索内容。

## How it works in Muse
1. 关键词存项目 `config.json`（`keywords` 数组），用户可随时增删：
   `python3 -m douyin_daily add "新关键词"` / `remove` / `list`
2. 每日定时由 Muse cron 触发（见 `docs/MUSE_CRON.md`），
   cron 指令让 Muse 运行脚本、读取 `output/<日期>.md`，
   对 `empty/blocked` 的关键词用 Muse 浏览器打开搜索页人工阅读，
   再把值得看的条目汇总发给用户；没新内容就简短说一声。
3. 只用公开搜索页。不登录、不带 Cookie、不绕过反爬/验证码；
   403/429 立即停并报告。

## Commands
```bash
python3 -m douyin_daily init
python3 -m douyin_daily list
python3 -m douyin_daily add "AI 工具"
python3 -m douyin_daily run --dry-run
python3 -m douyin_daily run
```
