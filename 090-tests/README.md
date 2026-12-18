# Verification Strategy (`090-tests/`)

## Purpose

Owns the verification strategy, workflow map, automated tests, and DE grading harness for the Agentic AI Team Demo kit.

## Start Here

Run the canonical suite from the repository root:

```bash
./090-tests/run_all.sh
```

After a live or dry-run DE execution on `demo-repo/`, grade the pipeline output against ground-truth expectations:

```bash
demo-repo/.venv/bin/python 090-tests/grade_de_output.py demo-repo
```

## Contents

- [AGENTS.md](AGENTS.md) — Verification rules and completion gate.
- `run_all.sh` — Canonical automated verification runner.
- `test_outer_repo.py` — Automated tests for repository scaffolding, link integrity, seeded data defects, materialization, worktree lifecycle, and reset hygiene.
- `grade_de_output.py` — Independent ground-truth grader for DE subagent outputs in `demo-repo/web/public/data/`.

## Workflow Verification Map

| Caller and Start | Action | Expected Result | Boundaries | Evidence & Trigger |
| :--- | :--- | :--- | :--- | :--- |
| Maintainer at repo root | Run `./090-tests/run_all.sh` | All outer-repo scaffolding invariants (numbering, paired `README.md`/`AGENTS.md`, portable relative links), audience-guide purity (no internal IDs or engineering jargon in `010-business-overview.md`), and zero vendor harness leaks in `030-template/` pass | Filesystem, Markdown links, prose boundaries | `test_outer_repo.py` (`test_scaffolding_*`, `test_no_harness_lockin*`, `test_audience_guides_*`); run on every change |
| Maintainer / CI | Run `generate_raw_data.py` into temp dir | Emits exact seeded counts (`1302` raw orders, `232` raw customers, `42` raw products) with all 10 defect classes verifiably present in raw CSV/JSON rows | Python subprocess, filesystem, CSV/JSON parsing | `test_outer_repo.py` (`test_seeded_defects_present`); run on every change |
| Presenter setting up demo | Run `./040-scripts/materialize_demo_repo.sh` | Creates standalone Git repo at `demo-repo/` tagged `demo-start`, installs `.venv` (`pandas`, `pytest`) and `web/node_modules`, passes `tsc` + Vite build, leaks no answer manifest | Git CLI, `uv`, `npm`, TypeScript, Vite | `test_outer_repo.py` (`test_materialized_demo_repo_*`); run on template or script changes |
| Orchestrator creating FE worktree & presenter resetting | Run `create_worktree.sh` then `reset_demo_repo.sh` | Worktree symlinks `web/node_modules` and passes `typecheck`; reset deletes worktree/branch and restores `demo-start` cleanly while preserving `.venv` and `web/node_modules` | Git worktrees, symlinks, shell subprocesses | `test_outer_repo.py` (`test_worktree_and_reset_lifecycle`); run on script changes |
| Multi-agent dry run on `demo-repo/` | Execute `020-playbook/030-live-prompt.md` with 1 DE + 3 FE subagents | DE passes `grade_de_output.py` (exact counts + accounting identity + `pytest`); all 3 FE branches pass `typecheck` + `build`; all 3 Vite servers respond HTTP 200 and render live charts with zero browser console errors in 3–5 min | Multi-agent orchestration, Python `pandas`, Git branches/worktrees, Vite HTTP, live browser DOM | `grade_de_output.py` + live browser inspection rubric; run before demo-day sign-off |

## Manual Verification Gates

1. **Two-click cold-start navigation check:** Starting only from root [../README.md](../README.md), verify a fresh reader can reach context/decisions ([../010-docs/020-decisions.md](../010-docs/020-decisions.md)), the business & technical overviews ([../020-playbook/010-business-overview.md](../020-playbook/010-business-overview.md), [../020-playbook/020-technical-architecture.md](../020-playbook/020-technical-architecture.md)), the live prompt ([../020-playbook/030-live-prompt.md](../020-playbook/030-live-prompt.md)), and this verification guide in at most two clicks.
2. **Non-deterministic multi-agent dry-run rubric:** Because LLM agent runs vary across executions, run the full prompt end-to-end on a freshly reset `demo-repo/`, inspect actual browser screenshots and console logs on all three ports (`5174`, `5175`, `5176`), verify visual cohesion across the three dashboards, and confirm wall-clock time fits the 3–5 minute budget.

## Navigation

- Parent: [../README.md](../README.md)
- Plan: [../010-docs/010-plan.md](../010-docs/010-plan.md)
- Scripts: [../040-scripts/README.md](../040-scripts/README.md)
