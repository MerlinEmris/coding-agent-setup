# Use a manually configured harness

Use this guide for a CLI, editor, or chat tool outside the four bundled adapters. Choose a `manual:<id>` using lowercase letters and digits, with optional hyphens between segments. Record the version, fresh-session command or UI steps, worktree, guidance and skill paths, model selection, permissions, and test commands in the project's `docs/agents/setup.md`. Reuse approved project guidance and settings.

One harness can run every role. Give each role a fresh session, including a separate tester session after the supervisor freezes the candidate. If the primary is blocked, record the reason and start the same role fresh from the checkpoint on the approved fallback, when one exists. Otherwise, report the blocker.

Set `source_dir` to the guide checkout and `target` to the project root. Run the [setup checker](../../SETUP.md#5-verify-and-hand-off) with the project's layout. This example checks a compact setup with one harness.

```sh
python3 -B "$source_dir/scripts/check-setup.py" "$target" --layout compact --primary manual:editor
```

For a fallback, pass both IDs, for example `--primary codex --fallback manual:editor`. The checker verifies shared files for a manual ID. Check tool-specific settings and runtime in the tool itself.

## Start each role

Open the assigned worktree, select the approved model, and paste the relevant handoff into a new session. Use the role files under `docs/agents/roles/` in either layout. If the tool lacks native discovery, give it explicit paths to `AGENTS.md` and the required skill's `SKILL.md`. Paste approved excerpts if it cannot open those files itself.

```text
Read AGENTS.md and docs/agents/roles/implementer.md.
Work in [assigned worktree] at [base commit] on [ticket path].
Use [approved skill paths]. Edit only [approved paths].
Run [criterion checks] before and after the change and [regression commands].
Return the paths changed and observed results to the supervisor.
```

```text
Read AGENTS.md and docs/agents/roles/tester.md.
Verify [ticket path] in [test checkout] at [full candidate commit].
Confirm clean status and the exact commit before running [criterion checks]
and [regression commands]. Limit any writes to test outputs.
Return the commit, commands, observed results, and verdicts per criterion.
```

## Check the running session

- Confirm the session is fresh and `pwd`, `git rev-parse HEAD`, and `git status --short` match the handoff. Ask the agent to identify the guidance and skill paths it used, and find the project check command.
- Confirm the effective tool permissions. Scope implementer writes to the ticket worktree. Use read-only tester permissions when the checks allow it, or run tests in an isolated checkout at the candidate with writes limited to test outputs and approvals limited to the agreed commands.
- Record the requested model ID or alias and the model the tool reports for the run. For a routed model, record the orchestrator and executor IDs the tool exposes. Mark an exact-model requirement blocked if the tool cannot show the needed evidence. [Model guide](../models.md)
- Run a harmless agreed command to check tool execution and capture its result. If the tool cannot access the checkout, follow the required guidance, honor the approved permissions, or run the required checks, record the blocked step.
