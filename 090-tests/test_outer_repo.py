#!/usr/bin/env python3
"""Automated verification suite for the Agentic AI Team Demo repository.

Verifies outer-repository documentation hygiene, harness portability, audience-guide
boundaries, seeded dirty-data defects, materialized demo-repo health, and worktree
teardown so demo changes cannot silently break live presenter runs.

Verifies:
1. Project-scaffolding invariants (numbering, paired README.md + AGENTS.md, portable relative links).
2. Harness-agnostic purity inside `030-template/` and `020-playbook/020-live-prompt.md`.
3. Unified audience-guide purity (no internal governance IDs anywhere; no low-level CLI jargon in Orientation/Section 1; Mermaid diagram coverage across all sections).
4. Actual presence of all 10 seeded dirty-data defect classes in raw CSV/JSON outputs.
5. Materialized `demo-repo/` health (standalone Git repo, demo-start tag, Python venv, Node build).
6. End-to-end worktree creation, node_modules symlink, and `reset_demo_repo.sh` cleanup lifecycle.
"""

from __future__ import annotations

import csv
import json
import re
import subprocess
import sys
from pathlib import Path

OUTER_ROOT = Path(__file__).resolve().parent.parent
DEMO_DIR = OUTER_ROOT / "demo-repo"
TEMPLATE_DIR = OUTER_ROOT / "030-template"

NUMBERED_RE = re.compile(r"^\d{3}-[a-z0-9-]+(?:\.md)?$")
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

# Allowed unnumbered root entries per project-scaffolding invariants
ALLOWED_ROOT_UNNUMBERED = {
    "README.md",
    "AGENTS.md",
    ".gitignore",
    ".git",
    ".github",
    ".githooks",
    ".pytest_cache",
    ".DS_Store",
    ".env.example",
    "LICENSE",
    "demo-repo",  # gitignored materialized standalone output
}

# Language-import inner dirs allowed unnumbered inside numbered parents
INNER_LANG_PARENTS = {
    TEMPLATE_DIR / "030-web",
}


def iter_tracked_dirs() -> list[Path]:
    """Return all project directories that must carry paired README.md + AGENTS.md."""
    dirs: list[Path] = []
    for path in sorted(OUTER_ROOT.rglob("*")):
        if not path.is_dir():
            continue
        rel_parts = path.relative_to(OUTER_ROOT).parts
        if any(p.startswith(".") for p in rel_parts):
            continue
        if rel_parts[0] == "demo-repo":
            continue
        if any(p in {"node_modules", "__pycache__", "dist"} for p in rel_parts):
            continue
        # Inner language-import subdirs under 030-template/030-web/src are exempt from paired docs
        if any(parent in path.parents for parent in INNER_LANG_PARENTS):
            continue
        dirs.append(path)
    return dirs


def test_scaffolding_root_hygiene_and_numbering() -> None:
    for entry in OUTER_ROOT.iterdir():
        name = entry.name
        if name in ALLOWED_ROOT_UNNUMBERED:
            continue
        assert NUMBERED_RE.match(name), f"Unexpected unnumbered root entry: {name}"


def test_scaffolding_paired_readme_and_agents() -> None:
    assert (OUTER_ROOT / "README.md").is_file()
    assert (OUTER_ROOT / "AGENTS.md").is_file()
    for folder in iter_tracked_dirs():
        assert NUMBERED_RE.match(folder.name), f"Unnumbered folder: {folder.relative_to(OUTER_ROOT)}"
        assert (folder / "README.md").is_file(), f"Missing README.md in {folder.relative_to(OUTER_ROOT)}"
        assert (folder / "AGENTS.md").is_file(), f"Missing AGENTS.md in {folder.relative_to(OUTER_ROOT)}"


def test_scaffolding_markdown_links_resolve() -> None:
    md_files = [
        p
        for p in OUTER_ROOT.rglob("*.md")
        if "demo-repo" not in p.relative_to(OUTER_ROOT).parts
        and not any(part.startswith(".") for part in p.relative_to(OUTER_ROOT).parts)
        and "node_modules" not in p.parts
    ]
    assert len(md_files) >= 10
    for md in md_files:
        text = md.read_text(encoding="utf-8")
        # Strip fenced code blocks before checking links
        stripped = re.sub(r"```[\s\S]*?```", "", text)
        for match in LINK_RE.finditer(stripped):
            target = match.group(1).strip()
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_path = target.split("#", 1)[0]
            if not target_path:
                continue
            resolved = (md.parent / target_path).resolve()
            assert resolved.exists(), f"Broken link in {md.relative_to(OUTER_ROOT)}: {target}"


def test_no_harness_lockin_or_outer_leaks_in_template() -> None:
    """Confirm template docs and the live prompt stay vendor-agnostic and outer-repo-free."""
    forbidden = ["antigravity", "claude code", "cursor", "invoke_subagent", "/Users/", "030-template", "090-tests"]
    targets = list((TEMPLATE_DIR / "010-docs").glob("0*.md")) + [
        OUTER_ROOT / "020-playbook" / "020-live-prompt.md",
    ]
    for path in targets:
        assert path.is_file(), f"Missing harness-purity target: {path.relative_to(OUTER_ROOT)}"
        lower = path.read_text(encoding="utf-8").lower()
        for token in forbidden:
            assert token.lower() not in lower, f"Found forbidden token '{token}' in {path.relative_to(OUTER_ROOT)}"


def test_audience_guide_progressive_purity_and_diagrams() -> None:
    """Enforce internal-leak purity, jargon-free opening layers, and diagram coverage.

    Screen-shareable narrative must stay free of outer-repo governance tokens, keep
    Orientation + Section 1 accessible to non-technical stakeholders before technical
    sections begin at `## 2.`, and preserve Mermaid visual coverage across sections.
    """
    guide = OUTER_ROOT / "020-playbook" / "010-agentic-workflow-guide.md"
    assert guide.is_file()
    text = guide.read_text(encoding="utf-8")

    # Screen-shareable audience guide must never leak internal governance IDs or backstage paths
    internal_leaks = ["ADR-", "090-tests", "030-template", "Last verified:"]
    for leak in internal_leaks:
        assert leak not in text, f"Internal leak '{leak}' found in audience guide {guide.name}"

    # Verify progressive visual coverage: at least one Mermaid diagram per top-level section
    mermaid_blocks = re.findall(r"```mermaid\b", text)
    assert len(mermaid_blocks) >= 5, f"Expected >=5 Mermaid diagrams in {guide.name}, found {len(mermaid_blocks)}"

    # Orientation + Section 1 must stay accessible to non-technical stakeholders
    parts = text.split("\n## 2.", 1)
    assert len(parts) == 2, f"Expected progressive engineering boundary (`## 2.`) in {guide.name}"
    opening_lower = parts[0].lower()
    for jargon in ["git worktree", "tsc --noemit", "vite build", "pytest", "node_modules"]:
        assert jargon not in opening_lower, (
            f"Low-level engineering jargon '{jargon}' found before Section 2 in {guide.name}"
        )


def test_seeded_defects_present_in_generated_raw_data(tmp_path: Path) -> None:
    gen_script = TEMPLATE_DIR / "020-data" / "generate_raw_data.py"
    out_dir = tmp_path / "raw"
    manifest_path = tmp_path / "manifest.json"
    res = subprocess.run(
        [sys.executable, str(gen_script), "--output-dir", str(out_dir), "--manifest-out", str(manifest_path)],
        capture_output=True,
        text=True,
        check=True,
    )
    assert "1302 orders" in res.stdout

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    products = json.loads((out_dir / "products.json").read_text(encoding="utf-8"))
    with (out_dir / "customers.csv").open(encoding="utf-8") as fh:
        customers = list(csv.DictReader(fh))
    with (out_dir / "orders.csv").open(encoding="utf-8") as fh:
        orders = list(csv.DictReader(fh))

    assert len(products) == manifest["products"]["raw_count"] == 42
    assert len(customers) == manifest["customers"]["raw_count"] == 232
    assert len(orders) == manifest["orders"]["raw_count"] == 1302

    # Defect-sensitive content assertions (prove raw files truly hold dirty defects)
    assert sum(1 for p in products if p["unit_cost_usd"] is None) == 5
    assert any(isinstance(p["unit_price_usd"], str) and "$" in p["unit_price_usd"] for p in products)
    assert any(p["category"] == "Apparrel" for p in products)
    assert any(c["region"].strip().lower() in {"us", "usa", "eu", "apac"} for c in customers)
    assert any(not c["email"] or "@" not in c["email"] for c in customers)
    assert any(o["order_date"] in {"2026-02-30", "2099-05-01", "TBD"} for o in orders)
    assert any(o["currency"] == "JPY" or o["unit_price_raw"] == "N/A" for o in orders)
    assert any(o["customer_id"].startswith("CUST-99") for o in orders)
    assert any(o["product_id"].startswith("PRD-99") for o in orders)
    assert any(o["quantity"] == "0" or o["discount_pct"] in {"75", "120", "-15"} for o in orders)
    assert any(o["quantity"].startswith("-") and o["status"].lower() == "completed" for o in orders)
    assert any("€" in o["unit_price_raw"] or "£" in o["unit_price_raw"] for o in orders)


def test_materialized_demo_repo_baseline_health() -> None:
    assert (DEMO_DIR / ".git").is_dir()
    # Confirm demo-start tag exists
    tag_check = subprocess.run(
        ["git", "-C", str(DEMO_DIR), "rev-parse", "--verify", "demo-start"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert len(tag_check.stdout.strip()) == 40

    # Confirm no secret answer key leaked into tracked or data files of demo-repo
    tracked_files = subprocess.run(
        ["git", "-C", str(DEMO_DIR), "ls-files"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    assert not [f for f in tracked_files if "manifest" in f.lower()]
    assert not list((DEMO_DIR / "data").rglob("*manifest*"))

    # Confirm Python 3.12 venv has pandas + pytest
    py_check = subprocess.run(
        [str(DEMO_DIR / ".venv/bin/python"), "-c", "import pandas, pytest; print(pandas.__version__)"],
        capture_output=True,
        text=True,
        check=True,
    )
    assert py_check.stdout.strip() != ""

    # Confirm baseline React shell typechecks and builds
    subprocess.run(["npm", "--prefix", str(DEMO_DIR / "web"), "run", "typecheck"], check=True)
    subprocess.run(["npm", "--prefix", str(DEMO_DIR / "web"), "run", "build"], check=True)


def test_worktree_creation_and_reset_lifecycle() -> None:
    # Ensure clean baseline before testing worktree creation
    subprocess.run([str(OUTER_ROOT / "040-scripts/reset_demo_repo.sh")], check=True)

    # Create a temporary test worktree via the bundled helper script
    subprocess.run(
        [str(DEMO_DIR / "scripts/create_worktree.sh"), "test-smoke", "feat/test-smoke"],
        check=True,
    )
    wt_dir = DEMO_DIR / ".worktrees" / "test-smoke"
    assert wt_dir.is_dir()
    assert (wt_dir / "web" / "node_modules").is_symlink()

    # Confirm symlinked node_modules does not pollute git status inside worktree
    wt_status = subprocess.run(
        ["git", "-C", str(wt_dir), "status", "--short"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    assert wt_status == "", f"Worktree git status should be clean, got: {wt_status}"

    # Verify typecheck works inside the isolated worktree with symlinked node_modules
    subprocess.run(["npm", "--prefix", str(wt_dir / "web"), "run", "typecheck"], check=True)

    # Reset demo-repo and verify complete teardown while preserving .venv and web/node_modules
    subprocess.run([str(OUTER_ROOT / "040-scripts/reset_demo_repo.sh")], check=True)
    assert not (DEMO_DIR / ".worktrees").exists()
    assert (DEMO_DIR / ".venv" / "bin" / "pytest").is_file()
    assert (DEMO_DIR / "web" / "node_modules").is_dir()
    branches = subprocess.run(
        ["git", "-C", str(DEMO_DIR), "branch", "--format=%(refname:short)"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip().splitlines()
    assert branches == ["main"]
