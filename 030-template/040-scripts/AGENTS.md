# Target Helper Scripts Instructions (`030-template/040-scripts/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `030-template/040-scripts/`.

## Scope Guard

- Keep only portable Bash scripts copied into `demo-repo/scripts/` here. Never place outer-repo materializer or reset scripts here; store those in [../../040-scripts/README.md](../../040-scripts/README.md).

## Local Rules

- Every script starts with `#!/usr/bin/env bash` and `set -euo pipefail`.
- Never hardcode absolute host paths; resolve repository root relative to `BASH_SOURCE[0]`.
- Keep scripts idempotent so re-running after a partial failure recovers cleanly.
- **Articulation:** Keep status output concise and machine-readable for autonomous agents per root [../../AGENTS.md](../../AGENTS.md).
