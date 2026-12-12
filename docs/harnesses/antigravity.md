# Antigravity

Use the [settings template](../../templates/harnesses/antigravity/settings.json) in the target’s `.agents/agy-settings.json`. Merge approved keys into existing settings. Check `agy --version` and the installed `agy --help` for `--settings` with a JSON file path. If the flag is unavailable, verify another project- or session-scoped method before dispatching.

Antigravity reads the shared `AGENTS.md` and project skills under `.agents/skills/`. In the ticket worktree, set `role_model` to the approved implementer slug and `handoff` to the scoped ticket, base commit, and checks. Start a new session. [Antigravity rules](https://antigravity.google/docs/rules/) · [Antigravity skills](https://antigravity.google/docs/skills/)

```sh
agy --settings .agents/agy-settings.json --model "$role_model" \
  --prompt-interactive "Read docs/agents/roles/implementer.md. $handoff"
```

After the supervisor freezes the candidate, start a separate tester session at that commit. Set `role_model` to the approved tester slug and `handoff` to the ticket, exact candidate commit, and independent checks.

```sh
agy --settings .agents/agy-settings.json --model "$role_model" \
  --prompt-interactive "Read docs/agents/roles/tester.md. $handoff"
```

In the session, use `/config` to check the effective execution mode, terminal sandbox, workspace access, and approval rules. The template requests tool review and enables the terminal sandbox. Auto mode can approve edits and commands. For manual review, verify the default execution mode (`"agentMode": ""` where supported) and check inherited allow rules. Restrict tester writes or use an isolated checkout. [Antigravity agent settings](https://antigravity.google/docs/agent-settings/) · [Antigravity permissions](https://antigravity.google/docs/permissions/)

Use `agy models` to check availability when needed. Record the requested slug and the model reported by the session, including orchestrator and executor if exposed, and complete the [live session checks](generic.md#check-the-running-session). [Antigravity CLI](https://antigravity.google/docs/cli/reference/)
