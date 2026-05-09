# Kanban Swimlanes Feature Checklist

Use this as the final manual verification list before submitting the Kanban Swimlanes plugin.
It is intentionally checklist-first, so you can walk the UI and mark each feature off.

## Setup

- [ ] Start the dashboard with the plugin enabled:

```bash
conda run -n hermes python -m hermes_cli.main dashboard --no-open --port 43119
```

- [ ] Open `/kanban-swimlanes` in the dashboard.
- [ ] Confirm the `Kanban` tab appears under the plugin section in the navigation.
- [ ] Confirm the board loads without console-visible or UI-visible errors.

## Board Basics

- [ ] `Board mode` switches between `Status columns` and `Project swimlanes`.
- [ ] `Search` filters visible cards without a full page reload.
- [ ] `Tenant` filter updates the board immediately.
- [ ] `Assignee` filter updates the board immediately.
- [ ] `Show archived` reveals archived tasks and hides them again when turned off.
- [ ] `Lanes by profile` still works without breaking the rest of the board.
- [ ] `Refresh` reloads the board successfully.
- [ ] `Nudge dispatcher` can be clicked without breaking the board.

## Task Creation And Editing

- [ ] Create a task with a project value and confirm it shows the project badge.
- [ ] Create a task without a project value and confirm it later appears in `No project` swimlane mode.
- [ ] Open a task drawer from a card successfully.
- [ ] Edit the task title from the drawer and confirm the board updates.
- [ ] Edit the task description from the drawer and confirm it persists.
- [ ] Edit the assignee from the drawer and confirm it persists.
- [ ] Edit the priority from the drawer and confirm it persists.
- [ ] Edit the project from the drawer and confirm the card moves to the correct swimlane.
- [ ] Clear the project from the drawer and confirm the card moves to `No project`.
- [ ] Add a comment from the drawer and confirm it appears in the comment list.
- [ ] Add and remove a parent or child dependency from the drawer successfully.

## Swimlane Features

- [ ] `Add swimlane` creates a new persistent swimlane with a unique default name.
- [ ] Double-clicking a swimlane name enters inline rename mode.
- [ ] Renaming a swimlane updates the header and associated tasks.
- [ ] An empty swimlane can be deleted with the dedicated delete control.
- [ ] A non-empty swimlane can be archived with the dedicated archive control.
- [ ] A swimlane that still has archived tasks shows `Archive` rather than `Delete`.
- [ ] Empty swimlanes remain visible after refresh when not deleted.
- [ ] Archived swimlanes disappear from the default board and reappear when `Show archived` is enabled.
- [ ] In `Project swimlanes` mode with `Show archived` enabled, an `Archived` vertical appears at the far right of each swimlane.
- [ ] The `No project` swimlane is present and works as the null-project bucket.
- [ ] Swimlane collapse toggles work and re-expand cleanly.
- [ ] Collapsed swimlane sizing stays compact and readable.
- [ ] Swimlane drag handles are present in project-swimlane mode.
- [ ] Drag-and-drop swimlane reordering works.
- [ ] `Alt+ArrowUp` and `Alt+ArrowDown` reorder swimlanes from the keyboard.
- [ ] Pinning a swimlane with the star keeps it ahead of unpinned swimlanes.
- [ ] Pinned swimlane state survives a page refresh in the same browser profile.

## Stage And Layout Features

- [ ] Individual stage collapse toggles work.
- [ ] `Expand all stages` expands every stage.
- [ ] `Collapse all stages` collapses every stage.
- [ ] Collapsed stage headers remain readable in the compact layout.
- [ ] Stage resize handles work.
- [ ] Adjusted stage widths persist after refresh.
- [ ] Board mode, collapsed stages, and collapsed swimlanes persist after refresh.

## Task Movement And Bulk Actions

- [ ] Dragging a card to another status updates its status correctly.
- [ ] Dragging a card to another swimlane updates its project correctly.
- [ ] `Select mode` enables multi-select behavior.
- [ ] Bulk status changes apply to all selected tasks.
- [ ] Bulk project move applies to all selected tasks.
- [ ] Bulk move to `No project` clears the explicit project value.
- [ ] Bulk `Delete` appears in the selected menu when one or more tasks are selected.
- [ ] Bulk `Delete` permanently removes selected non-running tasks.
- [ ] Bulk `Delete` skips selected running tasks without aborting deletion of other selected tasks.
- [ ] Clearing selection returns the board to normal interaction state.

## Presets And Personal View State

- [ ] Entering a preset name enables `Save view` when the current state is saveable.
- [ ] Saving a preset stores the current local board configuration.
- [ ] Selecting a saved preset restores the expected board state.
- [ ] `Delete view` removes the selected preset.

## Task Lifecycle Guardrails

- [ ] `Archive` still works for tasks that should be retained historically.
- [ ] `Archive` on a swimlane archives all tasks in that swimlane.
- [ ] `Delete` in the task drawer permanently removes an accidental non-running task.
- [ ] After deletion, the task disappears from the board rather than moving to `archived`.
- [ ] A running task shows the delete guard and cannot be deleted.

## Final Submission Checks

- [ ] [plugins/kanban_swimlanes/dashboard/manifest.json](/home/xbyooki/.hermes/kanban/workspaces/t_f430169c/plugins/kanban_swimlanes/dashboard/manifest.json) still matches the shipped assets and routes.
- [ ] [plugins/kanban_swimlanes/dashboard/dist/index.js](/home/xbyooki/.hermes/kanban/workspaces/t_f430169c/plugins/kanban_swimlanes/dashboard/dist/index.js) and [plugins/kanban_swimlanes/dashboard/dist/style.css](/home/xbyooki/.hermes/kanban/workspaces/t_f430169c/plugins/kanban_swimlanes/dashboard/dist/style.css) are the files actually being served by the dashboard.
- [ ] Focused regression tests pass:

```bash
HERMES_CONDA_ENV=hermes scripts/run_tests.sh tests/plugins/test_kanban_dashboard_plugin.py
```

- [ ] Wider contribution-readiness slice passes:

```bash
HERMES_CONDA_ENV=hermes scripts/run_tests.sh tests/hermes_cli/test_kanban_db.py tests/hermes_cli/test_web_server.py::TestDashboardPluginManifestExtensions tests/plugins/test_kanban_dashboard_plugin.py
```

- [ ] If you want the longer walkthrough version instead of the checklist version, also run [dashboard_project_swimlane_manual_qa.md](/home/xbyooki/.hermes/kanban/workspaces/t_f430169c/dashboard_project_swimlane_manual_qa.md).