# Outer Scripts Instructions (`040-scripts/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `040-scripts/`.

## Scope Guard

- Keep only outer-repository automation scripts (`materialize_demo_repo.sh`, `reset_demo_repo.sh`) here. Never place scripts copied inside `demo-repo/` here; store those in [../030-template/040-scripts/README.md](../030-template/040-scripts/README.md).

## Local Rules

- Start every script with `#!/usr/bin/env bash` and `set -euo pipefail`.
- Never copy defect answer manifests or outer-repo speaker notes into `demo-repo/`.
- Keep `reset_demo_repo.sh` fast (<2 seconds) by preserving gitignored `.venv/` and `web/node_modules/`.
- **Articulation:** Keep console output clear and actionable per root [../AGENTS.md](../AGENTS.md).
