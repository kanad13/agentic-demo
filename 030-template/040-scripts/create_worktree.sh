#!/usr/bin/env bash
# Create an isolated Git worktree for a parallel Frontend subagent and symlink
# `web/node_modules` from the root repository so builds start immediately
# without redundant `npm install` runs.

set -euo pipefail

if [[ $# -lt 2 ]]; then
  echo "Usage: $0 <worktree-name> <branch-name> [base-ref]" >&2
  exit 1
fi

WORKTREE_NAME="$1"
BRANCH_NAME="$2"
BASE_REF="${3:-main}"

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
WORKTREE_DIR="${REPO_ROOT}/.worktrees/${WORKTREE_NAME}"

mkdir -p "${REPO_ROOT}/.worktrees"

if [[ -d "${WORKTREE_DIR}" ]]; then
  echo "Worktree already exists at ${WORKTREE_DIR}; reusing existing checkout."
else
  if git -C "${REPO_ROOT}" show-ref --verify --quiet "refs/heads/${BRANCH_NAME}"; then
    git -C "${REPO_ROOT}" worktree add "${WORKTREE_DIR}" "${BRANCH_NAME}"
  else
    git -C "${REPO_ROOT}" worktree add -b "${BRANCH_NAME}" "${WORKTREE_DIR}" "${BASE_REF}"
  fi
fi

# Symlink pre-installed node_modules so tsc and vite work immediately
if [[ -d "${REPO_ROOT}/web/node_modules" && ! -e "${WORKTREE_DIR}/web/node_modules" ]]; then
  ln -s "${REPO_ROOT}/web/node_modules" "${WORKTREE_DIR}/web/node_modules"
fi

echo "Ready: worktree=${WORKTREE_DIR} branch=${BRANCH_NAME} base=${BASE_REF}"
