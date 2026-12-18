# Template Folder Instructions (`030-template/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `030-template/`.

## Scope Guard

- Keep only source assets materialized into `demo-repo/` here. Never place presenter notes, grading scripts, or secret defect answer keys here—those belong in [../020-playbook/README.md](../020-playbook/README.md) and [../090-tests/README.md](../090-tests/README.md).

## Local Rules

- Keep every asset inside `030-template/` strictly harness-agnostic: no vendor-specific agent names, tool IDs, or hardcoded absolute user paths.
- After editing any file under `030-template/`, re-run `../040-scripts/materialize_demo_repo.sh` and `../090-tests/run_all.sh` to confirm the materialized repository remains healthy.
- **Articulation:** Write target-repo documentation for autonomous engineering agents and human reviewers in short, direct active sentences (~Fog 10) per root [AGENTS.md](../AGENTS.md).
