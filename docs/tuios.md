# Run a role in TUIOS

Use TUIOS if it is already installed and the developer chooses it for that project. Record the local server and session names in the setup profile. Give each project a short, distinct server name, such as `cas-demo`, and start each fresh role in its own window.

With `project_server`, `session_name`, and `ticket_worktree` set for the project, create the session once. Run the chosen harness command in a window from the ticket worktree. This example uses Pi with `role_model` and `handoff` set as in the [Pi guide](harnesses/pi.md).

```sh
tuios --server "$project_server" new "$session_name" --detach --cwd "$ticket_worktree"
tuios --server "$project_server" new-window implementer -s "$session_name" \
  --cwd "$ticket_worktree" -- pi --model "$role_model" \
  @docs/agents/roles/implementer.md "$handoff"
tuios --server "$project_server" attach "$session_name"
```

For another harness, use its [launch command](harnesses/) after `--`. Verify the pane starts in the intended worktree and the harness reports the approved model and loads the project’s guidance. Give the tester a new window with the tester role. With cleanup approval, close only the ticket-owned windows and stop only project-owned processes that have finished. [TUIOS CLI reference](https://tuios.dev/docs/cli-reference)
