#!/usr/bin/env bash
# Canonical verification entrypoint for the Agentic AI Team Demo repository.

set -euo pipefail

OUTER_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DEMO_DIR="${OUTER_ROOT}/demo-repo"

if [[ ! -d "${DEMO_DIR}/.git" || ! -x "${DEMO_DIR}/.venv/bin/pytest" ]]; then
  echo "Materializing demo-repo/ before running verification suite..."
  "${OUTER_ROOT}/040-scripts/materialize_demo_repo.sh"
fi

"${DEMO_DIR}/.venv/bin/pytest" -v "${OUTER_ROOT}/090-tests/test_outer_repo.py"
