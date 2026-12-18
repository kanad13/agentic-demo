# How to Work With Agentic AI: Live Demo Guide

Single-turn AI chat writes isolated code snippets and stops. An engineer-led agentic workflow closes the loop: specialized AI agents inspect real project files, write code, run automated checks, repair failures, and deliver verified work ready for human review.

In this live five-minute demo, one orchestrator guides four specialist agents to turn a broken e-commerce migration export (**Northstar Commerce**) into a verified dataset and three live interactive dashboards.

- **What changes from traditional delivery:**
  - Manual teams process broken exports in slow sequential handoffs across days and often uncover metric mismatches late.
  - Engineer-led agentic teams encode business rules, design standards, and quality checks upfront in the repository.
  - Specialized AI agents execute repeatable cleansing and build three stakeholder apps in parallel within five minutes.
- **What changes from single-turn chat:**
  - Chat interfaces generate unverified text that engineers must copy, test, and debug by hand.
  - An agentic loop runs real tools, inspects failures, corrects its own work, and hands off passing artifacts.
- **How to read this guide:**
  - Start with Section 1 for the enterprise story, stakeholder value, and how the sample workspace mirrors everyday team projects.
  - Continue through Sections 2 to 4 for the engineering mechanics behind subagent spawning, isolated parallel workspaces, and automated trust gates.

| Delivery Model | How Work Moves | Verification Method | Typical Turnaround |
| :--- | :--- | :--- | :--- |
| **Traditional manual handoffs** | Data engineers clean exports first, then frontend teams build views sequentially | Manual spreadsheet checks and late integration reviews | Days with high risk of metric drift |
| **Single-turn AI chat** | One chat thread outputs isolated code snippets with no tool execution | Human copies, runs, and debugs every snippet manually | Fast draft, unverified output |
| **Engineer-led agentic workflow** | Orchestrator coordinates specialized agents across sequential and parallel stages | Automated tests, type checks, production builds, and human review | Under 5 minutes to review-ready apps |

**Diagram: An engineer-led agentic loop replaces slow handoffs and unverified snippets with self-checked delivery.**

```mermaid
---
title: "Manual Handoffs and Chat Snippets vs. Closed Agentic Loop"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    TASK["Migration Request<br/>━━━<br/>Clean Data and 3 Views"]:::c1
    MANUAL["Manual Handoffs<br/>━━━<br/>Multi-Day Sequential Wait"]:::c5
    CHAT["Single-Turn Chat<br/>━━━<br/>Unverified Code Snippets"]:::c5
    AGENT["Agentic Loop<br/>━━━<br/>Inspect, Build, Repair"]:::c2
    GATE["Automated Checks<br/>━━━<br/>Tests, Types, Builds"]:::c4
    DONE["Review-Ready Output<br/>━━━<br/>Audited Data and Apps"]:::c3

    TASK -->|"manual team"| MANUAL
    TASK -->|"chat prompt"| CHAT
    TASK -->|"agentic flow"| AGENT
    AGENT -->|"runs checks"| GATE
    GATE -->|"on failure - self-correct"| AGENT
    GATE -->|"all passing"| DONE
```

## 1. Meet the Sample Project: Built Like a Real Enterprise Repo

Most enterprise teams struggle with the same post-migration bottleneck: raw business exports arrive full of silent errors while leadership and operations need trusted answers immediately. This sample project mirrors an everyday enterprise codebase before anyone types a prompt.

- **The broken migration data:**
  - Raw files arrive as three untouched upstream exports covering orders, customers, and products.
  - Seeded defects match real legacy migrations: duplicate orders, mixed currencies, invalid dates, missing product costs, inconsistent labels, and orphaned customer or product IDs.
- **Why one dataset needs three role-specific views:**
  - One crowded dashboard hides critical signals because each stakeholder makes different decisions from the same business data.
  - The Data Quality Audit view helps data and compliance leads verify total rows ingested, auto-repairs applied, and every rejected record with its exact rule code.
  - The Executive Revenue & Growth view helps leadership track net revenue, order volume, average order value, and return rate with live filtering across regions, channels, and segments.
  - The Operations Explorer view helps merchandising teams pinpoint strong category margins, spot where returns or heavy discounts erode profit, and inspect top products and customers.
- **Why the starting repository looks like your real projects:**
  - Reliable AI delivery depends on explicit team context rather than mind-reading from a blank prompt.
  - Standing repository instructions and domain rules tell every agent the exact currency rates, cleaning rules, and quarantine policies upfront.
  - A written UI design specification and pre-built interface components keep all three dashboards visually cohesive without reinventing layout boilerplate.
  - Pre-installed local Python and JavaScript environments let live execution focus on engineering work rather than dependency downloads.

| Sample Repo Layer | What Already Exists on Day One | Why Real Teams Structure Repos This Way |
| :--- | :--- | :--- |
| **Raw upstream inputs** | Read-only legacy exports (`orders.csv`, `customers.csv`, `products.json`) | Preserves original evidence so automated jobs never corrupt source files |
| **Team rules and domain specs** | Standing repo instructions (`AGENTS.md`) and business cleaning rules (`docs/domain-notes.md`) | Gives every human and AI contributor the exact same currency rates and validation rules |
| **Visual design kit** | UI specification (`docs/ui-spec.md`) and shared components (`DashboardShell`, `KpiCard`, `ChartCard`, `DataTable`, `FilterBar`) | Keeps independent dashboards visually consistent as one product suite |
| **Ready environments and helpers** | Pre-installed local runtimes and workspace helper scripts | Removes setup drift and keeps parallel execution fast and repeatable |

**Diagram: Pre-existing repository context turns raw migration exports into verified delivery across three role-specific views.**

```mermaid
---
title: "Sample Repository Inputs to Three Reconciled Stakeholder Views"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    RAW["Raw Exports<br/>━━━<br/>Orders, Customers, Products"]:::c5
    RULES["Team Standards<br/>━━━<br/>AGENTS.md and Domain Rules"]:::c1
    UIKIT["Shared Design Kit<br/>━━━<br/>UI Spec and Components"]:::c4
    HUB["Verified Delivery<br/>━━━<br/>Trusted Data and Shared UI"]:::c3
    DQ["Data Quality Audit<br/>━━━<br/>Repairs and Quarantine Log"]:::c2
    EXEC["Executive Revenue<br/>━━━<br/>Growth, Mix, Return Rate"]:::c2
    OPS["Operations Explorer<br/>━━━<br/>Margins, Products, Customers"]:::c2

    RAW -->|"cleaned and audited"| HUB
    RULES -->|"guides validation"| HUB
    UIKIT -->|"aligns visual design"| HUB
    HUB -->|"Data Steward"| DQ
    HUB -->|"Leadership"| EXEC
    HUB -->|"Operations Team"| OPS
```

## 2. How Work Runs: Orchestration, Subagents, and Typed Contracts

Stuffing every data-cleaning rule and three separate user interfaces into one long chat thread degrades accuracy and causes cross-talk. Instead, one orchestrator splits the goal into deliberate phases and spawns four specialist subagents with fresh, isolated context windows.

- **How specialized subagents divide the work:**
  - The DE Subagent (`feat/clean-data`) profiles raw files, builds a deterministic Python `pandas` cleaning pipeline with `pytest` tests, quarantines defective rows, and emits a typed data contract.
  - The FE-1 Subagent (`feat/ui-quality`) builds the Data Quality & Cleansing Audit dashboard showing row accounting, auto-repairs, and a searchable quarantine log.
  - The FE-2 Subagent (`feat/ui-executive`) builds the Executive Revenue & Growth dashboard with live filters across region, channel, segment, and month.
  - The FE-3 Subagent (`feat/ui-operations`) builds the Operations, Customer & Product Explorer showing category margins, return rates, discount impact, and sortable tables.
- **Why Phase 1 runs sequentially before Phase 2 fans out:**
  - Multi-agent speed comes from separating hard upstream dependencies from independent downstream work.
  - In Phase 1 (Sequential Data Contract), the DE subagent runs first and merges cleaned JSON files plus TypeScript interfaces (`web/src/types/dataContract.ts`) onto `main`.
  - In Phase 2 (Parallel Frontend Fan-Out), the orchestrator launches FE-1, FE-2, and FE-3 concurrently from that exact commit so every app compiles against one schema.
  - In Phase 3 (Verification and Live Launch), the orchestrator starts three Vite servers on ports `5174`, `5175`, and `5176` and confirms HTTP 200 readiness.
- **Why context engineering keeps parallel outputs cohesive:**
  - Three independent frontend agents never chat with each other, yet every dashboard reconciles to the penny and shares the same layout, typography, and colors.
  - Standing docs (`AGENTS.md`, `docs/domain-notes.md`, `docs/ui-spec.md`) enforce shared business and visual rules across every subagent.
  - The committed data contract (`web/src/types/dataContract.ts`) locks every dashboard onto identical field names and metrics.
  - Shared UI primitives in `web/src/components/ui/` let each subagent spend its runtime on domain visualizations and interactivity.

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

**Diagram: Phase 1 commits a verified data contract before Phase 2 fans out three parallel frontend builds.**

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

    P->>O: Submit live demo prompt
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

## 3. Parallel Execution Without Collisions: Why Git Worktrees

Imagine three engineers trying to edit the same file on one shared desk at the same time: each save overwrites someone else's work. Parallel agents need three separate desks synced to one shared master ledger.

- **Why plain Git branches fail under parallel agents:**
  - A standard Git repository exposes only one working directory on disk.
  - Concurrent agents switching branches inside one checkout overwrite active edits to `web/src/App.tsx`, corrupt the staging index, and break parallel Vite builds.
- **How Git worktrees solve concurrent editing:**
  - One shared `.git` history backs three separate physical folders under `.worktrees/`: `.worktrees/ui-quality`, `.worktrees/ui-executive`, and `.worktrees/ui-operations`.
  - Each worktree checks out its own feature branch (`feat/ui-quality`, `feat/ui-executive`, `feat/ui-operations`) forked from the merged data-contract commit on `main`.
  - All three frontend agents edit, typecheck, and build simultaneously with zero file collisions and zero merge conflicts.
- **How symlinked dependencies protect the five-minute budget:**
  - Running `npm install` inside each new worktree wastes 30 to 90 seconds of network and disk overhead per agent.
  - The helper script (`./scripts/create_worktree.sh`) creates each worktree and symlinks the pre-installed `web/node_modules` directory so builds start in seconds.

| Workspace Strategy | Physical Folders on Disk | Concurrent Agent Behavior | Setup Speed |
| :--- | :--- | :--- | :--- |
| **Plain Git branches** | One shared folder | File collisions, index lock errors, and broken builds | Fast switch, unsafe in parallel |
| **Fresh repository clones** | Three full copies of history and dependencies | Isolated edits with duplicated disk state | Slow due to repeated `npm install` |
| **Git worktrees with symlinked `node_modules`** | Three isolated folders sharing one `.git` store | Zero collisions and clean parallel commits | Near-instant startup |

**Diagram: Git worktrees give parallel frontend agents isolated folders to prevent checkout collisions.**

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

## 4. Why You Can Trust the Output: Safeguards, Gates, and Human Review

Business leaders and engineers ask the same core question about AI-assisted delivery: how do you prove accuracy and keep humans accountable? Every business safeguard in this workflow maps directly to an automated engineering gate that must pass before work moves downstream.

- **Safeguard 1 — Original source files stay untouched:**
  - Upstream exports in `data/raw/` remain strictly read-only throughout the run.
  - Automated tests confirm that raw files never mutate, preserving full audit evidence.
- **Safeguard 2 — Zero silent data loss and exact row accounting:**
  - Defective orders never vanish quietly; every rejected record lands in `quarantine.json` with its original bad values and exact rule code.
  - The Data Gate (`pytest` plus accounting checks) proves all five quarantine rules catch exact defects and enforces `raw_orders == clean_orders + duplicates_removed + quarantined_orders`.
- **Safeguard 3 — Reconciled metrics and contract-locked builds:**
  - All three dashboards read the same verified dataset so executive revenue and operational margin reconcile to the penny.
  - The Frontend Build Gate (`tsc --noEmit` plus `vite build`) proves every dashboard compiles strictly against `web/src/types/dataContract.ts` and bundles cleanly inside its worktree.
- **Safeguard 4 — Runtime proof and explicit human approval:**
  - The Runtime Gate (HTTP 200 check) confirms all three Vite servers serve live pages and cleaned JSON endpoints simultaneously on ports `5174`, `5175`, and `5176` without errors.
  - Each specialist commits to an isolated review branch so human engineers inspect, diff, and approve every line before anything reaches production.

**Diagram: Automated verification gates enforce data integrity and build quality before human sign-off.**

```mermaid
---
title: "Automated Verification Gates and Human Sign-Off"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    RAW["Raw Source Data<br/>━━━<br/>Untouched Exports"]:::c1
    G1["Data Gate<br/>━━━<br/>pytest and Row Math"]:::c4
    G2["Build Gate<br/>━━━<br/>tsc and vite build"]:::c4
    G3["Runtime Gate<br/>━━━<br/>HTTP 200 on 3 Ports"]:::c4
    HUMAN["Human Review<br/>━━━<br/>Inspect Branches"]:::c2
    PROD["Live Release<br/>━━━<br/>Audited Analytics"]:::c3

    RAW -->|"preserves evidence"| G1
    G1 -->|"locks contract"| G2
    G2 -->|"launches apps"| G3
    G3 -->|"proves runtime"| HUMAN
    HUMAN -->|"explicit approval"| PROD
```

| Role Perspective | Common Skepticism | What This Live Demo Proves |
| :--- | :--- | :--- |
| **Business & Leadership** | AI analytics acts like a black box that drops bad rows or bypasses human oversight | Raw files stay untouched, every rejected row appears in the Quarantine Log, metrics reconcile across all three views, and engineers approve every branch |
| **Data Engineers** | AI guesses schemas, hides edge cases, and writes throwaway scripts | The DE agent profiles raw files first, writes deterministic `pandas` code with `pytest` assertions, enforces full row accounting, and publishes a typed contract |
| **Frontend Developers** | Parallel agents cause merge conflicts, invent clashing themes, and ship broken builds | Three FE agents run in isolated Git worktrees, reuse one shared UI kit and design spec, bind strictly to `dataContract.ts`, and pass `tsc` plus `vite build` |
| **Engineering Leadership** | Multi-agent workflows add hype without enterprise delivery discipline | One orchestrator enforces sequential contracts before parallel fan-out, verifies every gate, and launches all three live apps side-by-side in under five minutes |
