# Coding agent setup

Give your coding agent a link to this repository to set up a new or existing project. The agent inspects the target, asks about unresolved decisions, and presents a file-by-file plan. Once you approve it, the agent applies the setup and runs the available checks.

## Use it in a project

Open the project in your coding agent and send this prompt with the link filled in.

> Set up the AI coding agent workflow in this project using `REPOSITORY_URL`. Follow SETUP.md from that source. Confirm the target project, ask me for any missing choices, and show me the proposed files and checks for approval before editing.

Use the repo URL for the current default branch, a release tag for a named version, or a [commit permalink](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files) for an exact version. The agent records the resolved commit in the target project so you can review updates later.

The setup is project-local. It works with [Pi](docs/harnesses/pi.md), [Codex](docs/harnesses/codex.md), [Claude Code](docs/harnesses/claude-code.md), and [Antigravity](docs/harnesses/antigravity.md). Pick one primary harness and a different fallback, approve their models, and set the project’s active-ticket limit. A project can use [TUIOS](docs/tuios.md) if it is already available.

## What you get

- A short `AGENTS.md` and a human README with setup and recovery instructions. Existing project guidance is reused.
- Project-specific architecture, code style, testing, and UI design guidance where applicable.
- Config for your chosen harnesses and [skills](docs/skills.md) for decision interviews, planning, focused coding, and clear writing.
- A [spec workflow](templates/project/docs/agents/workflow.md) with linked tickets, fresh implementer and independent tester sessions, test-first checks, checkpoints, and local Git integration.
- A read-only [setup check](scripts/check-setup.py) for the assembled project files and config syntax. The target project’s tests and harness checks run separately when available.

## Update a setup

Give the agent the newer link and ask it to update the existing setup. It reads the recorded source commit, compares both template revisions against your project, and proposes only the changes your project needs. See the [setup procedure](SETUP.md#update-an-existing-setup).

## Verify this repository

The verifier and its tests use Python 3.11 or later and the standard library.

```sh
python3 -B -m unittest discover -s tests -v
```

See [SETUP.md](SETUP.md) for the full agent procedure and [LICENSE](LICENSE) for reuse terms.
