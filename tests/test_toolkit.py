import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from muse_toolkit import cli
from muse_toolkit.registry import SKILLS, get_skill
from muse_toolkit.urls import search_url


class RegistryTest(unittest.TestCase):
    def test_every_skill_has_file(self):
        for skill in SKILLS:
            path = cli.skill_path(skill["name"])
            self.assertTrue(path.is_file(), skill["name"])
            self.assertGreater(len(path.read_text(encoding="utf-8")), 200)

    def test_names_unique_and_lookup(self):
        names = [s["name"] for s in SKILLS]
        self.assertEqual(len(names), len(set(names)))
        self.assertIsNotNone(get_skill("computer_use"))
        self.assertIsNone(get_skill("no_such_skill"))

    def test_core_categories_present(self):
        categories = {s["category"] for s in SKILLS}
        for expected in ("搜索推特", "搜索抖音", "刷视频", "Computer Use"):
            self.assertIn(expected, categories)


class UrlTest(unittest.TestCase):
    def test_platforms_and_encoding(self):
        self.assertIn("x.com/search", search_url("x", "Gemini 免费"))
        self.assertIn("%E5%85%8D%E8%B4%B9", search_url("douyin", "免费 API"))
        self.assertIn("search.bilibili.com", search_url("bilibili", "蜂考"))

    def test_rejects_unknown_and_empty(self):
        with self.assertRaises(ValueError):
            search_url("myspace", "x")
        with self.assertRaises(ValueError):
            search_url("x", "  ")


class InstallTest(unittest.TestCase):
    def test_install_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            rc = cli.main(["install", "--dest", tmp, "computer_use"])
            self.assertEqual(rc, 0)
            installed = Path(tmp) / "computer_use" / "SKILL.md"
            self.assertTrue(installed.is_file())
            marker = installed.read_text(encoding="utf-8")
            installed.write_text("local edit", encoding="utf-8")
            cli.main(["install", "--dest", tmp, "computer_use"])
            self.assertEqual(installed.read_text(encoding="utf-8"), "local edit")
            cli.main(["install", "--dest", tmp, "--force", "computer_use"])
            self.assertEqual(installed.read_text(encoding="utf-8"), marker)

    def test_doctor_ok(self):
        self.assertEqual(cli.main(["doctor"]), 0)


if __name__ == "__main__":
    unittest.main()
