# Antigravity

Use the [settings template](../../templates/harnesses/antigravity/settings.json) in the target’s `.agents/agy-settings.json`. Pass it on each role launch. Merge approved changes into any existing settings. The example requests approval for tools and enables the terminal sandbox.

Antigravity uses the shared root `AGENTS.md` and project skills under `.agents/skills/`. Set `role_model` to the approved slug and `handoff` to the scoped ticket and checkpoint. From the role’s worktree:

```sh
agy --settings .agents/agy-settings.json --model "$role_model" \
  --prompt-interactive "Read docs/agents/roles/implementer.md. $handoff"
```

Start each role in a fresh session. Verify the approved model, shared project instructions, and intended skill using the installed CLI. Use `agy models` to confirm model availability when needed. [Antigravity rules](https://antigravity.google/docs/rules/) · [Antigravity skills](https://antigravity.google/docs/skills/) · [Antigravity CLI](https://antigravity.google/docs/cli/headless/)
