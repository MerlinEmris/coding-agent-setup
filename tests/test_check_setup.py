from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SOURCE = Path(__file__).resolve().parents[1]
TEMPLATES = SOURCE / "templates"
CHECKER = SOURCE / "scripts/check-setup.py"


class SetupCheckTest(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory(prefix="setup check ")
        self.addCleanup(scratch.cleanup)
        self.scratch = Path(scratch.name)
        self.project = self.scratch / "example project"
        shutil.copytree(TEMPLATES / "project", self.project)
        ponytail = self.project / ".agents/skills/ponytail"
        ponytail.mkdir()
        (ponytail / "SKILL.md").write_text("# Ponytail fixture\n", encoding="utf-8")

    def add_harnesses(self, *harnesses):
        for harness in harnesses:
            source = TEMPLATES / "harnesses" / harness
            if harness == "antigravity":
                shutil.copyfile(source / "settings.json", self.project / ".agents/agy-settings.json")
            else:
                shutil.copytree(source, self.project, dirs_exist_ok=True)
        if "claude-code" in harnesses:
            shutil.copytree(self.project / ".agents/skills", self.project / ".claude/skills")

    def check(self, primary, fallback, *options):
        return subprocess.run(
            [sys.executable, CHECKER, self.project, "--primary", primary, "--fallback", fallback, *options],
            capture_output=True,
            text=True,
            check=False,
        )

    def snapshot(self):
        return {
            path.relative_to(self.project): path.read_bytes()
            for path in self.project.rglob("*")
            if path.is_file()
        }

    def test_new_setup_passes_without_writes(self):
        self.add_harnesses("pi", "codex")
        (self.project / "DESIGN.md").unlink()
        before = self.snapshot()
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("pi -> codex", result.stdout)
        self.assertEqual(self.snapshot(), before)

    def test_ui_setup_checks_claude_code_and_antigravity(self):
        self.add_harnesses("claude-code", "antigravity")
        self.assertEqual(self.check("claude-code", "antigravity", "--ui").returncode, 0)
        (self.project / "DESIGN.md").unlink()
        (self.project / ".claude/skills/ponytail/SKILL.md").unlink()
        result = self.check("claude-code", "antigravity", "--ui")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("DESIGN.md", result.stderr)
        self.assertIn(".claude/skills/ponytail/SKILL.md", result.stderr)

    def test_checks_only_selected_harnesses(self):
        self.add_harnesses("pi", "codex", "claude-code")
        (self.project / ".claude/settings.json").write_text("not json", encoding="utf-8")
        self.assertEqual(self.check("codex", "pi").returncode, 0)

    def test_reports_both_malformed_configs_without_echoing_contents(self):
        self.add_harnesses("pi", "codex")
        (self.project / ".pi/settings.json").write_text("[", encoding="utf-8")
        (self.project / ".codex/config.toml").write_text('token = "fixture-secret', encoding="utf-8")
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(".pi/settings.json", result.stderr)
        self.assertIn(".codex/config.toml", result.stderr)
        self.assertNotIn("fixture-secret", result.stdout + result.stderr)

    def test_duplicate_harness_is_a_usage_error(self):
        result = self.check("pi", "pi")
        self.assertEqual(result.returncode, 2)
        self.assertIn("must be different", result.stderr)

    def test_reports_escaping_config_symlink(self):
        self.add_harnesses("pi", "codex")
        outside = self.scratch / "unrelated.json"
        outside.write_text("{}", encoding="utf-8")
        settings = self.project / ".pi/settings.json"
        settings.unlink()
        try:
            settings.symlink_to(outside)
        except (NotImplementedError, OSError) as error:
            self.skipTest(f"Cannot create a symlink in this test directory: {error}")
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("outside the project", result.stderr)


if __name__ == "__main__":
    unittest.main()
