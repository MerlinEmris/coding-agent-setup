# Choose and verify project skills

Use [Grill Me](../templates/project/.agents/skills/grill-me/SKILL.md) for decision interviews, [Grill With Docs](../templates/project/.agents/skills/grill-with-docs/SKILL.md) for planning, and [Unslop](../templates/project/.agents/skills/unslop/SKILL.md) for human-facing prose. Use Ponytail for each coding task.

## Interview and writing skills

Use the project templates or a reviewed equivalent at a pinned upstream revision. Record the ID, source, commit, and path each selected harness uses. Prefer one canonical copy per skill. If a tool needs a different discovery directory, use a supported relative link, keep a reviewed copy in sync, or include the explicit file path in the role launch instructions. Review the skill and any scripts it references before use. Preserve applicable licenses and notices. [Agent Skills format](https://agentskills.io/specification) · [Matt Pocock's skills](https://github.com/mattpocock/skills) · [Cursor's Unslop](https://github.com/cursor/plugins/blob/main/pstack/skills/unslop/SKILL.md) · [Andrej Karpathy skills](https://github.com/multica-ai/andrej-karpathy-skills)

In each fresh harness, confirm the intended `SKILL.md` loads. Check its path when a built-in, user skill, or slash command shares the name. For example, Antigravity's built-in `/grill-me` asks one question at a time. Reference the project skill directly if the developer chose grouped questions. [Antigravity's command](https://antigravity.google/docs/commands/grill-me/) · [Discovery rules](https://antigravity.google/docs/customization-discovery/)

The file checker expects standard skill paths by default. For a skill with an approved alternative path, pass `--skill-path ID=relative/path/SKILL.md`. This substitutes the listed path for all the default checks for that skill, including the Claude Code path. Confirm actual discovery or explicit loading separately for each tool.

## Pin Ponytail

Use the [reviewed Ponytail revision](https://github.com/DietrichGebert/ponytail/blob/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md). Include it in the project's approval plan. If the project already has a copy, compare it with the pin and preserve it unless an update is approved.

For a new copy, set `skill_stage` to a scratch directory and download both files there. Copy both to the approved skill directory, normally `.agents/skills/ponytail/`, once both downloads succeed.

```sh
curl -fL 'https://raw.githubusercontent.com/DietrichGebert/ponytail/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/skills/ponytail/SKILL.md' \
  -o "$skill_stage/SKILL.md" &&
curl -fL 'https://raw.githubusercontent.com/DietrichGebert/ponytail/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10/LICENSE' \
  -o "$skill_stage/LICENSE"
```

In PowerShell, use `curl.exe` with the same URLs and check each download's exit code before copying. When offline, use a supplied copy of both files from the reviewed revision. If neither route is available, mark coding and the required skill check blocked. Continue inspection, interviews, and planning. Record the full commit and keep the upstream license alongside the skill.

## Add tools when a ticket needs them

Start with the project's scripts, tests, and CLI tools. Use [Impeccable](https://github.com/pbakaus/impeccable) when a design ticket benefits from it. Use [Graphify](https://github.com/Graphify-Labs/graphify) when a code relationship map would answer a question.

If local tools cannot cover browser automation or version-specific docs, consider [Playwright MCP](https://github.com/microsoft/playwright-mcp) or [Context7](https://github.com/upstash/context7). Agree on the connector, version, scope, and credentials for that ticket. Check the harness's project configuration location for the installed version. For example, Pi supports `.pi/mcp.json` and Antigravity supports `.agents/mcp_config.json`. Antigravity's `agy mcp add` writes user settings. Confirm the connection on a harmless task and remove or disable ticket-owned entries after use. [Pi MCP](https://docs.pi.dev/latest/mcp) · [Antigravity MCP](https://antigravity.google/docs/mcp/)
