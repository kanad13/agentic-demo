# Agentic AI Team Demo

A harness-agnostic demo kit for mixed enterprise audiences—business stakeholders, data engineers, and frontend developers—showing how engineer-led agentic workflows turn broken migration data into three live, audited dashboards in 3–5 minutes.

## Scope Boundaries

| Owned | Out of Scope |
| :--- | :--- |
| Business story, engineering architecture diagrams, presenter runbook, and harness-agnostic live prompt | Agent-harness-specific plugins, proprietary MCP configs, or vendor SDK lock-in |
| Deterministic e-commerce dirty-data generator with documented seeded defects | Live production databases, external APIs, or cloud warehouse credentials |
| Cohesive React + TypeScript + Tailwind + Recharts dashboard shell and UI spec | Complex backend microservices, user authentication, or production deployment pipelines |
| Materialization, reset, and verification scripts producing a standalone Git repo (`demo-repo/`) | Tracking `demo-repo/` inside this repository's Git tree |

## Start Here

- **Present the enterprise story (for everyone):** [020-playbook/010-business-overview.md](020-playbook/010-business-overview.md)
- **Go under the hood (for DE & FE teams):** [020-playbook/020-technical-architecture.md](020-playbook/020-technical-architecture.md)
- **Copy the live demo prompt:** [020-playbook/030-live-prompt.md](020-playbook/030-live-prompt.md)
- **Follow the presenter runbook:** [020-playbook/040-presenter-runbook.md](020-playbook/040-presenter-runbook.md)
- **Review internal design criteria:** [020-playbook/050-design-objective.md](020-playbook/050-design-objective.md)
- **Check active plan and decisions:** [010-docs/010-plan.md](010-docs/010-plan.md) and [010-docs/020-decisions.md](010-docs/020-decisions.md)
- **Run verification suite:** [090-tests/README.md](090-tests/README.md)

## Repository Map

| Path | Purpose |
| :--- | :--- |
| [010-docs/](010-docs/README.md) | Repository plan and active architectural decisions. |
| [020-playbook/](020-playbook/README.md) | Demo objective, live prompt, and presenter runbook. |
| [030-template/](030-template/README.md) | Source template for the standalone `demo-repo/` workspace. |
| [040-scripts/](040-scripts/README.md) | Scripts to materialize, reset, and grade `demo-repo/`. |
| `050-`–`080-` | Reserved for future domain folders. |
| [090-tests/](090-tests/README.md) | Verification strategy, workflow map, and automated tests. |
| `demo-repo/` *(gitignored)* | Standalone Git repository created by `040-scripts/materialize_demo_repo.sh` for live agent runs. |

## Setup and Run

```bash
# 1. Materialize (or rebuild) the standalone target repository at ./demo-repo
./040-scripts/materialize_demo_repo.sh

# 2. Reset ./demo-repo back to its clean demo-start tag between runs
./040-scripts/reset_demo_repo.sh

# 3. Verify outer repository invariants and materialized demo repository health
./090-tests/run_all.sh
```

See [090-tests/README.md](090-tests/README.md) for full verification gates and dry-run rubrics.
