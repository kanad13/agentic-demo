#!/usr/bin/env bash
# Materialize a clean, standalone Git repository at `./demo-repo` from `030-template/`.
# Installs Python 3.12 (.venv with pandas + pytest) and Node dependencies (web/node_modules)
# upfront so live multi-agent demos finish within 3-5 minutes.

set -euo pipefail

OUTER_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
TEMPLATE_DIR="${OUTER_ROOT}/030-template"
TARGET_DIR="${OUTER_ROOT}/demo-repo"

# Stop any running Vite servers from an earlier demo-repo instance
if [[ -x "${TARGET_DIR}/scripts/stop_servers.sh" ]]; then
  "${TARGET_DIR}/scripts/stop_servers.sh" >/dev/null 2>&1 || true
fi

# Preserve pre-installed .venv and web/node_modules if rebuilding in place (unless --fresh)
FRESH=0
if [[ "${1:-}" == "--fresh" ]]; then
  FRESH=1
fi

CACHE_DIR=""
if [[ "${FRESH}" -eq 0 && -d "${TARGET_DIR}" ]]; then
  CACHE_DIR="$(mktemp -d)"
  if [[ -d "${TARGET_DIR}/.venv" ]]; then
    mv "${TARGET_DIR}/.venv" "${CACHE_DIR}/.venv"
  fi
  if [[ -d "${TARGET_DIR}/web/node_modules" ]]; then
    mv "${TARGET_DIR}/web/node_modules" "${CACHE_DIR}/node_modules"
  fi
fi

rm -rf "${TARGET_DIR}"
mkdir -p "${TARGET_DIR}/docs" "${TARGET_DIR}/data/raw" "${TARGET_DIR}/pipeline" "${TARGET_DIR}/scripts" "${TARGET_DIR}/web/public/data"

# Copy target documentation (strips outer-repo numbering prefixes)
cp "${TEMPLATE_DIR}/010-docs/010-target-readme.md" "${TARGET_DIR}/README.md"
cp "${TEMPLATE_DIR}/010-docs/020-target-agents.md" "${TARGET_DIR}/AGENTS.md"
cp "${TEMPLATE_DIR}/010-docs/030-domain-notes.md" "${TARGET_DIR}/docs/domain-notes.md"
cp "${TEMPLATE_DIR}/010-docs/040-ui-spec.md" "${TARGET_DIR}/docs/ui-spec.md"

# Copy web template excluding outer-repo governance README.md/AGENTS.md
rsync -a --exclude 'README.md' --exclude 'AGENTS.md' --exclude 'node_modules' --exclude 'dist' \
  "${TEMPLATE_DIR}/030-web/" "${TARGET_DIR}/web/"

# Copy helper scripts and ensure executability
cp "${TEMPLATE_DIR}/040-scripts/create_worktree.sh" "${TARGET_DIR}/scripts/create_worktree.sh"
cp "${TEMPLATE_DIR}/040-scripts/launch_servers.sh" "${TARGET_DIR}/scripts/launch_servers.sh"
cp "${TEMPLATE_DIR}/040-scripts/stop_servers.sh" "${TARGET_DIR}/scripts/stop_servers.sh"
chmod +x "${TARGET_DIR}/scripts/"*.sh

# Keep empty directories tracked in Git
cat > "${TARGET_DIR}/pipeline/README.md" <<'EOF'
# Data Cleansing Pipeline (`pipeline/`)

Implement `clean_data.py` and `test_clean_data.py` here following `docs/domain-notes.md` and `AGENTS.md`.
EOF
: > "${TARGET_DIR}/web/public/data/.gitkeep"

# Target repo .gitignore (omit trailing slash on web/node_modules so worktree symlinks are also ignored)
cat > "${TARGET_DIR}/.gitignore" <<'EOF'
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
web/node_modules
web/dist/
.worktrees/
.DS_Store
*.log
EOF

# Generate deterministic dirty synthetic data (without leaking answer manifest into demo-repo)
python3 "${TEMPLATE_DIR}/020-data/generate_raw_data.py" --output-dir "${TARGET_DIR}/data/raw"

# Restore or install Python 3.12 virtual environment with pandas + pytest
if [[ -n "${CACHE_DIR}" && -d "${CACHE_DIR}/.venv" ]]; then
  mv "${CACHE_DIR}/.venv" "${TARGET_DIR}/.venv"
else
  uv venv --python 3.12 "${TARGET_DIR}/.venv"
  uv pip install --python "${TARGET_DIR}/.venv/bin/python" pandas pytest
fi

# Restore or install Node dependencies for web/
if [[ -n "${CACHE_DIR}" && -d "${CACHE_DIR}/node_modules" ]]; then
  mv "${CACHE_DIR}/node_modules" "${TARGET_DIR}/web/node_modules"
else
  npm --prefix "${TARGET_DIR}/web" install --no-audit --no-fund
fi

if [[ -n "${CACHE_DIR}" ]]; then
  rm -rf "${CACHE_DIR}"
fi

# Verify baseline shell compiles and builds cleanly before committing
npm --prefix "${TARGET_DIR}/web" run typecheck
npm --prefix "${TARGET_DIR}/web" run build

# Initialize standalone Git repository and tag baseline
git -C "${TARGET_DIR}" init -b main
git -C "${TARGET_DIR}" add -A
git -C "${TARGET_DIR}" commit -m "chore: initialize Northstar Commerce Analytics demo baseline"
git -C "${TARGET_DIR}" tag -a demo-start -m "Clean pre-demo baseline"

echo ""
echo "Materialized standalone demo repository at: ${TARGET_DIR}"
echo "Baseline tag: demo-start ($(git -C "${TARGET_DIR}" rev-parse --short HEAD))"
