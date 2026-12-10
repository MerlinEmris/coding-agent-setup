# Claude Code

Use the [settings template](../../templates/harnesses/claude-code/.claude/settings.json) in the target’s `.claude/settings.json`. The template disables auto memory for this project. Merge only approved keys. Use the [CLAUDE.md template](../../templates/harnesses/claude-code/CLAUDE.md) to import the shared `AGENTS.md`. If `CLAUDE.md` already exists, preserve its local rules and merge the import.

Claude Code loads project skills from `.claude/skills/`. Keep the canonical files in `.agents/skills/` for the other selected harness, and use relative links for Claude Code when supported on the project’s platforms. For example, when these paths are approved and the Claude Code skill path is absent:

```sh
mkdir -p .claude/skills
ln -s ../../.agents/skills/ponytail .claude/skills/ponytail
```

Apply the same pattern to the other agreed skills. Where links are unavailable, document how to keep both copies in sync and verify discovery in both harnesses.

From the role’s worktree, set `role_model` to the approved model or alias and `handoff` to the scoped ticket and checkpoint.

```sh
claude --model "$role_model" "Read docs/agents/roles/implementer.md. $handoff"
```

Start a fresh session for each role. Verify the approved model, the `AGENTS.md` import, and the intended skill in an already trusted project. [Claude Code project instructions](https://code.claude.com/docs/en/memory) · [Claude Code skills](https://code.claude.com/docs/en/skills)
