# Codex

Use the [Codex config template](../../templates/harnesses/codex/.codex/config.toml) in the target’s `.codex/config.toml`. Merge approved settings into any existing file. Set `model` only if the project has chosen a default. Review the project config before granting workspace trust and keep the project’s approved sandbox and permission settings.

From the role’s worktree, set `role_model` to the approved model and `handoff` to the scoped ticket and checkpoint.

```sh
codex --model "$role_model" "Read docs/agents/roles/implementer.md. $handoff"
```

Keep the shared project instructions in the root `AGENTS.md` and skills in `.agents/skills/`. Start a fresh tester session with its own role, exact implementation commit, and check commands. Verify a new session uses the approved model, finds the project check command, and can load the intended skill. [Codex project config](https://developers.openai.com/codex/config-basic/) · [Codex skills](https://developers.openai.com/codex/skills/)
