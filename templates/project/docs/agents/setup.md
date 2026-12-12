# Agent setup

Shared project guidance lives in [AGENTS.md](../../AGENTS.md). Keep this profile as the record of project choices and verification.

## Setup source and state

- Guide URL and applied full commit — [source URL, applied commit or none, optional release tag].
- Layout — [compact or full, and whether UI guidance applies].
- Pending setup, if interrupted — [requested full commit, approved paths applied and remaining, outstanding checks, next action].

Compare the applied revision, the proposed revision, and existing project files before upgrading. Record the newly applied commit after the approved file changes and configuration review are complete.

## Harnesses and models

| Order | Harness and version | Settings and guidance paths | Fresh launch and check |
| --- | --- | --- | --- |
| Primary | [name, version] | [approved project paths] | [command or UI steps, working directory, model and permission checks] |
| Fallback | [distinct name, version, or unavailable] | [paths or not applicable] | [steps or not applicable] |

| Harness and provider | Requested model ID or alias | Hosted or local | Approved roles and ticket difficulty | Required capabilities and evidence |
| --- | --- | --- | --- | --- |
| [harness, provider or local runtime] | [exact ID or approved alias] | [hosted or local] | [roles and suitable ticket scope] | [observed model, relevant checks, limitations or status] |

- Record [the positive active-ticket limit, provider data restrictions and any approved alias or routing choices].
- Start implementer and tester in separate fresh sessions. If one harness is available, both roles may use it. Use a fallback only if its harness and model are approved for the role.
- If using TUIOS, record [the project server, session and role commands].

## Skills and checks

| Skill | Source and commit | Path by harness or explicit file reference |
| --- | --- | --- |
| [repeat for Grill Me, Grill With Docs, Ponytail and Unslop] | [source and pinned commit] | [actual paths] |

Record `passed`, `failed`, `blocked`, or `not applicable` for each step. Include the command or procedure, observed result, and next action for any blocker.

- [ ] Files — [read-only check command with layout, harnesses, and applicable flags].
- [ ] Configuration — [review profile, paths and links, skill sources, permissions and project diff against approval].
- [ ] Harness runtime — [each fresh launch, observed model, instructions, skill path, and harmless tool check].
- [ ] Project baseline — [original and comparison runs with command, cwd, environment, exit status and expected result, or the condition for the first runnable test].

## Worktrees and recovery

- Record [Git base, worktree location, dependency setup commands, test services and isolated ports or data]. Record approved ignored development or test file paths without their values.
- Record [process ownership, cleanup commands, and approval for ticket merges or cleanup].
- Use the [workflow](workflow.md) to recover a ticket and reconcile its last checkpoint with the current worktree.
