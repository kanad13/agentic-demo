# How Multi-Agent Engineering Works: Live Demo Guide

> Looking for the non-technical enterprise story, stakeholder view rationale, and governance overview first? Start with [010-business-overview.md](010-business-overview.md).

Single-turn AI chat writes isolated code snippets and stops there. An agentic workflow closes the loop: it inspects real files, writes code, runs compilers and tests, repairs failures automatically, and hands verified outputs across specialized subagents.

In this live demo, one orchestrator transforms a corrupted e-commerce data export (`orders.csv`, `customers.csv`, `products.json`) into three live React dashboards on separate ports (`5174`, `5175`, `5176`) in under five minutes.

**Diagram: An agentic loop verifies real tool outputs instead of stopping at text.**

```mermaid
---
title: "Single-Turn Chat vs. Closed Agentic Loop"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    TASK["Engineering Task<br/>━━━<br/>Messy Data to Live UI"]:::c1
    CHAT["Single-Turn Chat<br/>━━━<br/>Unverified Code Snippet"]:::c5
    AGENT["Agentic Loop<br/>━━━<br/>Inspect, Plan, Act"]:::c2
    GATE["Tool Checks<br/>━━━<br/>pytest, tsc, vite build"]:::c4
    DONE["Verified Output<br/>━━━<br/>Tested Data and Live Apps"]:::c3

    TASK -->|"chat mode"| CHAT
    TASK -->|"agent mode"| AGENT
    AGENT -->|"runs tools"| GATE
    GATE -->|"on failure - self-correct"| AGENT
    GATE -->|"all green"| DONE
```

## 1. Spawning Specialized Subagents

When the orchestrator delegates work, it does not stuff every data rule and UI requirement into one overloaded chat thread. Instead, it spawns four specialist subagents, each with a fresh, isolated context window, a narrow role, and a concrete deliverable:

- **DE Subagent (`feat/clean-data`):** Profiles messy raw files, writes a deterministic Python `pandas` cleaning pipeline plus `pytest` tests, quarantines defective rows with explicit reasons, and publishes a typed data contract.
- **FE-1 Subagent (`feat/ui-quality`):** Builds the **Data Quality & Cleansing Audit** dashboard visualizing raw-to-clean row accounting, auto-repairs, and a searchable quarantine log.
- **FE-2 Subagent (`feat/ui-executive`):** Builds the **Executive Revenue & Growth** dashboard with live filters across region, channel, segment, and month.
- **FE-3 Subagent (`feat/ui-operations`):** Builds the **Operations, Customer & Product Explorer** showing category margins, return rates, and sortable product and customer tables.

**Diagram: One orchestrator spawns four isolated specialist subagents with scoped deliverables.**

```mermaid
---
title: "Orchestrator and Four Isolated Specialist Subagents"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    ORCH["Orchestrator<br/>━━━<br/>Plans, Coordinates, Verifies"]:::c1
    DE["DE Subagent<br/>━━━<br/>pandas Pipeline and Contract"]:::c3
    FE1["FE-1 Subagent<br/>━━━<br/>Data Quality Dashboard"]:::c2
    FE2["FE-2 Subagent<br/>━━━<br/>Executive KPI Dashboard"]:::c2
    FE3["FE-3 Subagent<br/>━━━<br/>Operations Explorer"]:::c2

    ORCH -->|"Phase 1 - sequential"| DE
    ORCH -->|"Phase 2 - parallel"| FE1
    ORCH -->|"Phase 2 - parallel"| FE2
    ORCH -->|"Phase 2 - parallel"| FE3
```

## 2. Orchestration Sequence and Handoff Contract

Multi-agent speed comes from separating **sequential dependencies** from **parallel work**. The orchestrator enforces three deliberate phases:

1. **Phase 1 — Sequential Data Contract:** The DE subagent runs first on `feat/clean-data`. Downstream frontend work cannot start until cleaned JSON files and TypeScript interfaces (`web/src/types/dataContract.ts`) land on `main`.
2. **Phase 2 — Parallel Frontend Fan-Out:** Once `feat/clean-data` merges into `main`, the orchestrator creates three isolated Git worktrees from that exact commit and launches FE-1, FE-2, and FE-3 concurrently.
3. **Phase 3 — Live Launch & Verification:** After all three frontend branches commit passing builds, the orchestrator launches three Vite servers on ports `5174`, `5175`, and `5176` and verifies HTTP 200 readiness before presenting the live links.

**Diagram: Phase 1 commits a verified data contract before Phase 2 fans out in parallel.**

```mermaid
---
title: "End-to-End Multi-Agent Orchestration Sequence"
---
sequenceDiagram
    actor P as Presenter
    participant O as Orchestrator
    participant DE as DE Subagent
    participant FE as 3 FE Subagents
    participant S as Vite Servers

    P->>O: Submit demo prompt
    O->>DE: Phase 1 - Profile raw data and clean
    DE->>DE: Run pytest and verify accounting
    DE-->>O: Commit clean JSON and contract
    O->>O: Merge to main and create 3 worktrees

    par Phase 2 - Isolated Worktrees
        O->>FE: FE-1 builds Data Quality UI
    and
        O->>FE: FE-2 builds Executive KPI UI
    and
        O->>FE: FE-3 builds Operations UI
    end

    FE->>FE: Run tsc and vite build
    FE-->>O: Commit passing builds on 3 branches

    O->>S: Phase 3 - Launch ports 5174, 5175, 5176
    S-->>O: HTTP 200 verified on all 3 apps
    O-->>P: Report audit summary and live URLs
```

## 3. Why Git Worktrees Instead of Plain Branches

A standard Git repository has only one working directory on disk. If three parallel agents try to switch branches inside one checkout, `git checkout` overwrites active edits, corrupts the staging index, and breaks concurrent Vite builds.

Git worktrees solve this cleanly: one shared `.git` history backs three separate physical folders under `.worktrees/` (`.worktrees/ui-quality`, `.worktrees/ui-executive`, `.worktrees/ui-operations`), each checked out to its own branch. Each worktree symlinks pre-installed `web/node_modules`, so all three agents edit, typecheck, and build simultaneously with zero merge conflicts and zero `npm install` wait.

**Diagram: Git worktrees give parallel agents isolated folders to prevent checkout collisions.**

```mermaid
---
title: "Plain Branches vs. Git Worktrees for Parallel Agents"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    PAR["3 Parallel FE Agents<br/>━━━<br/>Editing web/src/App.tsx"]:::c1
    PLAIN["Plain Branches<br/>━━━<br/>1 Shared Working Directory"]:::c4
    CLASH["File Collisions<br/>━━━<br/>Broken Index and Builds"]:::c5
    WT["Git Worktrees<br/>━━━<br/>3 Separate Folders on Disk"]:::c2
    CLEAN["Zero Merge Conflicts<br/>━━━<br/>Symlinked node_modules"]:::c3

    PAR -->|"single checkout"| PLAIN
    PLAIN -->|"concurrent writes"| CLASH
    PAR -->|"isolated checkouts"| WT
    WT -->|"shared .git store"| CLEAN
```

**Diagram: Three parallel frontend branches fork cleanly from the merged data-contract commit.**

```mermaid
---
title: "Git Branch and Worktree Topology"
---
gitGraph
    commit id: "demo-start"
    branch feat/clean-data
    checkout feat/clean-data
    commit id: "clean-pipeline"
    checkout main
    merge feat/clean-data id: "contract-on-main"
    branch feat/ui-quality
    commit id: "quality-ui"
    checkout main
    branch feat/ui-executive
    commit id: "executive-ui"
    checkout main
    branch feat/ui-operations
    commit id: "operations-ui"
```

## 4. Built-In Verification Gates

Code generation without verification is just autocomplete. Every phase in this workflow must clear an automated gate before handing off:

- **Data Gate (`pytest` + Row Accounting):** Proves `data/raw/` stays untouched, all five quarantine rules catch exact defects, and `raw_orders == clean_orders + duplicates_removed + quarantined_orders`.
- **Frontend Gate (`tsc --noEmit` + `vite build`):** Proves every dashboard compiles strictly against the DE's TypeScript contract (`dataContract.ts`) and bundles cleanly inside its worktree.
- **Runtime Gate (HTTP 200 Check):** Proves all three live servers serve the built apps and cleaned JSON endpoints simultaneously without startup errors.

**Diagram: Every stage clears an automated verification gate before handing work downstream.**

```mermaid
---
title: "Automated Verification Gates Across All Three Phases"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    DE["Phase 1 - DE Pipeline<br/>━━━<br/>Clean and Quarantine"]:::c2
    G1["Data Gate<br/>━━━<br/>pytest and Row Accounting"]:::c4
    FE["Phase 2 - 3 FE Worktrees<br/>━━━<br/>Build Against Contract"]:::c2
    G2["Build Gate<br/>━━━<br/>tsc and vite build"]:::c4
    G3["Runtime Gate<br/>━━━<br/>HTTP 200 on 3 Ports"]:::c4
    LIVE["Live Demo Ready<br/>━━━<br/>5174, 5175, 5176"]:::c3

    DE -->|"validates"| G1
    G1 -->|"merges to main"| FE
    FE -->|"compiles"| G2
    G2 -->|"launches servers"| G3
    G3 -->|"all passing"| LIVE
```

## 5. Context Engineering Keeps Parallel Outputs Cohesive

Three independent frontend agents build dashboards that share identical typography, layout rhythm, and penny-reconciled metrics because repository context does the heavy lifting before the prompt even runs:

- **Standing Standards (`AGENTS.md`, `docs/domain-notes.md`, `docs/ui-spec.md`):** Give every subagent the same business rules, FX rates, quarantine criteria, and visual design tokens.
- **Typed Data Contract (`web/src/types/dataContract.ts`):** Locks all three dashboards onto the exact JSON schema emitted by the DE pipeline.
- **Shared UI Primitives (`web/src/components/ui/`):** Supply pre-built `DashboardShell`, `KpiCard`, `ChartCard`, `DataTable`, and `FilterBar` components so subagents focus 100% on domain visualizations instead of reinventing CSS.

**Diagram: Shared repository rules and typed contracts align three independent frontend dashboards.**

```mermaid
---
title: "Context Engineering Inputs Guiding Parallel Dashboards"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    DOCS["Standing Docs<br/>━━━<br/>AGENTS.md and ui-spec.md"]:::c1
    CONTRACT["Typed Contract<br/>━━━<br/>dataContract.ts and JSON"]:::c3
    UIKIT["Shared UI Kit<br/>━━━<br/>Shell, KPI, Chart, Table"]:::c4
    HUB["Cohesive Suite<br/>━━━<br/>3 Parallel FE Agents"]:::c2
    OUT["Unified Live Apps<br/>━━━<br/>Reconciled Metrics and UX"]:::c3

    DOCS -->|"rules and design"| HUB
    CONTRACT -->|"strict schema"| HUB
    UIKIT -->|"reused components"| HUB
    HUB -->|"produces"| OUT
```
