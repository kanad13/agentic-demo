# Target Repository Helper Scripts (`030-template/040-scripts/`)

## Purpose

Provides deterministic Bash helpers copied into `demo-repo/scripts/` so any agent harness creates isolated Git worktrees and manages multi-port Vite servers reliably.

## Start Here

Inspect `create_worktree.sh` for symlinked worktree creation and `launch_servers.sh` for multi-port startup with HTTP readiness checks.

## Contents

- [AGENTS.md](AGENTS.md) — Local rules for target-repo helper scripts.
- `create_worktree.sh` — Creates a Git worktree under `.worktrees/<name>` and symlinks `web/node_modules`.
- `launch_servers.sh` — Launches detached Vite dev servers for all three FE worktrees on distinct ports and verifies HTTP 200 readiness.
- `stop_servers.sh` — Stops running Vite servers tracked in `.worktrees/.server_pids`.

## Navigation

- Parent: [../README.md](../README.md)
- Outer materializer scripts: [../../040-scripts/README.md](../../040-scripts/README.md)
