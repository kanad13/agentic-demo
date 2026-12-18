# Internal Design Objective & Acceptance Criteria

For the screen-shareable audience walkthrough with Mermaid diagrams, open [010-audience-overview.md](010-audience-overview.md). This document holds the internal design rationale, skepticism mapping, and measurable dry-run gates.

## 1. Audience Skepticism vs. Proof Points

| Audience | Core Skepticism | What the Demo Proves |
| :--- | :--- | :--- |
| **Data Engineers (DE)** | "AI silently corrupts data, guesses schemas, and writes throwaway scripts." | The DE subagent profiles raw files first, reads domain rules, writes a deterministic `pandas` pipeline with `pytest` assertions, quarantines defective rows with explicit reasons, and emits a typed contract. |
| **Frontend Developers (FE)** | "Parallel agents cause merge conflicts, invent inconsistent UIs, and ship broken builds." | Three FE subagents work concurrently in isolated Git worktrees, share a pre-built UI kit and design spec, bind strictly to the DE's TypeScript contract, and pass `tsc` + Vite production builds before reporting done. |
| **Both Teams Together** | "Multi-agent systems are hype with no real engineering discipline." | The orchestrator enforces sequential dependencies (DE contract first) before parallel fan-out (3 FEs), verifies every artifact, and serves all three live apps side-by-side on distinct ports. |

## 2. Why Pre-Scaffolding Matters (Context Engineering Lesson)

The demo intentionally pre-scaffolds three items on `main` (`demo-start` tag) before the live prompt runs:

1. **Repo Instructions (`AGENTS.md`) & Domain Rules (`docs/domain-notes.md`):** Show the team that reliable agents depend on explicit team standards and business rules—not mind-reading.
2. **Pre-Installed Runtimes (`.venv` + `web/node_modules`):** Keep live runtime focused on engineering work instead of watching `pip install` or `npm install` progress bars.
3. **Shared UI Kit & Visual Spec (`web/src/components/ui/` + `docs/ui-spec.md`):** Prevent three FE agents from inventing three clashing visual themes while leaving all data visualization, filtering, and page composition for the agents to build live.

## 3. Success Criteria for a Live Run

A live run succeeds when all five conditions hold within 3–5 minutes:

1. The DE subagent detects and resolves all 10 seeded defect classes in `data/raw/`, keeps raw files untouched, and passes `pytest`.
2. Clean JSON outputs, `audit_summary.json` (with 6 concise repair counters), `quarantine.json`, and `web/src/types/dataContract.ts` land on `main` before FE worktrees branch.
3. Three FE subagents commit passing (`tsc` + `vite build`) dashboards on three distinct Git branches/worktrees.
4. All three Vite dev servers run simultaneously on distinct ports (`5174`, `5175`, `5176` or free ports) with zero browser console errors.
5. All three dashboards share cohesive visual styling and display reconciled live metrics matching the DE audit output.
