# Synthetic Dirty Data Generator (`030-template/020-data/`)

## Purpose

Generates deterministic, realistically corrupted e-commerce exports (`orders.csv`, `customers.csv`, `products.json`) with 10 documented defect classes for `demo-repo/data/raw/`.

## Start Here

Run `python3 generate_raw_data.py --output-dir <path>` to emit the raw files (and optional `--manifest-out <path>` for outer-repo verification).

## Contents

- [AGENTS.md](AGENTS.md) — Rules for maintaining deterministic seeded defects.
- `generate_raw_data.py` — Seeded generator producing `products.json`, `customers.csv`, and `orders.csv`.

## Navigation

- Parent: [../README.md](../README.md)
- Domain cleaning rules: [../010-docs/030-domain-notes.md](../010-docs/030-domain-notes.md)
- Verification suite: [../../090-tests/README.md](../../090-tests/README.md)
