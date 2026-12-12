# Pi

Use the [Pi settings template](../../templates/harnesses/pi/.pi/settings.json) in the target’s `.pi/settings.json`. Merge approved settings into any existing file. Set `defaultProvider` and `defaultModel` only if the project has chosen a default. Record the exact approved model for each role in the setup profile.

Pi reads the root `AGENTS.md` as context. Project trust controls loading of project settings and skills in `.agents/skills/`, as well as other project resources such as extensions. Review those files before granting trust and check which files loaded in each checkout. [Pi configuration](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/configuration.md) · [Pi project trust](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/security.md#understand-project-trust)

In the ticket worktree, start the implementer with `role_model` set to the approved `provider/model` ID and `handoff` set to the scoped ticket, base commit, and checks.

```sh
pi --model "$role_model" @docs/agents/roles/implementer.md "$handoff"
```

After the supervisor freezes the candidate, start a fresh session from an isolated test checkout at that commit. Set `role_model` to the tester's approved ID and `handoff` to the ticket, exact candidate commit, and independent checks. Pi's tools use the process's OS permissions. Apply any agreed sandbox or tool limits before launching.

```sh
pi --model "$role_model" @docs/agents/roles/tester.md "$handoff"
```

Pi can match model names fuzzily even when `--model` is set. Compare the requested ID with the provider and model reported by the session, then complete the [live session checks](generic.md#check-the-running-session). [Pi CLI model selection](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/cli.md#models) · [Pi session format](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/session-format.md)
