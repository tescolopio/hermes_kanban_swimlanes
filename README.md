# Kanban Swimlanes Plugin

This plugin adds a dedicated Kanban Swimlanes tab to the Hermes dashboard at `/kanban-swimlanes`.
It is packaged as a dashboard plugin, and the directory also satisfies the
general Hermes plugin contract (`plugin.yaml` + `__init__.py`) so it can be
published as a standalone installable plugin repository.

## What it ships

- Dashboard manifest: `plugins/kanban_swimlanes/dashboard/manifest.json`
- Frontend bundle: `plugins/kanban_swimlanes/dashboard/dist/index.js`
- Frontend styles: `plugins/kanban_swimlanes/dashboard/dist/style.css`
- Backend API: `plugins/kanban_swimlanes/dashboard/plugin_api.py`
- Dispatcher service template: `plugins/kanban_swimlanes/systemd/hermes-kanban-dispatcher.service`

## Current capabilities

- Status-column and project-swimlane board modes
- Persistent swimlanes, including empty swimlanes with no tasks yet
- Inline swimlane creation, double-click rename, and delete-empty swimlane flow
- Swimlane archive for hiding a project lane and archiving every task in it
- Permanent task deletion for accidental tasks, with a running-task guard
- Drag/drop and bulk task movement across statuses and swimlanes
- Multi-select mode with top-level bulk project reassignment
- Collapsible swimlane rows and collapsible stage columns
- Keyboard swimlane reordering, pinned swimlanes, and saved view presets
- Persisted UI state across reloads for swimlane layout preferences
- Live board updates through the plugin event stream

## Runtime model

The dashboard discovers this plugin from `dashboard/manifest.json` and mounts:

- UI tab at `/kanban-swimlanes`
- HTTP API under `/api/plugins/kanban_swimlanes/`
- Live event stream from `/api/plugins/kanban_swimlanes/events`

The backend API is intentionally thin and delegates to `hermes_cli.kanban_db` so the CLI, gateway, and dashboard all use the same persistence and task mutation paths.

## Standalone install shape

When this directory is published as its own Git repository, users can install it
with the standard plugin flow from the Hermes docs:

```bash
hermes plugins install owner/hermes-plugin-kanban-swimlanes --enable
```

That clones the repository into `~/.hermes/plugins/kanban_swimlanes/`. On the next
dashboard start, Hermes discovers `dashboard/manifest.json`, mounts the tab at
`/kanban-swimlanes`, serves the bundled assets, and exposes the plugin API under
`/api/plugins/kanban_swimlanes/`.

In this monorepo checkout, `plugins/kanban_swimlanes/` is the publishable subtree. To ship
it independently, push this directory as a dedicated plugin repository or export
it as a release artifact.

## Local run

Use the Hermes conda environment for local validation:

```bash
conda run -n hermes python -m hermes_cli.main dashboard --no-open --port 43119
```

Then open the dashboard and navigate to `/kanban-swimlanes`.

## Validation

Focused regression coverage for the plugin lives in:

- `tests/plugins/test_kanban_dashboard_plugin.py`
- `plugins/kanban_swimlanes/FEATURE_CHECKLIST.md`

Run it with:

```bash
HERMES_CONDA_ENV=hermes scripts/run_tests.sh tests/plugins/test_kanban_dashboard_plugin.py
```

## Packaging checklist

Before handing this plugin off or cutting a release:

1. Confirm `plugins/kanban_swimlanes/dashboard/manifest.json` still satisfies the dashboard-plugin contract (`name`, `label`, `tab.path`, `entry`, `css`, `api`) and that each referenced asset exists.
2. Re-run the focused kanban plugin tests.
3. Verify the dashboard serves the current `dist/index.js` and `dist/style.css` assets.
4. Smoke-test `/kanban-swimlanes` in both board modes, including swimlane archive, task delete, swimlane pins, and saved view presets.
5. Run through `plugins/kanban_swimlanes/FEATURE_CHECKLIST.md` for the submission pass, then use `dashboard_project_swimlane_manual_qa.md` for the longer demo walkthrough if needed.

## Notes

- This plugin assumes the dashboard is bound to localhost. The plugin API docstring in `plugin_api.py` documents the security implications of exposing dashboard plugin routes on a non-localhost host.
- Frontend work is currently dist-first in this repository, so UI changes are made directly in `dist/index.js` and `dist/style.css`.