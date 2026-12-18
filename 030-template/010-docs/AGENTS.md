# Template Target Docs Instructions (`030-template/010-docs/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `030-template/010-docs/`.

## Scope Guard

- Store only documentation copied verbatim into `demo-repo/`. Never mention outer-repo paths (`020-playbook/`, `030-template/`, `090-tests/`) inside these files.

## Local Rules

- Keep business rules in [030-domain-notes.md](030-domain-notes.md) exact and unambiguous so a Data Engineering agent produces deterministic cleaned outputs.
- Keep component names and import paths in [040-ui-spec.md](040-ui-spec.md) aligned with `../030-web/src/components/ui/`.
- **Articulation:** Write concise, imperative engineering specs (~Fog 10) per root [../../AGENTS.md](../../AGENTS.md).
