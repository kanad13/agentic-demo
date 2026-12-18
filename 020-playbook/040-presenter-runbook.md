# Presenter Runbook (Launch First, Mixed Audience, Zero Dead Air)

## Pre-Flight (2 Minutes Before the Meeting)

1. Reset the standalone demo repo to a clean baseline:
   ```bash
   ./040-scripts/reset_demo_repo.sh
   ```
2. Arrange three views so you can switch smoothly between **business/engineering diagrams**, **live agent execution**, and **Git/browser proof**:
   - **Window A (Agent Harness):** Open `demo-repo/` in a brand-new chat with [030-live-prompt.md](030-live-prompt.md) copied to your clipboard.
   - **Window B (Rendered Markdown Preview — 2 tabs):**
     - Tab 1: [010-business-overview.md](010-business-overview.md) (for the whole room—leadership, product, operations, and engineers).
     - Tab 2: [020-technical-architecture.md](020-technical-architecture.md) (engineering deep dive on subagents, sequence, and Git worktrees).
   - **Window C (Code Editor + Terminal + Browser):** Editor open on `demo-repo/` (Git branch graph + file explorer visible) plus a small terminal tab for `git worktree list` and `git log --all --oneline --graph`.
3. **Model pacing tip (3–5 min target):** Select a fast or balanced model tier (for example, Flash / medium reasoning) for subagents so Phase 1 finishes in ~2–3 min and Phase 2 in ~1.5–2 min.

---

## Live Switch-Back Choreography (Zero Waiting)

Launch the prompt **first**, then walk the whole room through the enterprise story in [010-business-overview.md](010-business-overview.md) while Phase 1 runs, and step into [020-technical-architecture.md](020-technical-architecture.md) as the engineering milestones land live.

| Time | Active Screen | What to Show & Say |
| :--- | :--- | :--- |
| **0:00–0:35** | **Window C → Window A** (Editor → Harness) | Flash `data/raw/orders.csv` for 10 seconds ("broken migration export: mixed currencies, bad dates, negative quantities, orphan customers"). Switch to **Window A**, paste [030-live-prompt.md](030-live-prompt.md), and show the Orchestrator reading standards and launching the first specialist. |
| **0:35–1:45** | **Window B — Tab 1** (`010-business-overview.md`) | **For the whole room (non-technical + engineers):** Walk through **Enterprise Scenario**, **Why One Dataset Needs Three Different Views** (Data Steward vs. Leadership vs. Operations), **Traditional vs. Engineer-Led Agentic Delivery**, and **Governance Safeguards** ("engineers still set the rules and approve every change—AI removes days of manual plumbing with zero silent data drops"). |
| **1:45–2:30** | **Window B — Tab 2 → Window A** (Tech Diagrams 1–3 → Harness DE Logs) | **For DEs & FEs:** Switch to [020-technical-architecture.md](020-technical-architecture.md) (**Spawning Specialized Subagents** + **Orchestration Sequence**). Switch to **Window A** right as DE passes `.venv/bin/pytest`, proves `1,302 = 1,200 + 28 + 74`, and merges `feat/clean-data` onto `main`. |
| **2:30–3:20** | **Window A → Window B Tab 2 → Window C** (Worktree Wow Moment) | Watch the Orchestrator create 3 worktrees and spawn **3 FE subagents in parallel** in **Window A**. Switch to **Window B — Tab 2** (**Section 3: Why Git Worktrees Instead of Plain Branches**) to explain single-checkout collisions vs. isolated directories. Switch to **Window C** to show `.worktrees/ui-*` folders in the editor + run `git worktree list` and `git branch -vv` live. |
| **3:20–4:00** | **Window B — Tab 2 → Window A** (Tech Diagrams 4–5 → Build Gates) | While the 3 parallel FEs finish (~90s), show **Verification Gates** and **Context Engineering** ("shared rules + typed contract + shared UI kit keep three independent apps visually unified"). Switch to **Window A** to show all 3 passing `tsc` + `vite build` gates and `./scripts/launch_servers.sh`. |
| **4:00–5:15** | **Window C** (Terminal Git Graph + 3 Browser Tabs) | Run `git log --all --oneline --graph` so engineers see the clean fan-out history. Open `http://127.0.0.1:5174` (**Data Quality**: filter Quarantine Log by `orphan_foreign_key`), `:5175` (**Executive**: slice Region filter live), and `:5176` (**Operations**: switch Top Products / Top Customers tabs). Point out penny-exact reconciled numbers (`1,200` orders, `$270.1K` net revenue, `$134.7K` gross margin, `81` returns) across all three views. |

*(Tip for executive-only sessions: stay on Window B Tab 1 (`010-business-overview.md`) and jump straight to the 3 live browser dashboards at 4:00, skipping the Git worktree deep dive.)*

---

## Questions Stakeholders & Engineers Always Ask (Quick Answers)

- **Business / Leadership: "Does this replace engineers or bypass governance?"** No. Engineers author the business rules, FX rates, quarantine policies, and UI standards—and every agent deliverable lands on an isolated review branch for human approval before production.
- **Business / Leadership: "How do we know bad records weren't silently deleted?"** Open the Data Quality dashboard (`:5174`): every rejected row sits in the Quarantine Log with its original raw fields and rejection code, and raw source files stay untouched.
- **Engineers: "Why worktrees instead of normal branches?"** One repo folder checks out only one branch at a time. Worktrees give all three parallel FE subagents separate folders on disk sharing one `.git` history—zero collisions, zero merge conflicts.
- **Engineers: "Why did all 3 dashboards look like one cohesive product?"** Context engineering: `AGENTS.md`, `docs/ui-spec.md`, pre-built primitives in `web/src/components/ui/`, and the DE's `web/src/types/dataContract.ts`.

---

## Demo-Day Recovery Steps

- **If a port is already in use:** Run `./scripts/stop_servers.sh` inside `demo-repo/` and re-run `./scripts/launch_servers.sh`.
- **If an agent stalls or network drops:** Reset cleanly after Q&A via `./040-scripts/reset_demo_repo.sh`.
