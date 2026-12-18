# Demo Objective: How Agentic AI Works for DE and FE Teams

## 1. The Whole Picture

Most engineers experience AI as single-turn chat or inline autocomplete. That mental model misses what makes **agentic AI** qualitatively different: an agent operates in a closed loop—**inspect state → plan → act with tools → observe failures → self-correct → verify**—and delegates specialized work to subagents across explicit interfaces.

This demo proves that loop live in **3–5 minutes** using an everyday cross-functional scenario: a messy e-commerce data export that must be cleaned, validated, and rendered into three live interactive dashboards.

## 2. Audience Takeaways

| Audience | Core Skepticism | What the Demo Proves |
| :--- | :--- | :--- |
| **Data Engineers (DE)** | "AI silently corrupts data, guesses schemas, and writes throwaway scripts." | The DE subagent profiles raw files first, reads domain rules, writes a deterministic `pandas` pipeline with `pytest` assertions, quarantines defective rows with explicit reasons, and emits a typed contract. |
| **Frontend Developers (FE)** | "Parallel agents cause merge conflicts, invent inconsistent UIs, and ship broken builds." | Three FE subagents work concurrently in isolated Git worktrees, share a pre-built UI kit and design spec, bind strictly to the DE's TypeScript contract, and pass `tsc` + Vite production builds before reporting done. |
| **Both Teams Together** | "Multi-agent systems are hype with no real engineering discipline." | The orchestrator enforces sequential dependencies (DE contract first) before parallel fan-out (3 FEs), verifies every artifact, and serves all three live apps side-by-side on distinct ports. |

## 3. Architecture of the Live Run

```mermaid
flowchart LR
    U["Presenter Prompt"] --> O["Orchestrator Agent"]
    O -->|"Phase 1: Sequential"| DE["DE Subagent<br/>(feat/clean-data)"]
    DE -->|"Cleaned JSON + Audit + TS Contract<br/>(merged to main)"| O
    O -->|"Phase 2: Parallel Worktrees"| FE1["FE-1: Data Quality Audit<br/>(feat/ui-quality)"]
    O -->|"Phase 2: Parallel Worktrees"| FE2["FE-2: Executive KPIs<br/>(feat/ui-executive)"]
    O -->|"Phase 2: Parallel Worktrees"| FE3["FE-3: Ops & Product Explorer<br/>(feat/ui-operations)"]
    FE1 --> O
    FE2 --> O
    FE3 --> O
    O -->|"Phase 3: Launch & Verify"| S["3 Live Servers<br/>localhost:5174 / 5175 / 5176"]
```

## 4. Why Pre-Scaffolding Matters (Context Engineering Lesson)

The demo intentionally pre-scaffolds three items on `main` (`demo-start` tag) before the live prompt runs:

1. **Repo Instructions (`AGENTS.md`) & Domain Rules (`docs/domain-notes.md`):** Show the team that reliable agents depend on explicit team standards and business rules—not magical mind-reading.
2. **Pre-Installed Runtimes (`.venv` + `web/node_modules`):** Keep live runtime focused on engineering decisions instead of watching `pip install` or `npm install` progress bars.
3. **Shared UI Kit & Visual Spec (`web/src/components/ui/` + `docs/ui-spec.md`):** Prevent three FE agents from inventing three clashing visual themes while leaving all data visualization, filtering, and page composition for the agents to build live.

## 5. Success Criteria for a Live Run

A live run succeeds when all five conditions hold within 3–5 minutes:

1. The DE subagent detects and resolves all 10 seeded defect classes in `data/raw/`, keeps raw files untouched, and passes `pytest`.
2. Clean JSON outputs, `audit_summary.json`, `quarantine.json`, and `web/src/types/dataContract.ts` land on `main` before FE worktrees branch.
3. Three FE subagents commit passing (`tsc` + `vite build`) dashboards on three distinct Git branches/worktrees.
4. All three Vite dev servers run simultaneously on distinct ports (`5174`, `5175`, `5176` or free ports) with zero browser console errors.
5. All three dashboards share cohesive visual styling and display live metrics matching the DE audit output.
