# 使用说明

## 1. 安装技能

```bash
# 全部安装到 Muse 自定义技能目录（默认目标）
python3 -m muse_toolkit install

# 指定目录 / 只装几个 / 覆盖旧版
python3 -m muse_toolkit install --dest ~/workspace/custom-skills computer_use video_browsing
python3 -m muse_toolkit install --force
```

安装只是复制 `skills/<name>/SKILL.md`，不改其他文件；已存在的同名技能默认跳过，保护本地修改。

## 2. 日常怎么用

装好后不用记命令，在 Muse 里说人话即可，触发词见 [SKILLS.md](SKILLS.md)。几个典型场景：

- **搜推特**：「看看 X 上对 XX 的反响」「读一下这条推文全文」→ `realtime_x_research` / `x_public_reading`
- **搜抖音**：「每天帮我搜抖音上的免费 API」→ `douyin_daily_search`（关键词可随时增删，定时由 Muse cron 触发）
- **刷视频**：把抖音/B站链接发给 Muse 说「看一下这个能搞不」→ `video_browsing` + `free_benefit_vetting`
- **操作电脑**：「电脑给你，帮我把这个装上」→ `computer_use`（先确认、只动自己开的窗口）
- **大任务**：「这几个一起查」→ `parallel_agent_orchestration` 并行派活

## 3. CLI 命令

| 命令 | 作用 |
|---|---|
| `list` | 按类别列出全部技能 |
| `show <name>` | 打印某个技能的 SKILL.md 全文 |
| `install [--dest DIR] [--force] [names...]` | 复制技能到目标目录 |
| `search-url <platform> <query...>` | 生成公开搜索页链接 |
| `doctor` | 自检：技能文件是否齐全 |

`search-url` 平台：`x`、`douyin`、`bilibili`、`youtube`、`github`、`xiaohongshu`、`weibo`、`zhihu`、`reddit`。

## 4. 改技能

直接编辑 `skills/<name>/SKILL.md`，再 `install --force` 同步到 Muse 目录。新增技能时同步在 `muse_toolkit/registry.py` 加一条元数据，并跑测试。
