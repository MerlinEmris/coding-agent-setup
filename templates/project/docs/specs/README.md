# Project specs

Start here when the developer requests a spec. Use the agreed Git base and the [workflow](../agents/workflow.md). If the repository has no first commit, agree on the tracked baseline before creating ticket worktrees. You can draft the spec while the base is pending.

Use one folder per approved outcome under `docs/specs/<spec-slug>/`. Copy the [spec and ticket templates](../../.agents/templates/spec/) into the folder. Name each ticket `tickets/<id>-<slug>.md` and link it from `spec.md` with its blocking dependencies. Keep the criteria and commands in the spec and tickets.

Add each spec with a link to its `spec.md` and its working branch. To resume, read the ticket checkpoint on that spec branch and compare it to the worktree and current revision.
