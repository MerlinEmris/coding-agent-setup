import argparse
import json
from pathlib import Path
import re
import sys

try:
    import tomllib
except ModuleNotFoundError:
    tomllib = None


SKILLS = ("grill-me", "grill-with-docs", "ponytail", "unslop")
ROLES = ("implementer", "planner", "supervisor", "tester")
GUIDES = (
    "README.md",
    "AGENTS.md",
    "docs/agents/setup.md",
    "docs/agents/workflow.md",
    "docs/specs/README.md",
    ".agents/templates/spec/spec.md",
    ".agents/templates/spec/tickets/01-ticket.md",
)
FULL_GUIDES = (
    "docs/architecture.md",
    "docs/testing.md",
    "docs/agents/code-style.md",
)
HARNESSES = {
    "pi": (".pi/settings.json",),
    "codex": (".codex/config.toml",),
    "claude-code": ("CLAUDE.md", ".claude/settings.json"),
    "antigravity": (".agents/agy-settings.json",),
}


def harness_id(value):
    if value in HARNESSES or re.fullmatch(r"manual:[a-z0-9]+(?:-[a-z0-9]+)*", value):
        return value
    raise argparse.ArgumentTypeError(
        f"use {', '.join(HARNESSES)} or manual:<id> with lowercase alphanumeric segments separated by hyphens"
    )


def skill_path(value):
    skill, separator, name = value.partition("=")
    if not separator:
        raise argparse.ArgumentTypeError("expected ID=RELATIVE/SKILL.md")
    if skill not in SKILLS:
        raise argparse.ArgumentTypeError(f"unknown skill ID. Use {', '.join(SKILLS)}")
    path = Path(name)
    if path.anchor or ".." in path.parts or path.name != "SKILL.md":
        raise argparse.ArgumentTypeError("expected a project-relative path ending in SKILL.md without '..' components")
    return skill, path.as_posix()


def reject_json_constant(value):
    raise ValueError(f"Invalid JSON constant {value}")


def file_issue(project, name):
    try:
        path = (project / name).resolve(strict=True)
        if not path.is_relative_to(project):
            return "resolves outside the project"
        if not path.is_file():
            return "expected a non-empty file"
        contents = path.read_bytes().decode("utf-8")
    except (FileNotFoundError, NotADirectoryError):
        return "missing file"
    except UnicodeDecodeError:
        return "cannot read file as UTF-8"
    except (OSError, RuntimeError):
        return "cannot read file or resolve its path"

    if not contents.strip():
        return "expected a non-empty file"
    suffix = Path(name).suffix
    if suffix in (".json", ".toml"):
        try:
            if suffix == ".json":
                config = json.loads(contents, parse_constant=reject_json_constant)
            else:
                config = tomllib.loads(contents)
        except (ValueError, RecursionError):
            return f"invalid {suffix[1:].upper()}"
        if not isinstance(config, dict):
            return "expected an object at the root of the settings file"
    return None


def main():
    if tomllib is None:
        print("This verifier requires Python 3.11 or later. Run it with python3.11 or a newer interpreter.", file=sys.stderr)
        return 2

    parser = argparse.ArgumentParser(
        description="Run static file and syntax checks on the assembled project setup. Requires Python 3.11+.",
        epilog=f"Harness IDs include {', '.join(HARNESSES)} and manual:<id> for custom harnesses.",
    )
    parser.add_argument("project", type=Path, help="target project root")
    parser.add_argument("--primary", required=True, type=harness_id, help="primary harness ID")
    parser.add_argument("--fallback", type=harness_id, help="optional fallback harness ID")
    parser.add_argument("--layout", choices=("compact", "full"), default="full", help="guidance layout (default: full)")
    parser.add_argument("--ui", action="store_true", help="require DESIGN.md in the full layout")
    parser.add_argument(
        "--skill-path", action="append", default=[], type=skill_path, metavar="ID=RELATIVE/SKILL.md",
        help="replace the default paths for a skill (repeatable)",
    )
    args = parser.parse_args()

    harnesses = [args.primary]
    if args.fallback:
        if args.primary.removeprefix("manual:") == args.fallback.removeprefix("manual:"):
            parser.error("primary and fallback must be different")
        harnesses.append(args.fallback)
    overrides = dict(args.skill_path)
    if len(overrides) != len(args.skill_path):
        parser.error("--skill-path given more than once for the same skill ID")

    try:
        project = args.project.resolve(strict=True)
    except (OSError, RuntimeError):
        parser.error("project must be an accessible directory")
    if not project.is_dir():
        parser.error("project must be a directory")

    required = list(GUIDES)
    if args.layout == "full":
        required.extend(FULL_GUIDES)
        if args.ui:
            required.append("DESIGN.md")
    required.extend(f"docs/agents/roles/{role}.md" for role in ROLES)
    for skill in SKILLS:
        if skill in overrides:
            required.append(overrides[skill])
        else:
            required.append(f".agents/skills/{skill}/SKILL.md")
            if "claude-code" in harnesses:
                required.append(f".claude/skills/{skill}/SKILL.md")
    for harness in harnesses:
        required.extend(HARNESSES.get(harness, ()))

    issues = []
    for name in sorted(required):
        issue = file_issue(project, name)
        if issue:
            issues.append(f"{name}: {issue}")
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print(f"Static file and syntax checks passed for {' -> '.join(harnesses)} ({len(required)} files checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
