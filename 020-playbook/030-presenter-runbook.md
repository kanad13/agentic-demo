# Presenter Runbook (Launch First, Mixed Audience, Zero Dead Air)

Run the live prompt before walking through the guide so agents execute in the background while you explain the what, how, and why from one unified document.

## 1. Pre-Flight Setup (2 Minutes Before the Meeting)

Prepare a clean workspace and three screen-share windows so you never juggle multiple slide tabs during the live session.

- **Reset the demo workspace:**
  - Run `./040-scripts/reset_demo_repo.sh` to restore `demo-repo/` to its clean `demo-start` baseline.
- **Arrange three screen-share windows:**
  - Open `demo-repo/` in Window A (Agent Harness) as a fresh chat with [020-live-prompt.md](020-live-prompt.md) copied to your clipboard.
  - Open [010-agentic-workflow-guide.md](010-agentic-workflow-guide.md) in Window B (Rendered Markdown Preview) as a single tab scrolled to the top.
  - Open `demo-repo/` in Window C (Code Editor, Terminal, and Browser) with the file tree, Git graph, and a terminal ready for `git worktree list` and `git log --all --oneline --graph`.
- **Select model speed for the 3–5 minute target:**
  - Choose a fast or balanced model tier (for example, Flash or medium reasoning) for subagents so Phase 1 finishes in ~2–3 minutes and Phase 2 finishes in ~1.5–2 minutes.

## 2. Launch-First Switch-Back Choreography

Start execution in **Window A** immediately, then scroll steadily down **Window B** ([010-agentic-workflow-guide.md](010-agentic-workflow-guide.md)) as each live engineering milestone lands.

| Time | Active Screen | Guide Section | What to Show and Explain (What / How / Why) |
| :--- | :--- | :--- | :--- |
| **0:00–0:40** | **Window C → Window A** (Editor → Harness) | Orientation | Flash `demo-repo/` structure (`data/raw/orders.csv`, `AGENTS.md`, `docs/domain-notes.md`, `web/src/components/ui/`) to anchor *"this looks just like your real repo."* Switch to **Window A**, paste [020-live-prompt.md](020-live-prompt.md), and show the orchestrator reading standards and launching Phase 1. |
| **0:40–1:45** | **Window B** (`010-agentic-workflow-guide.md`) | Orientation + Section 1 | Explain **What** changes from single-turn chat and manual handoffs, **Why** one dataset needs three stakeholder views, and **Why** pre-existing repo rules and shared UI components make AI reliable. |
| **1:45–2:30** | **Window B → Window A** | Section 2 → DE Logs | Walk through **Orchestration, Subagents, and Typed Contracts** (why Phase 1 locks the data contract on `main` first). Switch to **Window A** as DE passes `.venv/bin/pytest`, proves `1,302 = 1,200 + 28 + 74`, and merges `feat/clean-data` onto `main`. |
| **2:30–3:20** | **Window A → Window B → Window C** | Section 3 → Worktrees | Watch the orchestrator create three worktrees and spawn **3 FE subagents in parallel** in **Window A**. Switch to **Window B** (**Section 3: Why Git Worktrees**) to give the separate-desks analogy and checkout-collision explanation. Switch to **Window C** to reveal `.worktrees/ui-*` and run `git worktree list`. |
| **3:20–4:00** | **Window B → Window A** | Section 4 → Build Gates | Walk through **Safeguards, Gates, and Human Review** while the parallel FE builds finish (~90s). Switch to **Window A** to show all three passing `tsc --noEmit` plus `vite build` gates and `./scripts/launch_servers.sh`. |
| **4:00–5:15** | **Window C** (Terminal + 3 Browser Tabs) | Live Proof | Run `git log --all --oneline --graph` to show the clean branch fan-out. Open `http://127.0.0.1:5174` (**Data Quality**: filter Quarantine Log by `orphan_foreign_key`), `:5175` (**Executive**: slice Region live), and `:5176` (**Operations**: switch Top Products and Top Customers tabs). Point out penny-exact reconciliation across views (`1,200` orders, `$270.1K` net revenue, `$134.7K` gross margin, `81` returns). |

### Audience Pacing Adjustments

| Room Composition | How to Pace `010-agentic-workflow-guide.md` |
| :--- | :--- |
| **Mixed business and engineering room (default)** | Follow the full 0:00–5:15 choreography from Orientation through Section 4. |
| **Executive or non-technical only** | Spend 2 minutes on Orientation, Section 1, and Section 4's governance table; skim Sections 2–3 using the plain-English leads, then jump straight to the three live browser dashboards at 4:00. |
| **Deep engineering team (DE + FE)** | Spend 30 seconds on Section 1, then spend extra time in Sections 2–4 inspecting `dataContract.ts`, `git worktree list`, `git log --all --oneline --graph`, and live `pytest`/`tsc` output. |

## 3. Live Q&A Cheat Sheet

Keep answers short and anchored to what the room can inspect on screen right now.

- **Business / Leadership — "Does this replace engineers or bypass governance?"**
  - Engineers author the business rules, FX rates, quarantine policies, and UI standards inside the repository.
  - Every agent deliverable lands on an isolated review branch for human inspection and approval before production.
- **Business / Leadership — "How do we know bad records were not silently deleted?"**
  - Open Data Quality (`:5174`) to inspect every rejected row in the Quarantine Log with its original raw fields and exact rule code.
  - Raw source files in `data/raw/` remain untouched, and automated tests enforce `raw = clean + duplicates + quarantined`.
- **Engineers — "Why use Git worktrees instead of normal branches?"**
  - One repo folder checks out only one branch at a time, so parallel edits collide on disk and corrupt the Git index.
  - Worktrees give each parallel FE subagent an isolated folder sharing one `.git` history, plus symlinked `web/node_modules` for instant builds.
- **Engineers — "Why did all three dashboards look like one cohesive product?"**
  - Every agent reads `AGENTS.md`, `docs/ui-spec.md`, shared components in `web/src/components/ui/`, and the DE's `web/src/types/dataContract.ts`.

## 4. Dry-Run Acceptance Criteria

Confirm all five conditions hold within 3–5 minutes during any pre-session rehearsal:

- **Data cleansing and immutability:**
  - The DE subagent detects and resolves all 10 seeded defect classes in `data/raw/`, leaves raw files untouched, and passes `.venv/bin/pytest`.
- **Contract handoff before fan-out:**
  - Clean JSON outputs, `audit_summary.json` (with 6 concise repair counters), `quarantine.json`, and `web/src/types/dataContract.ts` merge onto `main` before FE worktrees branch.
- **Parallel build verification:**
  - Three FE subagents commit passing (`tsc` and `vite build`) dashboards on three distinct branches (`feat/ui-quality`, `feat/ui-executive`, `feat/ui-operations`).
- **Simultaneous live runtime:**
  - All three Vite servers run simultaneously on distinct ports (`5174`, `5175`, `5176` or free ports) with zero browser console errors.
- **Visual and metric cohesion:**
  - All three dashboards share cohesive styling and display reconciled live metrics matching the DE audit output.

## 5. Demo-Day Recovery Steps

Use these two recovery commands if local ports or network connections misbehave during a live session.

- **Port already in use:**
  - Run `./scripts/stop_servers.sh` inside `demo-repo/`, then re-run `./scripts/launch_servers.sh`.
- **Agent stalls or network drops:**
  - Finish Q&A from [010-agentic-workflow-guide.md](010-agentic-workflow-guide.md), then reset cleanly via `./040-scripts/reset_demo_repo.sh`.
