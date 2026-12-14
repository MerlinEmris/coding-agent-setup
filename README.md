# Coding agent setup

Give a coding agent a link to this repository to set up a new or existing single-package project. The agent inspects the project, asks about open decisions, and shows the files and checks for approval before editing.

## Use it in a project

Open the project in your coding agent and send this prompt with the link filled in.

> Set up the AI coding agent workflow in this project using `REPOSITORY_URL`. Follow SETUP.md from that source. Confirm the target, ask me for any missing choices, and show me the proposed files and checks for approval before editing.

Use the repo URL for its current default branch, a release tag for a named version, or a commit permalink for an exact version. The agent records the resolved commit in the project so you can review updates. [Setup procedure](SETUP.md) · [Commit permalinks](https://docs.github.com/en/repositories/working-with-files/using-files/getting-permanent-links-to-files)

## Choose a setup

| Choice | What it includes |
| --- | --- |
| Compact | README, agent instructions, Markdown setup profile, skills, role guides, and spec and ticket templates. Use the project's existing docs for architecture, style, tests, and design. |
| Full | Everything in compact plus separate architecture, code style and testing guides, and a design guide for UI projects. |

Choose a primary harness and a distinct fallback if one is available. Use fresh sessions for each ticket's implementer and tester, even with one harness. Approve hosted or local models for the roles they can run. TUIOS is optional if already installed. [Pi](docs/harnesses/pi.md) · [Codex](docs/harnesses/codex.md) · [Claude Code](docs/harnesses/claude-code.md) · [Antigravity](docs/harnesses/antigravity.md) · [Other tools](docs/harnesses/generic.md) · [Models](docs/models.md) · [TUIOS](docs/tuios.md)

The workflow uses linked tickets, failing tests before implementation, independent verification, checkpoints, and local Git integration. Ponytail is required for coding. Use the reviewed pinned download or a matching local copy when offline. [Workflow](templates/project/docs/agents/workflow.md) · [Skills](docs/skills.md)

## Verify or update

The read-only checker covers the files and settings syntax for the selected layout and harnesses. Use the Markdown checklist to review the actual configuration, then launch the harnesses and run available project tests. [Verification steps](SETUP.md#5-verify-and-hand-off)

To update, give the agent the newer guide link. It compares both source revisions with your local files and shows the proposed diff before applying changes. For an interrupted setup, use the recorded pending revision and remaining steps. [Update procedure](SETUP.md#update-an-existing-setup) · [Resume procedure](SETUP.md#resume-an-interrupted-setup)

## Verify this repository

Use Python 3.11 or later and the standard library.

```sh
python3 -B -m unittest discover -s tests -v
```

See the [MIT license](LICENSE) for reuse terms.

## Contribute or report a problem

Read the [contribution guide](CONTRIBUTING.md) to propose a change. Use GitHub Issues to [report a setup problem](https://github.com/MerlinEmris/coding-agent-setup/issues/new/choose). Follow the [security policy](SECURITY.md) to report suspected security issues privately and the [code of conduct](CODE_OF_CONDUCT.md) when participating.
