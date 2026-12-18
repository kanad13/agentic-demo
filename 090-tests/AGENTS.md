# Verification Instructions (`090-tests/`)

Extends [../AGENTS.md](../AGENTS.md) for verification activities and files inside `090-tests/`.

## Operating Rules

- Run every automated and applicable manual check in [README.md](README.md) before concluding any change.
- Never close an increment while any check fails; fix the root cause and re-run until output shows zero errors.
- When adding a new numbered directory or structural invariant, extend the workflow map and automated checks in [README.md](README.md) in the same change.
- Never weaken assertions to make a failing test pass; keep defect-sensitive checks aligned with real workflows.
- **Articulation:** Write runnable commands and observable pass/fail criteria in short, direct active sentences (~Fog 10) per root [../AGENTS.md](../AGENTS.md).
