# Context and Architectural Decisions

## Project Context

- **Audience:** Mixed enterprise room—non-technical business stakeholders (product, operations, leadership) alongside data engineers and frontend developers evaluating engineer-led agentic delivery.
- **Target runtime:** Live end-to-end execution completes in 3–5 minutes from a clean repository baseline.
- **Harness portability:** The demo repository and live prompt work across coding-agent harnesses (Antigravity, Claude Code, Codex, Cursor, Gemini CLI) without vendor-specific plugins.
- **Local toolchain:** macOS environment with `git`, `node` + `npm`, and `uv` managing Python 3.12 virtual environments (`pandas` + `pytest`).

**Revisit context when:** Target audience roles, runtime budget, or supported local runtimes change.

---

## ADR-010 - Materialize the target demo repository outside outer Git tracking

### Selected approach

Keep the demo source template versioned under `030-template/` and run `040-scripts/materialize_demo_repo.sh` to assemble a standalone, gitignored Git repository at `demo-repo/` tagged `demo-start`. Presenters open `demo-repo/` directly in a fresh agent session and restore it between runs via `040-scripts/reset_demo_repo.sh`.

### Rejected approaches

- `Nested tracked submodule`: Adds submodule pointer churn on every rehearsal and complicates reset workflows.
- `Running the demo inside the outer repository`: Exposes speaker notes, defect answer keys, and grading harnesses to the live agent, breaking realism.

### Revisit when

- Presenters need to distribute the materialized repository as a separate upstream GitHub repository rather than building it locally.

---

## ADR-020 - Use a 1-DE sequential stage followed by a 3-FE parallel worktree stage

### Selected approach

Run one Data Engineering subagent first to profile `data/raw/`, build a Python `pandas` cleaning pipeline with `pytest` assertions, emit cleaned JSON outputs plus a TypeScript data contract, and commit to the base branch. Then branch three Frontend subagents in parallel Git worktrees (`feat/ui-quality`, `feat/ui-executive`, `feat/ui-operations`) that symlink `web/node_modules` and build against the committed contract, followed by the orchestrator launching three Vite servers on distinct ports.

### Rejected approaches

- `Single shared working tree for parallel FE subagents`: Causes file collisions on `App.tsx`, styles, and build state during concurrent edits.
- `Running npm install inside each worktree`: Adds 30–90 seconds of redundant network and disk overhead, blowing the 3–5 minute live budget.
- `Leaving dev servers spawned inside subagent shells`: Risks orphan or terminated server processes when subagents exit.

### Revisit when

- The demo switches to a monorepo workspace manager where parallel apps live in isolated packages without worktrees.

---

## ADR-030 - Pre-scaffold a shared React UI kit and visual specification

### Selected approach

Ship a pre-installed Vite + React + TypeScript + Tailwind CSS + Recharts + Lucide shell in `demo-repo/web/` containing shared layout primitives (`DashboardShell`, `KpiCard`, `ChartCard`, `DataTable`, `Badge`) and semantic design tokens, paired with `docs/ui-spec.md`. All three FE subagents reuse these primitives so the three live dashboards share cohesive typography, spacing, and color semantics while focusing their runtime on domain visualizations and interactivity.

### Rejected approaches

- `Blank Vite template with freeform styling`: Produces inconsistent aesthetics across subagents and burns live runtime on CSS boilerplate.
- `Pre-built dashboard charts`: Removes the visible frontend engineering work from the live demo.

### Revisit when

- The demo explicitly wants to showcase contrasting design systems or competing frontend frameworks.

---

## ADR-040 - Pin Python 3.12 via uv for the Data Engineering virtual environment

### Selected approach

Create `demo-repo/.venv` using `uv venv --python 3.12` and install `pandas` and `pytest` during materialization. Pre-built wheel availability on Python 3.12 keeps environment setup under five seconds and avoids compiling native extensions on newer Python releases (such as 3.15).

### Rejected approaches

- `System default python3 (3.15)`: Lacks pre-built `pandas` wheels on macOS arm64, causing slow or failing source builds.
- `Installing Python packages live during the demo`: Wastes live runtime and introduces network flakiness.

### Revisit when

- Official binary `pandas` wheels ship for the host's default Python release.
