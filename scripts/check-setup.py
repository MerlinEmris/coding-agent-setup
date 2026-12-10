import argparse
import json
from pathlib import Path
import sys
import tomllib


SKILLS = ("grill-me", "grill-with-docs", "ponytail", "unslop")
ROLES = ("implementer", "planner", "supervisor", "tester")
GUIDES = (
    "README.md",
    "AGENTS.md",
    "docs/architecture.md",
    "docs/testing.md",
    "docs/agents/code-style.md",
    "docs/agents/setup.md",
    "docs/agents/workflow.md",
    "docs/specs/README.md",
    ".agents/templates/spec/spec.md",
    ".agents/templates/spec/tickets/01-ticket.md",
)
HARNESSES = {
    "pi": (".pi/settings.json",),
    "codex": (".codex/config.toml",),
    "claude-code": ("CLAUDE.md", ".claude/settings.json"),
    "antigravity": (".agents/agy-settings.json",),
}


def reject_json_constant(value):
    raise ValueError(f"Invalid JSON constant {value}")


def file_issue(project, name):
    try:
        path = (project / name).resolve(strict=True)
        if not path.is_relative_to(project):
            return "resolves outside the project"
        if not path.is_file() or path.stat().st_size == 0:
            return "expected a non-empty file"

        suffix = Path(name).suffix
        if suffix == ".json" or suffix == ".toml":
            if path.suffix != suffix:
                return f"expected a {suffix} file"
            try:
                contents = path.read_text(encoding="utf-8")
                if suffix == ".json":
                    config = json.loads(contents, parse_constant=reject_json_constant)
                else:
                    config = tomllib.loads(contents)
            except ValueError:
                return f"invalid {suffix[1:].upper()}"
            if not isinstance(config, dict):
                return "expected an object at the root of the settings file"
    except (FileNotFoundError, NotADirectoryError):
        return "missing file"
    except (OSError, RuntimeError):
        return "cannot read file or resolve its path"
    return None


def main():
    parser = argparse.ArgumentParser(description="Check the assembled project setup. Requires Python 3.11+.")
    parser.add_argument("project", type=Path, help="target project root")
    parser.add_argument("--primary", required=True, choices=HARNESSES)
    parser.add_argument("--fallback", required=True, choices=HARNESSES)
    parser.add_argument("--ui", action="store_true", help="require DESIGN.md for a UI project")
    args = parser.parse_args()
    if args.primary == args.fallback:
        parser.error("primary and fallback must be different")
    try:
        project = args.project.resolve(strict=True)
    except (OSError, RuntimeError):
        parser.error("project must be an accessible directory")
    if not project.is_dir():
        parser.error("project must be a directory")

    required = list(GUIDES)
    required.extend(f"docs/agents/roles/{role}.md" for role in ROLES)
    required.extend(f".agents/skills/{skill}/SKILL.md" for skill in SKILLS)
    required.extend(HARNESSES[args.primary] + HARNESSES[args.fallback])
    if "claude-code" in (args.primary, args.fallback):
        required.extend(f".claude/skills/{skill}/SKILL.md" for skill in SKILLS)
    if args.ui:
        required.append("DESIGN.md")

    issues = []
    for name in sorted(required):
        issue = file_issue(project, name)
        if issue:
            issues.append(f"{name}: {issue}")
    if issues:
        print("\n".join(issues), file=sys.stderr)
        return 1
    print(f"Setup files pass for {args.primary} -> {args.fallback} ({len(required)} files checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
