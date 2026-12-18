#!/usr/bin/env bash
# Launch Vite dev servers for all three Frontend worktrees on distinct ports,
# wait for HTTP 200 readiness, and record PIDs in `.worktrees/.server_pids`.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOG_DIR="${REPO_ROOT}/.worktrees/.logs"
PID_FILE="${REPO_ROOT}/.worktrees/.server_pids"

# Stop prior servers launched by this script before starting fresh instances
if [[ -x "${REPO_ROOT}/scripts/stop_servers.sh" ]]; then
  "${REPO_ROOT}/scripts/stop_servers.sh" >/dev/null 2>&1 || true
fi

mkdir -p "${LOG_DIR}"
: > "${PID_FILE}"

pick_free_port() {
  local preferred="$1"
  python3 - "$preferred" <<'PY'
import socket, sys
preferred = int(sys.argv[1])
def is_free(p: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try:
            s.bind(("127.0.0.1", p))
            return True
        except OSError:
            return False

if is_free(preferred):
    print(preferred)
else:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        print(s.getsockname()[1])
PY
}

SPECS=(
  "ui-quality:feat/ui-quality:5174:Data Quality & Cleansing Audit"
  "ui-executive:feat/ui-executive:5175:Executive Revenue & Growth"
  "ui-operations:feat/ui-operations:5176:Operations, Customer & Product Explorer"
)

URLS=()

for spec in "${SPECS[@]}"; do
  IFS=':' read -r wt_name branch pref_port label <<< "${spec}"
  wt_path="${REPO_ROOT}/.worktrees/${wt_name}"
  if [[ ! -d "${wt_path}/web" ]]; then
    echo "ERROR: Missing worktree ${wt_path}/web" >&2
    exit 1
  fi
  if [[ -d "${REPO_ROOT}/web/node_modules" && ! -e "${wt_path}/web/node_modules" ]]; then
    ln -s "${REPO_ROOT}/web/node_modules" "${wt_path}/web/node_modules"
  fi

  port="$(pick_free_port "${pref_port}")"
  log_file="${LOG_DIR}/${wt_name}.log"

  # Launch Vite in its own detached session (`start_new_session=True`) so it survives
  # non-daemon command exits across agent harnesses while staying stoppable via PID file.
  python3 - "${wt_path}/web" "${port}" "${log_file}" "${PID_FILE}" "${wt_name}" <<'PY'
import subprocess, sys
web_dir, port, log_file, pid_file, wt_name = sys.argv[1:6]
with open(log_file, "wb") as log:
    proc = subprocess.Popen(
        ["./node_modules/.bin/vite", "--port", port, "--strictPort", "--host", "127.0.0.1"],
        cwd=web_dir,
        stdin=subprocess.DEVNULL,
        stdout=log,
        stderr=subprocess.STDOUT,
        start_new_session=True,
    )
with open(pid_file, "a", encoding="utf-8") as pf:
    pf.write(f"{proc.pid} {wt_name} {port}\n")
PY

  ready=0
  for _ in $(seq 1 30); do
    if curl -fsS "http://127.0.0.1:${port}/" >/dev/null 2>&1; then
      ready=1
      break
    fi
    sleep 0.5
  done

  if [[ "${ready}" -ne 1 ]]; then
    echo "ERROR: Server for ${wt_name} failed to start on port ${port}. Log:" >&2
    cat "${log_file}" >&2 || true
    exit 1
  fi

  URLS+=("${label}|${branch}|.worktrees/${wt_name}|http://127.0.0.1:${port}")
done

echo ""
echo "All 3 dashboard servers are live:"
printf "%-40s | %-20s | %-25s | %s\n" "Dashboard" "Branch" "Worktree" "URL"
printf "%-40s-+-%-20s-+-%-25s-+-%s\n" "----------------------------------------" "--------------------" "-------------------------" "------------------------"
for entry in "${URLS[@]}"; do
  IFS='|' read -r label branch wt url <<< "${entry}"
  printf "%-40s | %-20s | %-25s | %s\n" "${label}" "${branch}" "${wt}" "${url}"
done
