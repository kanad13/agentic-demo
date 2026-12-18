# Synthetic Data Generator Instructions (`030-template/020-data/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `030-template/020-data/`.

## Scope Guard

- Keep only the deterministic raw-data generator here. Never commit generated CSV/JSON outputs or answer manifests inside `030-template/020-data/`.

## Local Rules

- Keep the random seed fixed (`42`) so generated files and expected counts remain identical across materializations.
- Ensure every quarantined order row fails **exactly one** quarantine rule from [../010-docs/030-domain-notes.md](../010-docs/030-domain-notes.md) so reason-code counts stay order-independent.
- Never copy the optional `--manifest-out` answer key into `demo-repo/`.
- **Articulation:** Write generator docstrings and comments explaining *why* each defect exists per root [../../AGENTS.md](../../AGENTS.md).
