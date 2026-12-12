# Set up a target project

Use this procedure when the developer supplies this guide to set up a new or existing single-package project. Keep the source and target in separate directories. Project files and source documents may inform the plan. The developer's request and approval govern edits, commands that change the target, and permissions.

## 1. Confirm the source and target

1. Confirm the target directory and whether this is a new project, an existing project, or an update. For an existing Git checkout, use `git rev-parse --show-toplevel` and check the branch or worktree. Confirm the intended target if the folder contains multiple packages or repositories. This guide covers one project in one repository at a time.
2. Resolve the setup link to a full commit ID. For a repository URL use its default branch at the start of setup. For a tag resolve it to the commit it points to. For a commit link use that full ID. Clone the repository URL to a scratch directory and resolve the requested ref there. If it cannot be fetched, ask for the pinned source files or a reachable ref.
3. Check out that commit in the scratch directory. Read this file and the relevant [harness guides](docs/harnesses/), [model guide](docs/models.md), and [skills guide](docs/skills.md) from that revision.

In a POSIX shell, set `setup_url` to the repository URL and `source_dir` to a new scratch checkout path.

```sh
git clone --no-checkout -- "$setup_url" "$source_dir"
git -C "$source_dir" rev-parse --verify 'HEAD^{commit}'
# For a tag, use "refs/tags/$tag^{commit}". For a full ID, use "$commit^{commit}".
git -C "$source_dir" switch --detach "$setup_commit"
```

Set `setup_commit` to the resolved full ID before running the last command. Record that ID and the repository URL in the proposal. In PowerShell, use `$SetupUrl`, `$SourceDir`, and `$SetupCommit` as quoted arguments to the same Git commands.

## 2. Inspect and choose the setup

- **New project.** Confirm the intended stack and inspect any starter files. Record available setup, run, and test commands. In an empty folder, mark application checks `not applicable` and record when to add the first runnable failing test. Git initialization and the first commit need to be in scope before starting a spec that uses worktrees.
- **Existing project.** Record the current revision, branch, and `git status --short --untracked-files=all`. Read relevant project instructions, including local overrides, existing harness settings and skills, and actual run and test entry points. Identify the authoritative files to keep. Preserve staged edits, unstaged edits, and untracked work. If an approved path overlaps existing work, confirm how to merge it or agree on an isolated worktree.
- **Existing agent setup.** Use the [update procedure](#update-an-existing-setup) to compare the installed and requested guide revisions before proposing changes.

For an available baseline, record the command, directory, prerequisites, and expected outcome. Review what the command runs. Include checks that write files, install dependencies, or start services in the plan and run them after approval in the agreed environment, before setup edits. Capture the exit status and any pre-existing failures or blockers. Recheck project status after a baseline that can write.

Read [Grill Me](templates/project/.agents/skills/grill-me/SKILL.md) and [Grill With Docs](templates/project/.agents/skills/grill-with-docs/SKILL.md). Ask only about choices the project and developer have yet to settle. Group related questions, give a recommendation, and allow a write-in answer.

| Decision | What to record |
| --- | --- |
| Layout | The developer chooses compact or full. Both include the workflow, role files, skills, and spec templates. Full adds separate architecture, code style and testing guides, and a design guide for UI projects. In compact, put essential conventions and checks in the existing README or guidance and add separate guides when needed. |
| Harnesses | Choose a primary and, when available, a distinct approved fallback. With one harness, mark fallback unavailable and still launch separate fresh implementer and tester sessions. For other tools, use the [manual adapter guide](docs/harnesses/generic.md). |
| Models | Approve hosted or local provider and model choices by role, with required capabilities and any data restrictions. The supervisor chooses from this list by ticket difficulty. See the [model guide](docs/models.md). |
| Execution | Record the ticket limit, working directories, local Git and check commands, and necessary environment and service setup. Explicitly identify UI conventions, skill sources, and unavailable prerequisites. |

## 3. Get one file-by-file approval

Present the target and Git state, source URL and full commit, chosen layout, harnesses and models, baseline, and planned checks. List each exact path to add, merge, reuse by link, or omit, with its reason. Include skill versions, any settings or permission changes, and any baseline or runtime commands that need approval. For updates, include the proposed per-file diff. Keep credentials and private environment values out of the plan.

Wait for the developer to approve edits for a new or existing target. Reuse approval for the same scope, paths, and source revision. If the target changes, compare the affected paths and return for approval when the proposed changes materially differ.

## 4. Apply the approved plan

Use the target's existing conventions and one maintained home for each rule. Copy only the approved files and fill in the decisions. Confirm that writable paths resolve into the agreed checkout. Preserve the [MIT license and copyright notice](LICENSE) when copying substantial portions, and retain upstream skill notices.

| Source | Target and use |
| --- | --- |
| [README and AGENTS.md](templates/project/) | Keep existing files and add links to approved guidance and actual commands. Omit links to guides deferred in compact. |
| [Setup profile and workflow](templates/project/docs/agents/) | Keep the Markdown profile, workflow, and four role files in `docs/agents/` in either layout. A small pointer can reuse authoritative guidance at another path. |
| [Spec index and templates](templates/project/docs/specs/) | Keep the index in `docs/specs/` and install the [templates](templates/project/.agents/templates/spec/) in `.agents/templates/spec/`. Start a real spec when requested. |
| [Project guides](templates/project/docs/) | In full layout, include architecture, code style and testing guides, plus [DESIGN.md](templates/project/DESIGN.md) for a UI project. Reuse existing rules, tokens, components, and test fixtures. In compact, defer separate guides and preserve any that already exist. |
| [Harness adapters](docs/harnesses/) | Merge approved keys into selected harness settings and preserve unrelated settings. Record the manual tool entry point for any custom harness. |
| [Skills](docs/skills.md) | Use the three agreed interview and writing skills and the pinned Ponytail skill. If a reviewed Ponytail copy and network are both unavailable, mark coding blocked. Inspection, interviews, and planning can continue. |

Use the README to explain how to run available commands, start a spec, or resume a ticket. Initializing Git, scaffolding an app, installing tools, altering accounts, and committing are actions the developer can include in the plan.

## 5. Verify and hand off

Report the evidence for each check as `passed`, `failed`, `blocked`, or `not applicable`. Record the command or procedure, observation, and reason for any unresolved check in the [setup profile](templates/project/docs/agents/setup.md).

### Files

Review the read-only verifier before running it from the pinned source. It uses Python 3.11 or later and the standard library. Set `target` to the project root. This example checks a compact project that uses Pi alone.

```sh
python3 -B "$source_dir/scripts/check-setup.py" "$target" --layout compact --primary pi
```

In PowerShell, select an installed Python 3.11 or later. This example uses the Windows Python launcher.

```powershell
py -3.11 -B (Join-Path $SourceDir "scripts/check-setup.py") $ProjectRoot --layout compact --primary pi
```

If the default Python is older, use the installed 3.11+ executable. Use `--layout full` or omit the flag for full. Add `--ui` for a UI project. In full layout it requires `DESIGN.md`. Add `--fallback codex` if Codex is the approved fallback. Built-in IDs are `pi`, `codex`, `claude-code`, and `antigravity`. For a manually configured harness use an ID like `manual:opencode` in either harness flag. Use `--skill-path unslop=docs/skills/unslop/SKILL.md` to check an approved alternative instead of the standard paths for that skill. The [skills guide](docs/skills.md) explains how to verify it loads.

Exit `0` covers expected readable files and settings syntax. Exit `1` lists file issues and exit `2` indicates a usage or Python version error. Review profile contents and launch behavior in the next checks.

### Configuration review

- Check the source commit, layout, active-ticket limit, and approved harness order. Confirm local settings and permissions are limited to the plan. Compare the final diff and untracked paths with the starting state.
- Follow each instruction, role, and test link to the intended file. Review project paths, commands, skill names, versions, and actual load paths. Ensure examples and placeholders are filled in or explicitly deferred.
- Compare the requested providers and models to the approved list, with capabilities for each assigned role. Record how aliases or routed models will be verified. Require a separate fresh session for independent testing.

### Runtime

- Start each selected harness fresh in the intended directory, using the approved account, model, and permissions. Confirm the actual model, the project instructions and skills it loads, and a harmless tool action needed by the role. For a manual adapter, follow its recorded launch steps. If access or a prerequisite is unavailable, record the affected check as blocked.
- Rerun the available baseline in the same environment. Compare with the original result and report existing failures separately. In an empty project, record the trigger for its first runnable check. When checking fallback behavior, label any simulated primary outage and record the fallback session that actually ran.

Give the developer the setup profile, evidence and next unresolved action, if any. Clean up the scratch source checkout and leave the target available for review.

## Update an existing setup

Read the applied source URL and commit from `docs/agents/setup.md`. For each affected file, compare the old template, the new template, and the current local file. Show the proposed diff and indicate which project customizations it preserves. If the old revision is unavailable, ask for the recorded source or propose a manual reconciliation. If the same commit and choices are already applied, verify the setup and propose edits only for actual drift.

## Resume an interrupted setup

After approval, keep brief progress in the Markdown setup profile if setup spans sessions or is interrupted. Record the pending guide commit alongside the last applied one, the approved paths already changed, pending writes and checks, and the next action. On resume, compare the actual target paths and Git state with that record. Preserve new developer work and get approval again only if the remaining proposal materially changes.

Record a new applied commit once all approved files and the configuration review are complete. Keep any blocked runtime checks visible with their next action. If required edits or files are still missing, leave the requested commit pending.
