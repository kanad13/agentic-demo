# Playbook Folder Instructions (`020-playbook/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `020-playbook/`.

## Scope Guard

- Keep only presenter-facing demo narrative, live prompts, and facilitation runbooks here. Never place template files destined for `demo-repo/` here; store those in [../030-template/README.md](../030-template/README.md).

## Local Rules

- Keep [010-business-overview.md](010-business-overview.md) strictly jargon-free for non-technical stakeholders: explain enterprise value, multi-view rationale, and governance without low-level tool commands (`git worktree`, `tsc`, `pytest`, `vite`).
- Keep audience-facing files ([010-business-overview.md](010-business-overview.md) and [020-technical-architecture.md](020-technical-architecture.md)) free of internal repository IDs (`ADR-`, `090-tests`) or backstage prep language.
- Keep [030-live-prompt.md](030-live-prompt.md) completely harness-agnostic: reference only standard Git, Python, Node, and repository paths without naming vendor-specific tool APIs.
- Keep every file path mentioned in [030-live-prompt.md](030-live-prompt.md) synchronized with the materialized layout in [../040-scripts/materialize_demo_repo.sh](../040-scripts/materialize_demo_repo.sh).
- **Articulation:** Write for mixed business and engineering audiences in short, direct active sentences (~Fog 10; everyday words over jargon) per root [AGENTS.md](../AGENTS.md).
