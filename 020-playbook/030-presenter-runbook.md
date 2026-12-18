# Presenter Runbook (Launch First, Zero Dead Air)

## Pre-Flight (2 Minutes Before the Meeting)

1. Reset the standalone demo repo to a clean baseline:
   ```bash
   ./040-scripts/reset_demo_repo.sh
   ```
2. Arrange three views so you can switch smoothly between **conceptual diagrams**, **live agent execution**, and **Git/browser proof**:
   - **Window A (Agent Harness):** Open `demo-repo/` in a brand-new chat with [020-live-prompt.md](020-live-prompt.md) copied to your clipboard.
   - **Window B (Rendered Markdown Preview):** Open [010-audience-overview.md](010-audience-overview.md) so the Mermaid diagrams are ready to screen-share.
   - **Window C (Code Editor + Terminal + Browser):** Editor open on `demo-repo/` (with Git branch graph / file explorer visible) plus a small terminal tab for `git worktree list` and `git log --all --oneline --graph`.
3. **Model pacing tip (3–5 min target):** Select a fast or balanced model tier (for example, Flash / medium reasoning) for subagents so Phase 1 finishes in ~75–100s and Phase 2 in ~90–110s.

---

## Live Switch-Back Choreography (Zero Waiting)

Launch the prompt **first**, then walk through the diagrams in [010-audience-overview.md](010-audience-overview.md) while Phase 1 runs in the background. Switch back to the harness and editor at each milestone so the room sees diagram → live proof 1-to-1.

| Time | Active Screen | What to Show & Say |
| :--- | :--- | :--- |
| **0:00–0:35** | **Window C → Window A** (Editor → Harness) | Flash `data/raw/orders.csv` for 10 seconds ("mixed dates, EUR/GBP symbols, negative quantities, orphan IDs"). Switch to **Window A**, paste the prompt, and watch the Orchestrator read `AGENTS.md` and **spawn the DE Subagent**. |
| **0:35–1:30** | **Window B** (`010-audience-overview.md` Diagrams 1–2) | While DE runs in the background, show **Intro Diagram** (chat vs. closed agentic loop) and **Section 1: Spawning Specialized Subagents** ("Each subagent gets its own clean context window—1 DE + 3 FE specialists instead of one bloated thread"). |
| **1:30–2:15** | **Window B → Window A** (Diagram 3 → Harness DE Logs) | Show **Section 2: Orchestration Sequence** (why Phase 1 must merge the typed contract before Phase 2 starts). Switch to **Window A** right as DE runs `.venv/bin/pytest` and commits `feat/clean-data` → Orchestrator merges into `main`. Point to the passing `pytest` output and row accounting (`1,302 = 1,200 + 28 + 74`). |
| **2:15–3:05** | **Window A → Window B → Window C** (Worktree Wow Moment) | Watch the Orchestrator run `create_worktree.sh` and **spawn 3 FE subagents in parallel** in **Window A**. Switch to **Window B** (**Section 3: Why Git Worktrees Instead of Plain Branches**) to explain why parallel agents collide on a single checkout. Immediately switch to **Window C** and show `.worktrees/ui-*` folders in the editor + run `git worktree list` and `git branch -vv` live! |
| **3:05–3:45** | **Window B → Window A** (Diagrams 4–5 → FE Build Gates) | While the 3 parallel FEs finish building (~90s total), show **Section 4 (Verification Gates)** and **Section 5 (Context Engineering)** ("Why won't 3 agents invent 3 clashing UIs? Shared `ui-spec.md`, shared UI kit, and the DE's `dataContract.ts`"). Switch to **Window A** to show all 3 passing `tsc` + `vite build` gates and `./scripts/launch_servers.sh`. |
| **3:45–5:00** | **Window C** (Terminal Git Graph + 3 Browser Tabs) | Run `git log --all --oneline --graph` so the room sees the exact diamond/fan-out branch topology live. Open `http://127.0.0.1:5174` (**Data Quality**: filter Quarantine Log by `orphan_foreign_key`), `:5175` (**Executive**: change Region filter live), and `:5176` (**Operations**: switch Top Products / Top Customers tabs). Point out penny-exact reconciled totals (`1,200` orders, `$270.1K` net revenue, `$134.7K` gross margin, `81` returns) across three independent branches. |

---

## Questions Engineers Always Ask (Quick Answers)

- **"Why worktrees instead of normal branches?"** One repo folder can check out only one branch at a time. Worktrees give all three parallel FE subagents separate folders on disk sharing one `.git` history—zero collisions, zero merge conflicts.
- **"How do we trust the DE agent didn't hallucinate or silently drop rows?"** Open `pipeline/clean_data.py`, `pipeline/test_clean_data.py`, and the Data Quality dashboard (`:5174`): every bad row sits in `quarantine.json` with its original raw fields and rejection code, and `pytest` asserts `raw == clean + duplicates + quarantined`.
- **"Why did all 3 dashboards look like one cohesive app?"** Context engineering: `AGENTS.md`, `docs/ui-spec.md`, pre-built primitives in `web/src/components/ui/`, and the DE's `web/src/types/dataContract.ts`.
- **"How does this fit into our real PR workflow?"** Run `git branch -vv`: every specialist produced an isolated, reviewable feature branch ready for standard pull requests.

---

## Demo-Day Recovery Steps

- **If a port is already in use:** Run `./scripts/stop_servers.sh` inside `demo-repo/` and re-run `./scripts/launch_servers.sh`.
- **If an agent stalls or network drops:** Reset cleanly after Q&A via `./040-scripts/reset_demo_repo.sh`.
