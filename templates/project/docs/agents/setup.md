# Agent setup

Use [the shared agent instructions](../../AGENTS.md) in both selected harnesses.

## Setup source

Record [the setup repository URL], [the full commit applied], and [an optional release tag]. When upgrading, compare that revision with the requested revision and the current project files.

## Harnesses and models

| Order | Harness | Project settings | Fresh session launch and setup check |
| --- | --- | --- | --- |
| Primary | [Pi, Codex, Claude Code, or Antigravity] | [Config paths and settings] | [Launch command and how to verify shared guidance loads] |
| Fallback | [A different harness] | [Config paths and settings] | [Launch command and how to verify shared guidance loads] |

- Record approved model IDs or aliases for each harness and role, grouped by ticket difficulty where it matters.
- Set the active-ticket limit to [number of concurrent tickets].
- If the developer uses TUIOS, record [server, session, and launch command for each selected harness].

Start the implementer and independent tester in separate fresh sessions in the primary harness. If it cannot run a role, the supervisor can start the same role in a fresh fallback session with an approved model and the role's context. Ask the developer if no suitable approved model is available.

## Skills and checks

- Record each skill’s ID, source, load path in both harnesses, and pinned commit for upstream skills. Include Ponytail on every coding task.
- Record [the setup check, baseline rerun, harness checks, and observed outcomes]. Keep the actual project test commands in the [testing guide](../testing.md).

## Worktrees and recovery

- Record [the approved Git base and worktree location, any approved ignored development or test environment files, and how to isolate ports and test data].
- Record [who owns ticket processes and worktree cleanup, and when merge and cleanup approval is required].
- Use the [spec workflow](workflow.md) to record, verify, and resume work.
