# React Shell Template Instructions (`030-template/030-web/`)

Extends [../AGENTS.md](../AGENTS.md) for files inside `030-template/030-web/`.

## Scope Guard

- Keep only the shared UI kit, design tokens, formatting utilities, and baseline placeholder `App.tsx` here. Never pre-build the three finished dashboards here—the parallel FE subagents build those live during the demo.

## Local Rules

- Keep exported component signatures synchronized with [../010-docs/040-ui-spec.md](../010-docs/040-ui-spec.md).
- Keep `npm run typecheck` and `npm run build` green on the baseline shell before DE outputs exist.
- Never commit `node_modules/` or `dist/` inside `030-template/030-web/`.
- **Articulation:** Document non-obvious component props and layout invariants briefly in code comments per root [../../AGENTS.md](../../AGENTS.md).
