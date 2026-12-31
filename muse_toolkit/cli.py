"""muse-toolkit CLI: list/show/install bundled skills, build search URLs.

Zero dependencies, Python 3.9+. Skills are plain SKILL.md folders; the
installer copies them into a destination directory (for Muse, that is
~/workspace/custom-skills) and refuses to overwrite unless --force.
"""

import argparse
import shutil
import sys
from pathlib import Path

from .registry import SKILLS, by_category, get_skill
from .urls import PLATFORMS, search_url

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = PACKAGE_ROOT / "skills"


def skill_path(name):
    return SKILLS_DIR / name / "SKILL.md"


def cmd_list(_args):
    for category, skills in by_category().items():
        print("## %s" % category)
        for skill in skills:
            print("- %s  %s — %s" % (skill["name"], skill["title"], skill["summary"]))
    print("\n共 %d 个技能" % len(SKILLS))
    return 0


def cmd_show(args):
    skill = get_skill(args.name)
    if skill is None:
        print("没有这个技能: %s（用 list 看全部）" % args.name, file=sys.stderr)
        return 1
    path = skill_path(args.name)
    if not path.is_file():
        print("技能文件缺失: %s" % path, file=sys.stderr)
        return 1
    print(path.read_text(encoding="utf-8"))
    return 0


def cmd_search_url(args):
    try:
        print(search_url(args.platform, " ".join(args.query)))
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


def cmd_install(args):
    dest = Path(args.dest).expanduser()
    names = args.names or [s["name"] for s in SKILLS]
    unknown = [n for n in names if get_skill(n) is None]
    if unknown:
        print("未知技能: %s" % ", ".join(unknown), file=sys.stderr)
        return 1
    dest.mkdir(parents=True, exist_ok=True)
    installed, skipped = [], []
    for name in names:
        target = dest / name
        if target.exists() and not args.force:
            skipped.append(name)
            continue
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(SKILLS_DIR / name, target)
        installed.append(name)
    if installed:
        print("已安装 %d 个到 %s: %s" % (len(installed), dest, ", ".join(installed)))
    if skipped:
        print("已存在跳过 %d 个（加 --force 覆盖）: %s" % (len(skipped), ", ".join(skipped)))
    return 0


def cmd_doctor(_args):
    print("Python: %s" % sys.version.split()[0])
    missing = [s["name"] for s in SKILLS if not skill_path(s["name"]).is_file()]
    print("技能: %d 个，缺失 %d 个%s" % (len(SKILLS), len(missing),
          ("（" + ", ".join(missing) + "）") if missing else ""))
    print("搜索平台: %s" % ", ".join(sorted(PLATFORMS)))
    return 1 if missing else 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="muse-toolkit", description="Muse 技能工具包")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("list", help="列出全部技能").set_defaults(func=cmd_list)

    p = sub.add_parser("show", help="打印某个技能的 SKILL.md")
    p.add_argument("name")
    p.set_defaults(func=cmd_show)

    p = sub.add_parser("search-url", help="生成平台搜索链接")
    p.add_argument("platform", choices=sorted(PLATFORMS))
    p.add_argument("query", nargs="+")
    p.set_defaults(func=cmd_search_url)

    p = sub.add_parser("install", help="把技能复制到目标目录")
    p.add_argument("--dest", default="~/workspace/custom-skills")
    p.add_argument("--force", action="store_true", help="覆盖已存在的同名技能")
    p.add_argument("names", nargs="*", help="只装这些（默认全部）")
    p.set_defaults(func=cmd_install)

    sub.add_parser("doctor", help="自检：技能文件是否齐全").set_defaults(func=cmd_doctor)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
