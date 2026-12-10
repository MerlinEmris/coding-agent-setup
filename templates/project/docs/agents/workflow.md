# Plan, run, and resume work

Use the [spec index](../specs/README.md), the project’s [setup profile](setup.md), and the [role instructions](roles/). The supervisor keeps the spec branch and ticket checkpoints up to date.

## Plan and dispatch

1. The planner uses `grill-with-docs` to inspect the relevant code, tests, and decisions. Interview the developer about open decisions with concrete choices and a write-in option. Give each ticket one observable outcome that can be tested on its own, including all layers required to deliver it.
2. Link blocking tickets, identify which can run in parallel, and note shared files, ports, or data. Verify the graph is acyclic and every acceptance criterion has a check. From the approved model list, the supervisor assigns primary and fallback models to each ticket’s implementer and tester based on difficulty.
3. Get developer approval for the plan and ask whether verified tickets may merge into the local spec branch and whether cleanup is authorized. Start an eligible ticket only when its prerequisites have passed checks on the spec branch and the project has an open slot.
4. Use one local spec branch and separate ticket branches and worktrees. Give each worktree isolated test resources. Copy approved development or test `.env` files only when required. Confirm destination files are ignored with `git check-ignore -q -- .env` and untracked with `git ls-files -- .env` before copying. Keep secret values out of logs and checkpoints.

## Implement and verify

- Start a fresh implementer session with its role, ticket, exact base, relevant paths, constraints, and required checks. Run the acceptance check before editing. Confirm it fails for the intended reason, then repeat it after the smallest complete change and run relevant regressions. For prose-only changes, use a repeatable procedure with explicit failure and success results.
- Start a separate fresh tester session with the ticket, exact clean implementation commit, and check commands. The tester runs checks independently and reports the observed result and verdict for every criterion, including regressions. Retest any changed commit before integration.
- If the primary harness cannot run the role, record the failure and resume the same role in a fresh fallback session using an approved model and the checkpoint. Ask the developer when no approved model fits. Record the actual harness, model, and outcome.

## Recover and integrate

1. Maintain each checkpoint in the spec worktree only. Record the status, base, implemented and tested revisions, check results, worktree, dirty files, owned processes, blocker, and next action. On resume, reconcile those facts against Git before dispatching. Pause a ticket after two attempted fixes leave the same failure. Record both outcomes and ask the developer. Continue independent eligible tickets.
2. Split oversized tickets only within approved scope. Preserve tested progress, add independently verifiable tickets for the remaining outcomes, and redirect downstream edges to the ticket that delivers each prerequisite. Ask before changing the accepted scope or criteria.
3. Merge the authorized, independently verified commit into the local spec branch. Run the relevant checks on the merged revision before unblocking dependents. With cleanup permission, stop only ticket-owned processes and services, then remove the clean worktree and merged branch after verifying the changes are preserved.
4. Present the exact spec candidate, the checks run, and manual verification steps to the developer. Obtain separate approval of that revision before merging into the local target branch or cleaning up the spec worktree. If the candidate changes or a fast-forward is no longer possible, recheck the integrated result and seek approval of the new revision.
