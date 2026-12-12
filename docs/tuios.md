# Run a role in TUIOS

Use TUIOS if it is already installed and the developer chooses it for the project. Record the local server and session names in the setup profile. Give each project a short, distinct server name, such as `cas-demo`, and start each fresh role in its own window.

With `project_server`, `session_name`, and `ticket_worktree` set, create the session once. Start the implementer in the ticket worktree. This example uses Pi with `role_model` and `handoff` set as in the [Pi guide](harnesses/pi.md).

```sh
tuios --server "$project_server" new "$session_name" --detach --cwd "$ticket_worktree"
tuios --server "$project_server" new-window implementer -s "$session_name" \
  --cwd "$ticket_worktree" -- pi --model "$role_model" \
  @docs/agents/roles/implementer.md "$handoff"
tuios --server "$project_server" attach "$session_name"
```

After the supervisor freezes the candidate, set `test_worktree` to the isolated test checkout, `role_model` to the tester's model, and `handoff` to the ticket, exact commit, and independent checks. Run the tester launch from another terminal or after detaching.

```sh
tuios --server "$project_server" new-window tester -s "$session_name" \
  --cwd "$test_worktree" -- pi --model "$role_model" \
  @docs/agents/roles/tester.md "$handoff"
```

Give concurrent tickets distinct window names. For another harness, use its [launch command](harnesses/) after `--` with `--cwd` set for the role. Verify the directory, guidance, model, and effective tool permissions in each window. Set restrictions in the harness or test environment. With cleanup approval, close only ticket-owned windows and stop only project-owned processes that have finished. [TUIOS CLI reference](https://tuios.dev/docs/cli-reference)
