# Repository Instructions (`AGENTS.md`)

Read `docs/domain-notes.md` before writing data pipeline code and `docs/ui-spec.md` before writing frontend code.

## Standing Engineering Standards

### 1. Pre-Installed Environments (Do Not Reinstall)
- Python 3.12 with `pandas` and `pytest` is pre-installed in `.venv/`. Always invoke `.venv/bin/python` and `.venv/bin/pytest`.
- Node dependencies for `web/` (React, TypeScript, Tailwind CSS, Recharts, Lucide) are pre-installed in `web/node_modules/`. Never run `npm install` unless a package is genuinely missing.

### 2. Data Engineering Standards (`pipeline/`)
- Never modify or delete any file under `data/raw/`. Treat `data/raw/` as immutable upstream input.
- Write deterministic Python `pandas` code in `pipeline/clean_data.py` that reads `data/raw/` and writes five JSON artifacts into `web/public/data/`:
  - `orders_clean.json`
  - `customers_clean.json`
  - `products_clean.json`
  - `quarantine.json`
  - `audit_summary.json`
- Emit matching TypeScript interfaces into `web/src/types/dataContract.ts` so every frontend dashboard compiles strictly against the pipeline output.
- Enforce full row accounting: `raw_orders_count == clean_orders_count + exact_duplicates_removed + quarantined_orders_count`.
- Write a concise, high-signal `pytest` suite (8–12 focused tests) in `pipeline/test_clean_data.py` covering core cleaning rules, all 5 quarantine reasons, schema fields, raw immutability, and the accounting identity. Run `.venv/bin/pytest` and confirm zero failures before committing.

### 3. Frontend & Git Worktree Standards (`web/` and `.worktrees/`)
- Create each parallel frontend worktree with `./scripts/create_worktree.sh <worktree-name> <branch-name>` after `feat/clean-data` merges into `main`. The helper symlinks `web/node_modules` automatically so builds start in seconds.
- Reuse the shared primitives in `web/src/components/ui/` (`DashboardShell`, `KpiCard`, `ChartCard`, `DataTable`, `Badge`, `FilterBar`) and color tokens in `web/src/styles/tokens.ts`. Follow `docs/ui-spec.md` strictly so all three dashboards share a cohesive design language.
- Fetch runtime data from `/data/<filename>.json` using the typed helper in `web/src/lib/loadData.ts` (never import large raw files or hardcode fake metrics).
- Before committing any frontend branch, run both checks inside that worktree and fix every error:
  ```bash
  npm --prefix web run typecheck
  npm --prefix web run build
  ```
- Frontend subagents must **not** leave background Vite servers running. The orchestrator launches all servers cleanly at the end via `./scripts/launch_servers.sh`.

### 4. Git Hygiene
- Commit clean, focused changes on each specialist branch (`feat/clean-data`, `feat/ui-quality`, `feat/ui-executive`, `feat/ui-operations`).
- Never commit `.worktrees/`, `node_modules/`, `.venv/`, or temporary log files.
