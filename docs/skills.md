# Choose and verify project skills

Use [grill-me](../templates/project/.agents/skills/grill-me/SKILL.md) to resolve decisions, [grill-with-docs](../templates/project/.agents/skills/grill-with-docs/SKILL.md) to check plans against project evidence, and [unslop](../templates/project/.agents/skills/unslop/SKILL.md) for human-facing prose. Use Ponytail for every coding task to keep changes focused.

## Interview and writing skills

Choose the local equivalents under [the project skills template](../templates/project/.agents/skills/) or individually reviewed upstream versions. Use one intended copy per skill and have both selected harnesses load it through native discovery or an explicit file reference. Record each ID, path, source, and exact upstream commit in the project setup profile.

The upstream versions are optional. Read the intended skill and its dependencies at a pinned commit before copying. Preserve any license and notices that apply. [Matt Pocock’s skills](https://github.com/mattpocock/skills) · [Cursor’s Unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) · [Andrej Karpathy skills](https://github.com/multica-ai/andrej-karpathy-skills)

## Pin Ponytail

Use the [reviewed Ponytail revision](https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md). Include it in the project’s approval plan. If the project has a copy, compare it to the reviewed revision and preserve it unless an update is approved. For an approved new copy, use this command from the target root:

```sh
mkdir -p .agents/skills/ponytail
curl -fL 'https://raw.githubusercontent.com/DietrichGebert/ponytail/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md' \
  -o .agents/skills/ponytail/SKILL.md
curl -fL 'https://raw.githubusercontent.com/DietrichGebert/ponytail/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/LICENSE' \
  -o .agents/skills/ponytail/LICENSE
```

If network access is unavailable, use a reviewed copy from the same revision when one is supplied. Record an unavailable copy as a setup blocker. Preserve the upstream license and record the full commit. Ask coding roles to load Ponytail from the verified project path.

## Add tools when a ticket needs them

Start with the project’s scripts, tests, and CLI tools. Use [Impeccable](https://github.com/pbakaus/impeccable) when the ticket needs design guidance. Use [Graphify](https://github.com/Graphify-Labs/graphify) when a code relationship map would answer the question.

If the local route cannot handle browser automation or version-specific library docs, consider [Playwright MCP](https://github.com/microsoft/playwright-mcp) or [Context7](https://github.com/upstash/context7) respectively. Agree on the connector in the ticket, pin the version where applicable, configure it at project scope, and supply credentials through the environment. Verify it on a harmless task and remove or disable the ticket-owned entry after use.
