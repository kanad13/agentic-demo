# Playbook Folder Instructions (`020-playbook/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `020-playbook/`.

## Scope Guard

- Keep only presenter-facing demo narrative, live prompts, and facilitation runbooks here. Never place template files destined for `demo-repo/` here; store those in [../030-template/README.md](../030-template/README.md).

## Local Rules

- Keep Orientation and Section 1 of [010-agentic-workflow-guide.md](010-agentic-workflow-guide.md) strictly jargon-free for non-technical stakeholders: explain enterprise value, the sample workspace, and stakeholder views without low-level CLI commands (`git worktree`, `tsc --noEmit`, `vite build`, `pytest`, `node_modules`).
- Keep [010-agentic-workflow-guide.md](010-agentic-workflow-guide.md) completely free of internal repository IDs (`ADR-`, `090-tests`, `030-template`) or backstage prep language.
- Keep [020-live-prompt.md](020-live-prompt.md) completely harness-agnostic: reference only standard Git, Python, Node, and repository paths without naming vendor-specific tool APIs.
- Keep every file path mentioned in [020-live-prompt.md](020-live-prompt.md) synchronized with the materialized layout in [../040-scripts/materialize_demo_repo.sh](../040-scripts/materialize_demo_repo.sh).
- Keep [030-presenter-runbook.md](030-presenter-runbook.md) synchronized with the section headings of [010-agentic-workflow-guide.md](010-agentic-workflow-guide.md) so live switch-back cues never drift.
- **Articulation:** Write for mixed business and engineering audiences in short, direct active sentences (~Fog 10; everyday words over jargon) per root [AGENTS.md](../AGENTS.md).
