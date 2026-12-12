# Choose and verify models

Use the project's Markdown setup profile as the approved model list. Model access depends on the harness, provider, account, and machine. Check availability in the tool you will actually use and record the launch selector, including a provider or local runtime where required. Keep credentials in the approved environment or credential store.

## Approve candidates by role

1. Record whether each candidate runs locally or sends requests to a hosted service. For a local model, confirm the runtime is available and that the harness can use the chosen model with sufficient memory and context. Apply the project's data restrictions to the provider and any connectors it will use.
2. Confirm the capabilities the role needs in a fresh session. A planner needs to read selected files and reason about scope. An implementer needs approved edits and reliable test execution. A tester needs to read the exact candidate, run the agreed checks, and report observed results. A supervisor needs to manage checkpoints, revisions, and approvals.
3. Run a small representative check in a disposable or approved checkout before listing a model as available for a role. Record the requested selector, the actual model or routing the harness reports, harness version, check and outcome. If an alias is intentional, document what the developer approved and recheck the resolution before using it. If exact identity is required and the harness cannot report it, mark the check blocked. If the tool selects an unapproved model, stop and correct the selection before starting the role.

Check the harness instructions for supported selectors and local providers. Pi supports compatible local endpoints and may match model names by pattern. Codex exposes local providers through `--oss`. Claude Code aliases may resolve differently by account or over time. Antigravity's Orchestrator can pair two models. Approve that pairing explicitly when selecting it. [Pi models](https://docs.pi.dev/latest/models) · [Pi selector](https://docs.pi.dev/latest/cli) · [Codex CLI](https://developers.openai.com/codex/cli/reference/) · [Claude Code model settings](https://code.claude.com/docs/en/model-config) · [Antigravity models](https://antigravity.google/docs/models/)

## Assign a model to a ticket

The supervisor selects from approved candidates before dispatch. Match the ticket's scope, tools, context, and consequence of error. Use recent project evidence to weigh time and cost.

| Ticket | What to prioritize |
| --- | --- |
| Small, familiar change | Reliable instruction following and the exact check it needs. |
| Multi-file feature | Reliable tool use and enough context for the affected paths and tests. |
| Migration or high-impact change | Stronger reasoning about dependencies, failure modes, and compatibility, plus independent evidence from the tester. |

Record the assigned primary and any approved fallback for each role in the ticket. Use fresh sessions for both roles. A provider or model choice does not grant file, shell, network, or account permissions.

## Handle an unavailable assignment

Record what failed, including the actual model if known, the last safe revision, and the next action. For a temporary rate limit or outage, wait if practical or use the approved fallback. For missing capabilities, use an approved candidate that can perform the role. For context pressure, preserve progress and retry with scoped inputs or split remaining work. A larger context window still benefits from a focused ticket.

When switching harness or model, start a fresh role session with the approved assignment and checkpoint. If no approved candidate fits, pause that ticket and ask the developer. Keep a rate limit, unavailable tool, or permission denial visible in the evidence.
