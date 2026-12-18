#!/usr/bin/env bash
# Reset `./demo-repo` cleanly back to the `demo-start` baseline tag while
# preserving pre-installed `.venv/` and `web/node_modules/` for instant reruns.

set -euo pipefail

OUTER_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TARGET_DIR="${OUTER_ROOT}/demo-repo"
KEEP_BACKUPS=0

if [[ "${1:-}" == "--keep-backups" ]]; then
  KEEP_BACKUPS=1
fi

if [[ ! -d "${TARGET_DIR}/.git" ]]; then
  echo "demo-repo/ does not exist yet; running materialize_demo_repo.sh..."
  exec "${OUTER_ROOT}/040-scripts/materialize_demo_repo.sh"
fi

# 1. Stop any running dashboard servers
if [[ -x "${TARGET_DIR}/scripts/stop_servers.sh" ]]; then
  "${TARGET_DIR}/scripts/stop_servers.sh" || true
fi

# 2. Remove all linked Git worktrees
while IFS= read -r wt_path; do
  if [[ -n "${wt_path}" && "${wt_path}" != "${TARGET_DIR}" ]]; then
    git -C "${TARGET_DIR}" worktree remove --force "${wt_path}" 2>/dev/null || rm -rf "${wt_path}"
  fi
done < <(git -C "${TARGET_DIR}" worktree list --porcelain | awk '/^worktree /{print substr($0, 10)}')

git -C "${TARGET_DIR}" worktree prune
rm -rf "${TARGET_DIR}/.worktrees"

# 3. Reset main branch and working tree back to demo-start (preserving gitignored .venv and node_modules)
git -C "${TARGET_DIR}" checkout -f main
git -C "${TARGET_DIR}" reset --hard demo-start
git -C "${TARGET_DIR}" clean -fd

# 4. Delete all non-main branches (optionally preserving backup/* branches)
while IFS= read -r branch; do
  [[ -z "${branch}" || "${branch}" == "main" ]] && continue
  if [[ "${KEEP_BACKUPS}" -eq 1 && "${branch}" == backup/* ]]; then
    continue
  fi
  git -C "${TARGET_DIR}" branch -D "${branch}" >/dev/null
done < <(git -C "${TARGET_DIR}" for-each-ref --format='%(refname:short)' refs/heads/)

echo "Reset complete: ${TARGET_DIR} is clean at demo-start ($(git -C "${TARGET_DIR}" rev-parse --short HEAD))."
