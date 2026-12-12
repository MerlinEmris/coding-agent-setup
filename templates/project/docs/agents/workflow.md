# Plan, run, and resume work

Use the [spec index](../specs/README.md), [setup profile](setup.md), and [role instructions](roles/). The supervisor maintains the spec branch and ticket checkpoints.

## Plan and dispatch

1. The planner uses Grill With Docs with the relevant code, tests, and project decisions. Ask about open decisions with concrete choices and a write-in option. Give each ticket one observable outcome across the layers it needs, with a repeatable check for each criterion.
2. Link blocking tickets and identify independent work. Check that the graph is acyclic and the tickets can use separate files, ports and test data. The supervisor assigns approved implementer and tester models by capability and difficulty, with a fallback when available.
3. Get developer approval for the plan, including assignments. Agree whether verified commits may merge into the local spec branch and when cleanup is authorized. Start a ticket when its prerequisites have passed checks on the spec branch and a slot is open.
4. Use a local spec branch and a separate branch and worktree for each active ticket. Record the dependency commands, working directories, services, ports, and test data for each worktree. Prepare them as agreed in the plan. Copy only approved development or test environment files. Check that each destination is ignored with `git check-ignore -q -- .env` and untracked with `git ls-files -- .env` for the actual file path. Keep secret values out of logs and checkpoints.

## Implement

1. Start a fresh implementer session with the role file, ticket outcome, criteria, write scope, exact base, relevant paths, and check commands. Load referenced code and docs as needed. Keep long logs and broad repository summaries out of the handoff.
2. Write or update the focused test first if the behavior lacks one. Run it against the base behavior and record why it fails. For prose, use a repeatable check that demonstrates the gap. Resolve unrelated dependency and environment errors before treating a run as red.
3. Make the smallest complete change. Rerun the same test to capture green, then run relevant regressions. Return the diff and evidence to the supervisor for review and a clean candidate commit.
4. If context pressure makes it hard to track the criteria or code, checkpoint the revision, touched paths, verified progress, and next check. Start a fresh session with those inputs. Split remaining criteria when a focused restart still leaves too much work in one ticket.

## Verify independently

Start a fresh tester session at the clean candidate revision. The primary harness can run both roles in separate sessions. The supervisor gives the tester the criteria and checks and retains the implementer's logs and verdicts in the checkpoint.

A minimal tester handoff can use the following structure.

```text
Read docs/agents/roles/tester.md.
Ticket <id> with candidate <full commit> in <test checkout>.
Check <criterion and expected result> using <command and working directory>.
Relevant files <paths>. Regressions <commands>. Constraints <test environment and allowed tools>.
Return the observed result for each criterion and the checkout status.
```

Confirm the full revision and clean Git status before and after testing. Use the harness's read-only controls when they allow the checks. If checks need to write or start services, use the agreed isolated test checkout and test resources. Report any unexpected change or unavailable check to the supervisor. A changed candidate needs fresh evidence.

## Switch or resume a role

If a role cannot run due to model availability, a rate limit, or missing tool capability, record the failure and last safe revision. Start a fresh session using the approved fallback or another approved model that fits the role. Verify the actual model used. If no assignment is available, keep the ticket blocked and ask the developer. Keep existing permission decisions in effect.

The supervisor maintains the checkpoint in the spec worktree. Record the base, implemented and tested revisions, check results, dirty paths, owned processes, blocker, and next action. On resume, reconcile the record with `git worktree list`, `git status --short --untracked-files=all` and `git rev-parse HEAD`. Preserve unexpected changes and check their origin before continuing.

Pause a ticket after two attempted fixes leave the same failure. Record both outcomes and ask the developer. Continue independent eligible tickets. When splitting a ticket, preserve tested progress, add independently verifiable tickets for the remaining outcomes, and update downstream dependencies to point to the work that delivers each prerequisite. Ask before changing accepted scope or criteria.

## Integrate and clean up

1. Merge the authorized, independently verified commit into the local spec branch. Check the merged revision before unblocking dependents.
2. With cleanup approval, stop only ticket-owned processes and services. Remove the clean worktree and merged branch after confirming the integrated changes are preserved.
3. Present the exact integrated candidate, check results, and manual verification steps. Get separate approval of that revision before merging into the local target branch or cleaning up the spec worktree. If the candidate changes or a fast-forward is unavailable, verify the integrated result and get approval for that revision.
