# Northstar Commerce Analytics

Internal analytics workspace for cleansing a legacy e-commerce data migration (`data/raw/`) and publishing interactive operational and executive dashboards (`web/`).

## Repository Layout

| Path | Role |
| :--- | :--- |
| `AGENTS.md` | Engineering standards, worktree rules, and verification commands. |
| `docs/domain-notes.md` | Business rules, FX conversion rates, and quarantine criteria for raw data. |
| `docs/ui-spec.md` | Shared visual design system, reusable React primitives, and per-dashboard requirements. |
| `data/raw/` | Immutable raw legacy exports (`orders.csv`, `customers.csv`, `products.json`). |
| `pipeline/` | Python (`pandas` + `pytest`) cleansing pipeline and automated data-quality tests. |
| `web/` | Pre-configured Vite + React + TypeScript + Tailwind + Recharts dashboard shell. |
| `scripts/` | Worktree creation (`create_worktree.sh`) and multi-server launchers (`launch_servers.sh`, `stop_servers.sh`). |

## Quick Commands

```bash
# Run Python data pipeline and tests (pre-installed in .venv)
.venv/bin/python pipeline/clean_data.py
.venv/bin/pytest

# Typecheck and build the React dashboard shell (dependencies pre-installed)
npm --prefix web run typecheck
npm --prefix web run build

# Create an isolated FE worktree with symlinked node_modules
./scripts/create_worktree.sh ui-quality feat/ui-quality

# Launch and stop all 3 dashboard dev servers on ports 5174, 5175, 5176
./scripts/launch_servers.sh
./scripts/stop_servers.sh
```
