# Demo Repository Template (`030-template/`)

## Purpose

Holds all source assets that `040-scripts/materialize_demo_repo.sh` assembles into the standalone `demo-repo/` Git repository.

## Start Here

Inspect [010-docs/README.md](010-docs/README.md) for the instructions and specs shipped inside `demo-repo/`, then [020-data/README.md](020-data/README.md) for the synthetic dirty-data generator.

## Contents

- [AGENTS.md](AGENTS.md) — Scope guard and rules for template assets.
- [010-docs/](010-docs/README.md) — Target `README.md`, `AGENTS.md`, domain cleaning rules, and UI design specification.
- [020-data/](020-data/README.md) — Deterministic synthetic e-commerce dirty-data generator (`generate_raw_data.py`).
- [030-web/](030-web/README.md) — Pre-scaffolded Vite + React + TypeScript + Tailwind + Recharts shared UI shell.
- [040-scripts/](040-scripts/README.md) — Helper scripts (`create_worktree.sh`, `launch_servers.sh`, `stop_servers.sh`) bundled into `demo-repo/scripts/`.

## Navigation

- Parent: [../README.md](../README.md)
- Materializer scripts: [../040-scripts/README.md](../040-scripts/README.md)
- Playbook: [../020-playbook/README.md](../020-playbook/README.md)
