#!/usr/bin/env bash
# muse-toolkit 示例命令（在仓库根目录运行）
set -e

python3 -m muse_toolkit list
python3 -m muse_toolkit doctor
python3 -m muse_toolkit show video_browsing | head -20
python3 -m muse_toolkit search-url x "Gemini 免费额度"
python3 -m muse_toolkit search-url douyin "免费 API 学生福利"
python3 -m muse_toolkit search-url bilibili "大学物理下 蜂考"
python3 -m muse_toolkit search-url github "muse skill"
# 安装（默认装到 ~/workspace/custom-skills，已存在不覆盖）
# python3 -m muse_toolkit install
