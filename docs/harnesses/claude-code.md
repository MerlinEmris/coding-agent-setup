# Claude Code

Use the [settings template](../../templates/harnesses/claude-code/.claude/settings.json) in the target’s `.claude/settings.json`. The template disables auto memory for this project. Merge only approved keys. Use the [CLAUDE.md template](../../templates/harnesses/claude-code/CLAUDE.md) to import the shared `AGENTS.md` if needed. Preserve existing local rules and matching guidance. Confirm loaded memory files with `/context all`. [Claude Code project instructions](https://code.claude.com/docs/en/memory)

Use a verified explicit path such as `.agents/skills/ponytail/SKILL.md` in the role handoff, or use Claude Code's project discovery at `.claude/skills/`. Reuse a matching skill already in place. For discovery, use approved relative links where Claude Code and the project's platforms support them. Run this example from the project root if the destination is absent.

```sh
mkdir -p .claude/skills
ln -s ../../.agents/skills/ponytail .claude/skills/ponytail
```

When discovery needs a separate copy, document how to keep it in sync with its source. Verify that a fresh session opens the intended file by path or discovers it by name. For an approved explicit path, pass `--skill-path ponytail=.agents/skills/ponytail/SKILL.md` to the [setup checker](../../SETUP.md#files), with a path for each skill whose verified location replaces the defaults. [Claude Code skills](https://code.claude.com/docs/en/skills)

In the ticket worktree, set `role_model` to the implementer's approved model ID or alias and `handoff` to the scoped ticket, base commit, and checks. Start a new session.

```sh
claude --model "$role_model" "Read docs/agents/roles/implementer.md. $handoff"
```

After the supervisor freezes the candidate, launch a separate tester session at that commit. Set `role_model` to the tester's approved ID or alias and `handoff` to the ticket, exact candidate commit, and independent checks.

```sh
claude --model "$role_model" "Read docs/agents/roles/tester.md. $handoff"
```

Inspect `/permissions`. Block source edits and grant approvals only for the agreed check commands, or use an isolated test checkout. Record the requested model or alias and the session's reported model in the [live session checks](generic.md#check-the-running-session). [Claude Code permissions](https://code.claude.com/docs/en/permissions) · [Claude Code model configuration](https://code.claude.com/docs/en/model-config)
