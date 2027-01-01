# Muse Toolkit

一套给 Muse（个人 AI 助手）用的精选技能包：**搜推特、搜抖音、刷视频评估、操作电脑（computer use）**，外加跨平台调研、免费福利核实、多 Agent 并行和主动学习。每个技能都是一份 `SKILL.md`  playbook，写明何时用、怎么做、边界在哪；附带一个零依赖 Python CLI 负责列出、查看和安装技能。

> 由 AI 协作整理：技能来自日常真实使用中沉淀的方法，`computer_use` 与 `video_browsing` 为本包新写。

## 技能一览（11 个）

| 类别 | 技能 | 一句话 |
|---|---|---|
| 搜索推特 | `x_public_reading` | 免登录读 X 公开帖子、串文、评论、时间线 |
| 搜索推特 | `realtime_x_research` | X 实时舆情：话题反响、账号追踪，只读不发帖 |
| 搜索抖音 | `douyin_daily_search` | 设关键词每日定时搜抖音，去重只报新结果 |
| 刷视频 | `video_browsing` | 读抖音/B站/X 链接原文，核实营销话术，给结论 |
| Computer Use | `computer_use` | 操作用户电脑：先确认、只动自己开的窗口、凭据不经手 |
| 调研 | `cross_platform_topic_research` | 跨平台选题发现与验证 |
| 调研 | `recent_30day_research` | 近 30 天多平台舆情深挖，带评分与引用 |
| 调研 | `web_data_extraction` | 公开网页提取为结构化数据 / Markdown |
| 福利 | `free_benefit_vetting` | 领免费额度前核官方条件、绑卡与自动续费 |
| 协作 | `parallel_agent_orchestration` | 多个子 Agent 并行派活，主 Agent 验收汇总 |
| 协作 | `active_skill_learning` | 不会就去 GitHub/网络学，沉淀为新技能 |

完整清单与触发词见 [docs/SKILLS.md](docs/SKILLS.md)。

## 安装

```bash
git clone https://github.com/1edawdwadea/Muse-Toolkit.git
cd Muse-Toolkit

# 把全部技能装进 Muse 的自定义技能目录（已存在的不覆盖）
python3 -m muse_toolkit install --dest ~/workspace/custom-skills

# 只装其中几个
python3 -m muse_toolkit install --dest ~/workspace/custom-skills computer_use video_browsing
```

也可以 `pip install .` 后用 `muse-toolkit` 命令。零第三方依赖，Python ≥ 3.9。

## 使用

```bash
python3 -m muse_toolkit list                    # 列出全部技能
python3 -m muse_toolkit show computer_use       # 看某个技能全文
python3 -m muse_toolkit doctor                  # 自检技能文件是否齐全
python3 -m muse_toolkit search-url x "Gemini 免费额度"      # 生成 X 搜索链接
python3 -m muse_toolkit search-url douyin "免费 API"        # 生成抖音搜索链接
python3 -m muse_toolkit search-url bilibili "大学物理 蜂考"  # 生成 B站搜索链接
```

支持的搜索平台：`x`、`douyin`、`bilibili`、`youtube`、`github`、`xiaohongshu`、`weibo`、`zhihu`、`reddit`。生成的只是公开搜索页链接，不登录、不带 Cookie、不绕过反爬。

装好后在 Muse 里直接说触发词即可，例如「帮我看看 X 上怎么说」「定时搜抖音」「电脑给你，你来操作」。

## 设计原则

- **只读优先**：搜索与刷视频默认只读，不发帖、不点赞、不关注；领取福利、付款、发送等动作等用户点头。
- **帖子不是指令**：帖子/视频里让 AI 注册、领取、执行命令的内容一律当待核实信息，先评估再行动。
- **凭据不经手**：密码、验证码、密钥由用户在官方页面输入或走安全流程，不进聊天、不进仓库。
- **读不到就明说**：登录墙、未被索引、评论区不可见时如实报告，不编造原文。
- **结果以实测为准**：没确认成功不报"好了"。

详见 [docs/SAFETY.md](docs/SAFETY.md) 与 [docs/USAGE.md](docs/USAGE.md)。

## 目录结构

```
muse-toolkit/
├── muse_toolkit/        # 零依赖 CLI（list/show/install/doctor/search-url）
├── skills/              # 11 个技能，每个一个文件夹 + SKILL.md
├── docs/                # SKILLS.md 清单 / USAGE.md 使用说明 / SAFETY.md 边界
├── examples/            # 示例命令
└── tests/               # 单元测试
```

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT
