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

    def check(self, primary, fallback=None, *options):
        command = [sys.executable, "-B", CHECKER, self.project, "--primary", primary]
        if fallback is not None:
            command.extend(["--fallback", fallback])
        return subprocess.run(
            [*command, *options],
            capture_output=True,
            text=True,
            check=False,
        )

    def link(self, path, target):
        try:
            path.symlink_to(target, target_is_directory=target.is_dir())
        except (NotImplementedError, OSError) as error:
            self.skipTest(f"Cannot create a symlink in this test directory: {error}")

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
        self.assertIn("Static file and syntax checks passed", result.stdout)
        self.assertEqual(self.snapshot(), before)

    def test_primary_without_fallback(self):
        self.add_harnesses("pi")
        result = self.check("pi")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("pi", result.stdout)
        (self.project / ".pi/settings.json").unlink()
        result = self.check("pi")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(".pi/settings.json", result.stderr)

    def test_manual_harnesses_in_either_position(self):
        self.add_harnesses("codex")
        for primary, fallback in (
            ("manual:custom-42", None),
            ("manual:custom-42", "codex"),
            ("codex", "manual:another-cli"),
            ("manual:custom-42", "manual:another-cli"),
        ):
            with self.subTest(primary=primary, fallback=fallback):
                result = self.check(primary, fallback)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(primary, result.stdout)
                if fallback:
                    self.assertIn(fallback, result.stdout)

    def test_invalid_harness_ids_are_usage_errors(self):
        for primary, fallback in (
            ("custom", None),
            ("pi", "custom"),
            ("manual:", None),
            ("manual:Custom", None),
            ("pi", "manual:custom_cli"),
            ("pi", "manual:-custom"),
        ):
            with self.subTest(primary=primary, fallback=fallback):
                result = self.check(primary, fallback)
                self.assertEqual(result.returncode, 2)
                self.assertIn("manual:<id>", result.stderr)

    def test_compact_layout_defers_detailed_guides(self):
        self.add_harnesses("pi", "codex")
        deferred = ("docs/architecture.md", "docs/testing.md", "docs/agents/code-style.md", "DESIGN.md")
        for name in deferred:
            (self.project / name).unlink()

        result = self.check("pi", "codex", "--layout", "compact", "--ui")
        self.assertEqual(result.returncode, 0, result.stderr)
        for layout in ((), ("--layout", "full")):
            with self.subTest(layout=layout):
                result = self.check("pi", "codex", *layout, "--ui")
                self.assertEqual(result.returncode, 1, result.stderr)
                for name in deferred:
                    self.assertIn(name, result.stderr)

        required = (
            "README.md",
            "AGENTS.md",
            "docs/agents/setup.md",
            "docs/agents/workflow.md",
            "docs/agents/roles/implementer.md",
            "docs/agents/roles/planner.md",
            "docs/agents/roles/supervisor.md",
            "docs/agents/roles/tester.md",
            "docs/specs/README.md",
            ".agents/templates/spec/spec.md",
            ".agents/templates/spec/tickets/01-ticket.md",
        )
        for name in required:
            (self.project / name).unlink()
        result = self.check("pi", "codex", "--layout", "compact")
        self.assertEqual(result.returncode, 1, result.stderr)
        for name in required:
            self.assertIn(f"{name}: missing file", result.stderr)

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

    def test_reports_blank_and_non_utf8_guidance_without_echoing_contents(self):
        self.add_harnesses("pi", "codex")
        (self.project / "README.md").write_text(" \t\n", encoding="utf-8")
        (self.project / "docs/agents/workflow.md").write_bytes(b"fixture-secret \xff\n")
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("README.md: expected a non-empty file", result.stderr)
        self.assertIn("docs/agents/workflow.md: cannot read file as UTF-8", result.stderr)
        self.assertNotIn("fixture-secret", result.stdout + result.stderr)

    def test_reports_unreadable_guidance(self):
        self.add_harnesses("pi", "codex")
        guide = self.project / "docs/agents/workflow.md"
        self.addCleanup(guide.chmod, guide.stat().st_mode)
        guide.chmod(0)
        try:
            guide.read_bytes()
        except PermissionError:
            pass
        else:
            self.skipTest("Test process can read a file with no permission bits")
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("docs/agents/workflow.md: cannot read file", result.stderr)

    def test_configs_are_parsed_without_normalizing_contents(self):
        self.add_harnesses("pi", "codex")
        (self.project / ".pi/settings.json").write_bytes(b'\v{"token": "fixture-secret"}')
        (self.project / ".codex/config.toml").write_bytes(b'token = "fixture-secret"\rretry = 2\n')
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(".pi/settings.json: invalid JSON", result.stderr)
        self.assertIn(".codex/config.toml: invalid TOML", result.stderr)
        self.assertNotIn("fixture-secret", result.stdout + result.stderr)

    def test_duplicate_harness_is_a_usage_error(self):
        for primary, fallback in (
            ("pi", "pi"),
            ("manual:custom", "manual:custom"),
            ("pi", "manual:pi"),
        ):
            with self.subTest(primary=primary, fallback=fallback):
                result = self.check(primary, fallback)
                self.assertEqual(result.returncode, 2)
                self.assertIn("must be different", result.stderr)

    def test_accepts_internal_config_symlinks_to_extensionless_targets(self):
        self.add_harnesses("pi", "codex")
        for name in (".pi/settings.json", ".codex/config.toml"):
            path = self.project / name
            target = path.rename(path.with_suffix(""))
            self.link(path, target)
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_reports_escaping_config_symlink(self):
        self.add_harnesses("pi", "codex")
        outside = self.scratch / "unrelated.json"
        outside.write_text("{}", encoding="utf-8")
        settings = self.project / ".pi/settings.json"
        settings.unlink()
        self.link(settings, outside)
        result = self.check("pi", "codex")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("outside the project", result.stderr)

    def test_skill_overrides_replace_defaults_for_those_skills(self):
        self.add_harnesses("claude-code", "codex")
        options = []
        for skill in ("grill-me", "ponytail"):
            original = self.project / ".agents/skills" / skill / "SKILL.md"
            alternate = self.project / "shared skills" / skill / "SKILL.md"
            alternate.parent.mkdir(parents=True)
            original.rename(alternate)
            (self.project / ".claude/skills" / skill / "SKILL.md").unlink()
            options.extend(["--skill-path", f"{skill}={alternate.relative_to(self.project)}"])

        result = self.check("claude-code", "codex", *options)
        self.assertEqual(result.returncode, 0, result.stderr)

        (self.project / ".claude/skills/unslop/SKILL.md").unlink()
        result = self.check("claude-code", "codex", *options)
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn(".claude/skills/unslop/SKILL.md", result.stderr)

    def test_reports_missing_and_escaping_skill_overrides(self):
        self.add_harnesses("pi", "codex")
        outside = self.scratch / "unrelated skill"
        outside.mkdir()
        (outside / "SKILL.md").write_text("# Fixture\n", encoding="utf-8")
        self.link(self.project / "linked", outside)
        result = self.check(
            "pi", "codex",
            "--skill-path", "ponytail=linked/SKILL.md",
            "--skill-path", "grill-me=missing/SKILL.md",
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertIn("linked/SKILL.md: resolves outside the project", result.stderr)
        self.assertIn("missing/SKILL.md: missing file", result.stderr)

    def test_invalid_skill_overrides_are_usage_errors(self):
        for value, message in (
            ("unknown=skills/SKILL.md", "unknown skill ID"),
            ("ponytail", "expected ID=RELATIVE/SKILL.md"),
            ("ponytail=skills/notes.md", "relative path ending in SKILL.md"),
            (f"ponytail={self.scratch / 'SKILL.md'}", "relative path ending in SKILL.md"),
            ("ponytail=../SKILL.md", "relative path ending in SKILL.md"),
        ):
            with self.subTest(value=value):
                result = self.check("pi", "codex", "--skill-path", value)
                self.assertEqual(result.returncode, 2)
                self.assertIn(message, result.stderr)

        result = self.check(
            "pi", "codex",
            "--skill-path", "ponytail=first/SKILL.md",
            "--skill-path", "ponytail=second/SKILL.md",
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("more than once", result.stderr)

    def test_missing_tomllib_reports_actionable_python_requirement(self):
        result = subprocess.run(
            [
                sys.executable, "-B", "-c",
                "import runpy, sys; sys.modules['tomllib'] = None; "
                "runpy.run_path(sys.argv[1], run_name='__main__')",
                CHECKER,
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("requires Python 3.11", result.stderr)
        self.assertIn("python3.11", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
