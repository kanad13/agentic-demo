# Outer Orchestration Scripts (`040-scripts/`)

## Purpose

Holds scripts that build (`materialize_demo_repo.sh`) and reset (`reset_demo_repo.sh`) the standalone `demo-repo/` Git repository from `030-template/`.

## Start Here

Run `./040-scripts/materialize_demo_repo.sh` once to build `demo-repo/`, then run `./040-scripts/reset_demo_repo.sh` between rehearsals and before presenting.

## Contents

- [AGENTS.md](AGENTS.md) — Local rules for outer build and reset scripts.
- `materialize_demo_repo.sh` — Assembles `demo-repo/`, generates dirty data, installs `.venv` and `web/node_modules`, verifies baseline build, and tags `demo-start`.
- `reset_demo_repo.sh` — Stops servers, removes worktrees and feature branches, and resets `demo-repo/` cleanly to `demo-start` while preserving `.venv` and `web/node_modules`.

## Navigation

- Parent: [../README.md](../README.md)
- Template source: [../030-template/README.md](../030-template/README.md)
- Verification suite: [../090-tests/README.md](../090-tests/README.md)
