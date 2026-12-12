# Codex

Use the [Codex config template](../../templates/harnesses/codex/.codex/config.toml) in the target’s `.codex/config.toml`. Merge approved settings into any existing file. Set `model` only if the project has chosen a default. Review the project config before granting workspace trust and keep the project’s approved sandbox and permission settings.

Codex reads the shared root `AGENTS.md` and discovers project skills in `.agents/skills/`. In the ticket worktree, set `role_model` to the approved implementer model and `handoff` to the scoped ticket, base commit, and checks. Start a new session. [Codex project config](https://learn.chatgpt.com/docs/config-file/config-basic) · [Codex skills](https://learn.chatgpt.com/docs/build-skills)

```sh
codex --model "$role_model" "Read docs/agents/roles/implementer.md. $handoff"
```

After the supervisor freezes the candidate, start a separate session at that commit. Set `role_model` to the tester's approved model and `handoff` to the ticket, exact candidate commit, and independent checks. Use this command when the checks can run in a read-only checkout.

```sh
codex --sandbox read-only --ask-for-approval never --model "$role_model" \
  "Read docs/agents/roles/tester.md. $handoff"
```

If the checks need file writes, use an isolated checkout with the project's approved test permissions. Check the effective model and sandbox in `/status` and complete the [live session checks](generic.md#check-the-running-session). [Codex sandbox and approvals](https://learn.chatgpt.com/docs/agent-approvals-security)
