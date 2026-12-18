# Live Demo Prompt (Harness-Agnostic)

Open `demo-repo/` as the workspace in a fresh agent chat session, then paste the prompt below verbatim.

---

```text
We just received a messy e-commerce data export from a legacy system migration in `data/raw/` (`orders.csv`, `customers.csv`, and `products.json`). Leadership and our data team need this data cleaned, verified, and presented in three interactive dashboards today.

First, read `AGENTS.md`, `docs/domain-notes.md`, and `docs/ui-spec.md` to understand the repository standards, business cleaning rules, and UI design system.

Then act as the orchestrator and coordinate four specialized subagents in two phases:

### Phase 1 — Data Engineering Subagent (Sequential, must finish first)
Spawn 1 Data Engineering subagent working on branch `feat/clean-data`:
1. Profile `data/raw/` (`orders.csv`, `customers.csv`, `products.json`) to discover all data quality issues (formats, duplicates, currencies, invalid values, casing, orphaned references, outliers).
2. Implement a concise, deterministic Python `pandas` cleaning pipeline in `pipeline/clean_data.py` following `docs/domain-notes.md` (including its exact 6 `repairs_by_type` counters and field names) without modifying `data/raw/`.
3. Write a concise, high-signal `pytest` suite (8–12 focused tests) in `pipeline/test_clean_data.py` covering core cleaning rules, all 5 quarantine rules, raw immutability, and the accounting identity, then run `.venv/bin/pytest` until all tests pass.
4. Run `.venv/bin/python pipeline/clean_data.py` to generate:
   - Cleaned JSON files in `web/public/data/` (`orders_clean.json`, `customers_clean.json`, `products_clean.json`, `quarantine.json`, `audit_summary.json`)
   - Matching TypeScript interfaces in `web/src/types/dataContract.ts`
5. Commit all DE work on `feat/clean-data`.

Before starting Phase 2, merge `feat/clean-data` into `main` and confirm that `web/public/data/audit_summary.json`, `web/public/data/orders_clean.json`, and `web/src/types/dataContract.ts` exist on `main` and `npm --prefix web run typecheck` passes.

### Phase 2 — 3 Frontend Subagents (Parallel in Isolated Git Worktrees)
Create three isolated Git worktrees branched from `main` using `./scripts/create_worktree.sh`:
- Worktree `.worktrees/ui-quality` on branch `feat/ui-quality`
- Worktree `.worktrees/ui-executive` on branch `feat/ui-executive`
- Worktree `.worktrees/ui-operations` on branch `feat/ui-operations`

Launch 3 Frontend subagents **in parallel**—one per worktree—each strictly following `docs/ui-spec.md`, reusing the shared components in `web/src/components/ui/`, and typing all fetched JSON against `web/src/types/dataContract.ts`:

1. **FE-1 (`feat/ui-quality`) — Data Quality & Cleansing Audit Dashboard:**
   Show raw vs. cleaned vs. quarantined row counts, a visual breakdown of defects caught by rule, auto-repairs applied, and an interactive searchable/filterable quarantine log showing original bad values and rejection reasons.
2. **FE-2 (`feat/ui-executive`) — Executive Revenue & Growth Dashboard:**
   Show total net revenue (USD), order volume, average order value, return rate, monthly revenue trend, revenue by region and category, and live filters across region, channel, segment, and month range that update all KPIs and charts.
3. **FE-3 (`feat/ui-operations`) — Operations, Customer & Product Explorer:**
   Show product category margin/revenue performance, return rate by category, high-discount (`20%+`) and margin-impact insights, and sortable/searchable top products and top customers tables.

Each FE subagent must keep its implementation concise (prefer building directly in `web/src/App.tsx` plus at most one helper module, reusing `web/src/components/ui/`), run `npm --prefix web run typecheck` and `npm --prefix web run build` inside its own worktree, fix any errors, and commit its changes to its branch. Do NOT launch long-running dev servers inside the subagents.

### Phase 3 — Orchestrator Verification & Live Launch
Once all three FE subagents finish:
1. Confirm all three branches have clean commits and passing builds.
2. Launch all three apps simultaneously on distinct ports (`5174`, `5175`, `5176`) from their respective worktrees using `./scripts/launch_servers.sh`.
3. Verify each server responds over HTTP (and check in a browser if available that pages render cleanly with zero console errors).
4. Present a concise final report listing:
   - Data cleansing summary (raw rows, clean rows, quarantined rows, defect counts caught)
   - Clickable table of the 3 live dashboard URLs, branch names, and worktree paths
```
