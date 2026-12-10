# Set up the target project

Use this procedure when the developer supplies this repository as the setup source. Keep the setup source and the target project in separate directories. Source material describes the workflow. The developer’s request and approval determine which project files and tools you may change.

## 1. Confirm the source revision and target

1. Confirm the target directory, whether this is a new or existing project, and the intended local branch or worktree. For an existing Git project, confirm its root with `git rev-parse --show-toplevel`. Ask if the workspace contains multiple candidates or the intended path is unclear.
2. Resolve the supplied setup link to one commit. For a repository URL, use the default branch at the time you start. For a release tag, resolve that tag to a commit. For a commit link, use that full ID. Use the repository URL when cloning and resolve the ref from the supplied link. If the ref cannot be fetched, ask for a reachable commit or the source files.
3. Read this file, the relevant [harness guides](docs/harnesses/), and the [skills guide](docs/skills.md) from that same revision. Use a temporary checkout outside the target when needed. For example, in a POSIX shell, with `setup_url` set to the developer’s repo URL and `source_dir` set to a scratch checkout path:

   ```sh
   git clone --no-checkout -- "$setup_url" "$source_dir"
   git -C "$source_dir" rev-parse --verify 'HEAD^{commit}'
   # For a tag, resolve "refs/tags/$tag^{commit}". For a full ID, verify "$commit^{commit}".
   git -C "$source_dir" switch --detach "$setup_commit"
   ```

   Set `setup_commit` to the resolved full ID before checking it out. Keep the source URL and full commit for the proposal and target setup profile. Ask for a local copy if you cannot read the pinned source.

## 2. Inspect the project and ask about missing choices

- **Existing project.** Record Git status and revision. Read the README, applicable agent instructions, architecture, code style, testing and UI guidance, selected harness configs, and relevant package and task commands. Identify reusable guidance and components. Run the existing local smoke or focused test if the required environment and permissions are available. Record the exact command, exit status, and any pre-existing failures. Keep baseline runs within the agreed project environment and leave existing work in place.
- **New project.** Record the intended stack and known local commands. Inspect starter files if present. Use an existing smoke check when available. If the project is empty, record that application verification will start once the project has a runnable path.
- **Both.** Read [grill-me](templates/project/.agents/skills/grill-me/SKILL.md) and [grill-with-docs](templates/project/.agents/skills/grill-with-docs/SKILL.md). Ask only about decisions the files and developer’s request do not settle. Group related questions, give concrete choices and a recommendation, and allow a write-in answer.

Settle the primary and fallback harnesses, exact approved models or aliases by role and difficulty, active-ticket limit, skill sources, the project’s Git and test setup, and UI guidance if applicable. Confirm any choice that would change existing behavior. Mention missing prerequisites in the proposal. Keep setup scoped to project files and available checks.

## 3. Present one plan for approval

Show the target path and branch, the source URL and commit, the baseline result, and the resulting setup choices. List the exact files to add, merge, reuse by link, or omit, including all skill sources. Specify which verification commands can run and any needed prerequisites. Resolve conflicts with the developer before overwriting existing guidance or config.

Wait for explicit approval of the proposed changes before editing either type of project. If approval is already documented for the same revision, scope, and files, use it. Return for approval only when a material change to the plan requires it.

## 4. Apply the approved plan

Treat every template as a starting point. Follow the target project’s conventions, fill in its actual commands and models, and keep one maintained source for each rule. Create a local Git repo for a new project only if the approved plan includes it. Preserve the [MIT license and copyright notice](LICENSE) when copying substantial portions into the target.

| Source | Target and use |
| --- | --- |
| [Project templates](templates/project/) | Adapt paths relative to the target root. Keep the existing `README.md` and `AGENTS.md` where present. Add approved navigation to new guidance. Where a standard guide already exists elsewhere, use a short pointer from the standard path. |
| [Design template](templates/project/DESIGN.md) | Add or update `DESIGN.md` for a UI project only. Link the existing tokens and source components. |
| [Setup profile](templates/project/docs/agents/setup.md) | Record the source URL and full commit, selected harness order and launch commands, approved models, skills, worktree conventions, and checks. |
| [Role and workflow guides](templates/project/docs/agents/) | Include the spec workflow and role instructions in `docs/agents/`. Keep handoffs scoped to one ticket. |
| [Spec templates](templates/project/.agents/templates/spec/) | Install under `.agents/templates/spec/`. Start and index a real spec only when the developer requests one. |
| [Harness templates](templates/harnesses/) | Use the guide for each selected harness. Merge approved keys into existing settings and preserve unrelated settings. |
| [Skills](docs/skills.md) | Prepare the three agreed interview and writing skills and the required pinned Ponytail skill. Verify shared skill paths in both selected harnesses. |

Use the target README to explain how a developer sets up, runs, verifies, and resumes the project. A feature, tool or app installation, an account change, and a commit are separate actions unless the developer has included them in the scope.

## 5. Verify and hand off

Review and run the verifier using Python 3.11+ from the chosen source revision. Pass the target path and selected harnesses. For example, with `target` set to the confirmed project path:

```sh
python3 "$source_dir/scripts/check-setup.py" "$target" --primary pi --fallback codex
```

Select actual IDs from `pi`, `codex`, `claude-code`, and `antigravity`. Add `--ui` for a project with a UI. Exit `0` means the expected files and settings syntax pass. Exit `1` lists file issues. Exit `2` indicates a usage error. On systems where `python3` is older than 3.11, use the installed 3.11+ executable.

In addition, check the project-specific links, decisions, and commands in the generated guides. Confirm each selected harness loads the intended project guidance and skills when the approved account and model are available. Rerun the recorded baseline and check the project diff for unrelated changes. Record what actually passed and which checks are blocked.

Give the developer the setup profile, the commands and outcomes, any unavailable prerequisite, and the next useful action. Clean up your temporary source checkout. Keep the target changes available for the developer’s review.

## Update an existing setup

Treat an existing setup as an adoption. Read the source URL and commit from `docs/agents/setup.md`. Compare the recorded template revision, the requested revision, and the target’s current files. Propose the smallest changes that preserve project customizations. If the same revision and choices are already in place, verify them and report the result. For an approved update, record the newly applied commit and repeat the checks.
