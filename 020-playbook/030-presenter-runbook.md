# Presenter Runbook (3–5 Minute Live Demo)

## Pre-Flight (2 Minutes Before the Meeting)

1. Reset the standalone demo repo to a clean baseline:
   ```bash
   ./040-scripts/reset_demo_repo.sh
   ```
2. Open `demo-repo/` in your chosen agent harness in a **brand-new chat**.
3. Open a small terminal tab pointing at `demo-repo/` so you can run `git branch`, `git worktree list`, and `git log --oneline --graph --all` live while agents work.
4. Keep `020-playbook/020-live-prompt.md` copied to your clipboard.
5. **Model pacing tip (3–5 min target):** Select a fast or balanced model tier (for example, Flash / medium reasoning) for the subagents so Phase 1 finishes in ~60–90s and Phase 2 in ~90–120s. Heavy deep-reasoning ("High") models produce equally accurate results but run ~10–12 minutes end-to-end.

## Live Narration Timeline

| Time | What Is Happening | What to Point Out to the Room |
| :--- | :--- | :--- |
| **0:00–0:30** | Paste the prompt. Orchestrator reads `AGENTS.md`, `docs/domain-notes.md`, and `docs/ui-spec.md`. | **Point out context engineering:** "Notice we did not cram every rule into the prompt. Team standards live in `AGENTS.md` and `docs/`, just like human onboarding docs." |
| **0:30–1:45** | **DE subagent** inspects `data/raw/`, writes `pipeline/clean_data.py` + `pipeline/test_clean_data.py`, runs `pytest`, emits JSON + TypeScript contract, and commits `feat/clean-data`. | **Talk to DEs:** "Watch it profile raw files first, catch mixed dates, currencies, duplicates, and orphan customers, quarantine bad rows instead of dropping them silently, and verify with `pytest`." |
| **1:45–2:00** | Orchestrator merges `feat/clean-data` into `main` and runs `./scripts/create_worktree.sh` for 3 worktrees. | **Explain the handoff boundary:** "Phase 2 does not start until the DE contract lands on `main`. Now three FE agents branch cleanly off that exact commit." |
| **2:00–3:45** | **3 FE subagents** run **in parallel** across `.worktrees/ui-quality`, `.worktrees/ui-executive`, and `.worktrees/ui-operations`. | **Talk to FEs:** Run `git worktree list` in your terminal. "Zero merge conflicts—each agent owns an isolated checkout, reuses our shared UI kit, and runs `tsc` + `vite build` to self-verify." |
| **3:45–4:30** | Orchestrator launches Vite servers on `5174`, `5175`, `5176` and outputs the summary table. | Open all three URLs side-by-side in the browser. |
| **4:30–5:00** | Click through the 3 live dashboards. | **Highlight the DE ↔ FE link:** Start on **Data Quality (`:5174`)** to show quarantined rows, then switch to **Executive (`:5175`)** and **Operations (`:5176`)** to show live filters and shared visual consistency. |

## Questions Engineers Always Ask (Quick Answers)

- **"Why didn't the FE agents step on each other?"** Each ran in its own Git worktree and branch, symlinking `node_modules` so startup stayed instant.
- **"How do we trust the DE output?"** Open `pipeline/clean_data.py`, `pipeline/test_clean_data.py`, and the Data Quality dashboard's quarantine table—every transformation is deterministic code with passing tests and an audit trail.
- **"How do we merge this into production?"** Show `git log --graph --all`: every subagent produced an isolated branch ready for normal PR review.

## Demo-Day Recovery Steps

- **If a port is already in use:** Run `./scripts/stop_servers.sh` inside `demo-repo/` and re-run `./scripts/launch_servers.sh`.
- **If an agent stalls or network drops:** Use `backup/*` branches (if saved from a dry run) or re-run `./040-scripts/reset_demo_repo.sh` cleanly after the Q&A.
