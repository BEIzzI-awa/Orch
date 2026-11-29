"""共享设计 skills 自动附加的测试（python -m unittest tests.test_skills_note -v）。"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import orch  # noqa: E402

TOML = """\
[settings]
{extra}

[agents.deepseek]
label = "DeepSeek"
cmd = ["dsh"]
"""


class SkillsNoteTest(unittest.TestCase):
    def make(self, extra: str, with_file: bool) -> orch.Ctx:
        d = Path(tempfile.mkdtemp())
        (d / "agents.toml").write_text(TOML.format(extra=extra), encoding="utf-8")
        if with_file:
            (d / "skills").mkdir()
            (d / "skills" / "README.md").write_text("# skills", encoding="utf-8")
        return orch.Ctx(d)

    def test_appends_when_index_exists(self):
        ctx = self.make('skills_index = "skills/README.md"', True)
        note = orch.skills_note(ctx, "做一个页面")
        self.assertIn("skills/README.md", note)
        self.assertIn("共享 skills 库", note)

    def test_skips_when_setting_missing(self):
        self.assertEqual(orch.skills_note(self.make("", True), "x"), "")

    def test_skips_when_file_missing(self):
        ctx = self.make('skills_index = "skills/README.md"', False)
        self.assertEqual(orch.skills_note(ctx, "x"), "")

    def test_skips_when_prompt_already_mentions_it(self):
        ctx = self.make('skills_index = "skills/README.md"', True)
        self.assertEqual(orch.skills_note(ctx, "先读 skills/README.md 再动手"), "")

    def test_absolute_index_outside_project(self):
        lib = Path(tempfile.mkdtemp()) / "design" / "SKILL.md"
        lib.parent.mkdir(parents=True)
        lib.write_text("# design", encoding="utf-8")
        idx = lib.as_posix()
        ctx = self.make(f'skills_index = "{idx}"', False)
        self.assertIn(idx, orch.skills_note(ctx, "做一个页面"))


if __name__ == "__main__":
    unittest.main()
