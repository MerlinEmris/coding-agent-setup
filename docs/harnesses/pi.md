# Pi

Use the [Pi settings template](../../templates/harnesses/pi/.pi/settings.json) in the target’s `.pi/settings.json`. Merge approved settings into any existing file. Set `defaultProvider` and `defaultModel` only if the project has chosen a default. Record the exact approved model for each role in the setup profile.

From the role’s worktree, set `role_model` to the approved `provider/model` ID and `handoff` to the scoped ticket and checkpoint.

```sh
pi --model "$role_model" @docs/agents/roles/implementer.md "$handoff"
```

Pi reads the root `AGENTS.md` and project `.agents/skills/`. Review local settings and skills before granting project trust. Start a fresh session for each role and use the role’s own Markdown file. Verify a new session uses the approved model, can identify the project check command, and can load the intended skill. [Pi settings](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/settings.md) · [Pi configuration](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/configuration.md)
