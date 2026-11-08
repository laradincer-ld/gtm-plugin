import os
import tempfile
import unittest
from pathlib import Path

from gtm_assistant.guard import Guard


class GuardTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.ws = root / "workspace"
        self.plugin = root / "plugin" / "gtm"
        self.outside = root / "secret"
        for d in (self.ws, self.plugin, self.outside):
            d.mkdir(parents=True)
        (self.outside / "key.txt").write_text("x")
        self.g = Guard(self.ws, [self.plugin])

    def tearDown(self):
        self.tmp.cleanup()

    def ok(self, tool, **inp):
        return self.g.check(tool, inp).allow

    def test_reads_inside_workspace_and_plugin(self):
        self.assertTrue(self.ok("Read", file_path=str(self.ws / "company-context.md")))
        self.assertTrue(self.ok("Read", file_path="inbox/liste.md"))
        self.assertTrue(self.ok("Read", file_path=str(self.plugin / "skills/signal-radar/SKILL.md")))

    def test_reads_outside_denied(self):
        self.assertFalse(self.ok("Read", file_path="/etc/passwd"))
        self.assertFalse(self.ok("Read", file_path="../secret/key.txt"))
        self.assertFalse(self.ok("Read", file_path="~/.ssh/id_rsa"))
        self.assertFalse(self.ok("Grep", pattern="password", path=str(self.outside)))

    def test_symlink_out_of_workspace_denied(self):
        os.symlink(self.outside, self.ws / "link")
        self.assertFalse(self.ok("Read", file_path=str(self.ws / "link" / "key.txt")))
        self.assertFalse(self.ok("Write", file_path=str(self.ws / "link" / "new.txt")))

    def test_writes_only_in_workspace(self):
        self.assertTrue(self.ok("Write", file_path=str(self.ws / "out" / "rapor.md")))
        self.assertTrue(self.ok("Edit", file_path="out/rapor.md"))
        self.assertFalse(self.ok("Write", file_path=str(self.plugin / "skills/x/SKILL.md")))
        self.assertFalse(self.ok("Write", file_path="/tmp/x.md"))
        self.assertFalse(self.ok("Write"))

    def test_glob_and_grep_patterns(self):
        self.assertTrue(self.ok("Glob", pattern="**/*.md"))
        self.assertTrue(self.ok("Glob", pattern="*.md", path="inbox"))
        self.assertFalse(self.ok("Glob", pattern="/Users/**/*.md"))
        self.assertFalse(self.ok("Glob", pattern="../**/*"))
        self.assertTrue(self.ok("Grep", pattern="a/b|c"))  # a regex over contents, not a path
        self.assertFalse(self.ok("Grep", pattern="x", glob="../*"))

    def test_tools_outside_the_list_denied(self):
        for tool in ("Bash", "NotebookEdit", "Agent", "mcp__claude-in-chrome__navigate", "mcp__gmail__send"):
            self.assertFalse(self.ok(tool), tool)

    def test_free_tools(self):
        self.assertTrue(self.ok("WebSearch", query="x"))
        self.assertTrue(self.ok("WebFetch", url="https://example.com"))
        self.assertTrue(self.ok("Skill", skill="gtm:signal-radar"))


if __name__ == "__main__":
    unittest.main()
