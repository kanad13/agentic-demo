#!/usr/bin/env bash
# Stop Vite dev servers started by `scripts/launch_servers.sh`.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PID_FILE="${REPO_ROOT}/.worktrees/.server_pids"

if [[ -f "${PID_FILE}" ]]; then
  while read -r pid wt_name port; do
    if [[ -n "${pid:-}" ]] && kill -0 "${pid}" 2>/dev/null; then
      # Kill child processes (vite under npm) as well as the parent npm PID
      pkill -P "${pid}" 2>/dev/null || true
      kill "${pid}" 2>/dev/null || true
      echo "Stopped ${wt_name} (PID ${pid}, port ${port})"
    fi
  done < "${PID_FILE}"
  rm -f "${PID_FILE}"
fi
