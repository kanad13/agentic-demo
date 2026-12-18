#!/usr/bin/env python3
"""Deterministic synthetic dirty e-commerce dataset generator.

Creates realistic legacy migration exports (`products.json`, `customers.csv`,
`orders.csv`) containing ten documented defect classes aligned with
`docs/domain-notes.md`. Each quarantined order violates exactly one quarantine
rule so reason-code counts are deterministic regardless of check ordering.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import random
from pathlib import Path
from typing import Any

SEED = 42

CANONICAL_CATEGORIES = [
    "Electronics",
    "Home & Kitchen",
    "Apparel",
    "Sports & Outdoors",
    "Office",
]

DIRTY_CATEGORY_VARIANTS: dict[str, list[str]] = {
    "Electronics": ["electronics ", "ELECTRONICS", "  Electronics"],
    "Home & Kitchen": ["HOME & KITCHEN", "home & kitchen ", "Home and Kitchen"],
    "Apparel": ["Apparrel", "apparel ", "APPAREL"],
    "Sports & Outdoors": ["Sports & Outdoor", "sports & outdoors", "SPORTS & OUTDOORS "],
    "Office": ["office ", "OFFICE", "  office"],
}

CANONICAL_REGIONS = ["North America", "EMEA", "APAC", "LATAM"]

DIRTY_REGION_VARIANTS: dict[str, list[str]] = {
    "North America": ["us", "USA", "United States", "north america", " North America "],
    "EMEA": ["eu", "Europe", "emea", "EMEA "],
    "APAC": ["apac", "Asia-Pacific", "APAC "],
    "LATAM": ["latam", "Latin America", "LATAM "],
}

CANONICAL_SEGMENTS = ["Consumer", "SMB", "Enterprise"]

DIRTY_SEGMENT_VARIANTS: dict[str, list[str]] = {
    "Consumer": ["consumer", "CONSUMER ", " Consumer"],
    "SMB": ["smb", "Smb ", "SMB "],
    "Enterprise": ["enterprise", "ENTERPRISE", " Enterprise "],
}

FX_RATES = {"USD": 1.00, "EUR": 1.08, "GBP": 1.27, "CAD": 0.74}
CURRENCY_SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£", "CAD": ""}

PRODUCT_CATALOG_SPECS: list[tuple[str, str, float, float]] = [
    ("Wireless Noise-Canceling Headphones", "Electronics", 249.00, 118.00),
    ("4K USB-C Monitor 27-Inch", "Electronics", 389.00, 215.00),
    ("Mechanical Tactile Keyboard", "Electronics", 139.00, 58.00),
    ("Portable NVMe SSD 2TB", "Electronics", 179.00, 96.00),
    ("Smart Wi-Fi Mesh Router", "Electronics", 219.00, 112.00),
    ("USB-C Docking Station Pro", "Electronics", 159.00, 72.00),
    ("Bluetooth Travel Speaker", "Electronics", 79.00, 34.00),
    ("1080p Studio Webcam", "Electronics", 99.00, 41.00),
    ("Precision Espresso Machine", "Home & Kitchen", 329.00, 168.00),
    ("Cast Iron Dutch Oven 6Qt", "Home & Kitchen", 119.00, 48.00),
    ("Electric Gooseneck Kettle", "Home & Kitchen", 69.00, 29.00),
    ("HEPA Air Purifier Compact", "Home & Kitchen", 189.00, 88.00),
    ("Chef Knife Set 5-Piece", "Home & Kitchen", 149.00, 62.00),
    ("Insulated French Press", "Home & Kitchen", 49.00, 18.00),
    ("Digital Air Fryer 5Qt", "Home & Kitchen", 129.00, 61.00),
    ("Bamboo Cutting Board Trio", "Home & Kitchen", 42.00, 15.00),
    ("Merino Wool Crewneck Sweater", "Apparel", 115.00, 44.00),
    ("Waterproof Shell Jacket", "Apparel", 195.00, 82.00),
    ("Everyday Stretch Chino Pant", "Apparel", 78.00, 27.00),
    ("Organic Cotton Oxford Shirt", "Apparel", 68.00, 24.00),
    ("Lightweight Running Hoodie", "Apparel", 84.00, 31.00),
    ("Thermal Fleece Vest", "Apparel", 92.00, 36.00),
    ("Canvas Commuter Tote", "Apparel", 54.00, 19.00),
    ("Packable Down Puffer", "Apparel", 165.00, 74.00),
    ("Carbon Trekking Poles Pair", "Sports & Outdoors", 89.00, 35.00),
    ("Insulated Hydration Flask 32oz", "Sports & Outdoors", 38.00, 13.00),
    ("Ultralight Backpacking Tent 2P", "Sports & Outdoors", 289.00, 142.00),
    ("High-Grip Cork Yoga Mat", "Sports & Outdoors", 74.00, 28.00),
    ("Adjustable Kettlebell 20kg", "Sports & Outdoors", 145.00, 68.00),
    ("Polarized Trail Sunglasses", "Sports & Outdoors", 96.00, 32.00),
    ("Waterproof Dry Bag 25L", "Sports & Outdoors", 44.00, 16.00),
    ("GPS Cycling Computer", "Sports & Outdoors", 229.00, 115.00),
    ("Ergonomic Mesh Task Chair", "Office", 349.00, 165.00),
    ("Motorized Standing Desk Frame", "Office", 429.00, 224.00),
    ("LED Architect Desk Lamp", "Office", 64.00, 24.00),
    ("Acoustic Felt Desk Mat", "Office", 34.00, 11.00),
    ("Aluminum Laptop Riser Stand", "Office", 52.00, 19.00),
    ("Hardcover Dotted Notebook 3-Pack", "Office", 29.00, 9.00),
    ("Cable Management Under-Desk Tray", "Office", 46.00, 17.00),
    ("Dual Monitor Articulating Arm", "Office", 109.00, 45.00),
]

FIRST_NAMES = [
    "Aarav", "Maya", "Liam", "Sofia", "Noah", "Priya", "Lucas", "Hannah",
    "Mateo", "Chloe", "Ethan", "Zara", "Owen", "Elena", "Caleb", "Nadia",
    "Daniel", "Mei", "Victor", "Amara", "Julian", "Claire", "Rohan", "Tessa",
]

LAST_NAMES = [
    "Patel", "Chen", "Miller", "Garcia", "Kim", "Okafor", "Lindqvist", "Rossi",
    "Alvarez", "Bennett", "Singh", "Kowalski", "Nakamura", "Brooks", "Silva",
    "Hoffman", "Morgan", "Cho", "Fischer", "Reyes", "Walsh", "Das",
]


def format_mixed_date(d: dt.date, rng: random.Random, dirty_prob: float = 0.35) -> tuple[str, bool]:
    """Emit ISO date most of the time, or legacy MM/DD/YYYY / DD-Mon-YY strings."""
    if rng.random() >= dirty_prob:
        return d.strftime("%Y-%m-%d"), False
    style = rng.choice(["us_slash", "dd_mon_yy"])
    if style == "us_slash":
        return d.strftime("%m/%d/%Y"), True
    return d.strftime("%d-%b-%y"), True


def generate_dataset(output_dir: Path, manifest_out: Path | None = None) -> dict[str, Any]:
    rng = random.Random(SEED)
    output_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # 1. Generate products.json (40 unique + 2 duplicates = 42 raw)
    # ------------------------------------------------------------------
    canonical_products: list[dict[str, Any]] = []
    raw_products: list[dict[str, Any]] = []
    imputed_cost_indices = {3, 11, 19, 27, 35}
    price_string_indices = {1, 8, 17, 26, 33}
    dirty_cat_indices = {0, 4, 9, 13, 16, 21, 24, 29, 32, 37}

    for idx, (name, category, price, cost) in enumerate(PRODUCT_CATALOG_SPECS, start=1):
        pid = f"PRD-{idx:03d}"
        effective_cost = round(price * 0.55, 2) if (idx - 1) in imputed_cost_indices else cost
        canonical_products.append(
            {
                "product_id": pid,
                "name": name,
                "category": category,
                "unit_price_usd": price,
                "unit_cost_usd": effective_cost,
            }
        )
        raw_cat = (
            rng.choice(DIRTY_CATEGORY_VARIANTS[category])
            if (idx - 1) in dirty_cat_indices
            else category
        )
        raw_price: Any = f"${price:,.2f}" if (idx - 1) in price_string_indices else price
        raw_cost: Any = None if (idx - 1) in imputed_cost_indices else cost
        raw_products.append(
            {
                "product_id": pid,
                "name": name,
                "category": raw_cat,
                "unit_price_usd": raw_price,
                "unit_cost_usd": raw_cost,
            }
        )

    # Append 2 duplicate product entries to test deduplication
    raw_products.append(dict(raw_products[2]))
    raw_products.append(dict(raw_products[15]))

    with (output_dir / "products.json").open("w", encoding="utf-8") as fh:
        json.dump(raw_products, fh, indent=2)

    # ------------------------------------------------------------------
    # 2. Generate customers.csv (220 unique + 12 duplicates = 232 raw)
    # ------------------------------------------------------------------
    canonical_customers: list[dict[str, Any]] = []
    raw_customers: list[dict[str, str]] = []
    region_weights = [0.42, 0.28, 0.19, 0.11]
    segment_weights = [0.55, 0.30, 0.15]
    bad_email_indices = set(rng.sample(range(1, 221), 14))
    customer_date_norm_count = 0
    customer_region_norm_count = 0
    customer_segment_norm_count = 0

    for idx in range(1, 221):
        cid = f"CUST-{idx:04d}"
        first = rng.choice(FIRST_NAMES)
        last = rng.choice(LAST_NAMES)
        full_name = f"{first} {last}"
        region = rng.choices(CANONICAL_REGIONS, weights=region_weights, k=1)[0]
        segment = rng.choices(CANONICAL_SEGMENTS, weights=segment_weights, k=1)[0]
        signup = dt.date(2024, 1, 1) + dt.timedelta(days=rng.randint(0, 720))

        if idx in bad_email_indices:
            raw_email = rng.choice(["", "not-an-email", f"{first.lower()}@", "missing_at_sign.com"])
            clean_email = None
        else:
            clean_email = f"{first.lower()}.{last.lower()}{idx}@example.com"
            raw_email = f"  {clean_email.upper()} " if rng.random() < 0.25 else clean_email

        if rng.random() < 0.30:
            raw_region = rng.choice(DIRTY_REGION_VARIANTS[region])
            customer_region_norm_count += 1
        else:
            raw_region = region

        if rng.random() < 0.25:
            raw_segment = rng.choice(DIRTY_SEGMENT_VARIANTS[segment])
            customer_segment_norm_count += 1
        else:
            raw_segment = segment

        raw_signup, was_non_iso = format_mixed_date(signup, rng, dirty_prob=0.30)
        if was_non_iso:
            customer_date_norm_count += 1

        canonical_customers.append(
            {
                "customer_id": cid,
                "full_name": full_name,
                "email": clean_email,
                "region": region,
                "segment": segment,
                "signup_date": signup.strftime("%Y-%m-%d"),
            }
        )
        raw_customers.append(
            {
                "customer_id": cid,
                "full_name": full_name,
                "email": raw_email,
                "region": raw_region,
                "segment": raw_segment,
                "signup_date": raw_signup,
            }
        )

    # Inject 12 duplicate customers (slightly later signup dates or whitespace padding)
    dup_customer_sources = rng.sample(raw_customers, 12)
    for src in dup_customer_sources:
        dup_row = dict(src)
        dup_row["customer_id"] = f" {src['customer_id']} "
        dup_row["signup_date"] = "2026-01-15"
        raw_customers.append(dup_row)

    rng.shuffle(raw_customers)
    with (output_dir / "customers.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=["customer_id", "full_name", "email", "region", "segment", "signup_date"],
        )
        writer.writeheader()
        writer.writerows(raw_customers)

    # ------------------------------------------------------------------
    # 3. Generate orders.csv (1,200 cleanable + 28 dups + 74 quarantined = 1,302 raw)
    # ------------------------------------------------------------------
    raw_orders: list[dict[str, Any]] = []
    channels = ["web", "mobile", "marketplace"]
    channel_weights = [0.52, 0.31, 0.17]

    # Monthly volume weights create a realistic Q4 ramp for the Executive dashboard
    month_weights = [0.68, 0.72, 0.80, 0.85, 0.90, 0.95, 0.92, 0.98, 1.05, 1.15, 1.45, 1.55]
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 15]

    order_date_norm_count = 0
    fx_conversion_count = 0
    return_norm_count = 0
    clean_returned_count = 0

    for i in range(1, 1201):
        oid = f"ORD-{i:05d}"
        month = rng.choices(range(1, 13), weights=month_weights, k=1)[0]
        day = rng.randint(1, month_days[month - 1])
        order_date = dt.date(2026, month, day)
        raw_date, was_non_iso = format_mixed_date(order_date, rng, dirty_prob=0.28)
        if was_non_iso:
            order_date_norm_count += 1

        cust = rng.choice(canonical_customers)
        prod = rng.choice(canonical_products)
        qty = rng.choices([1, 2, 3, 4, 5], weights=[0.50, 0.26, 0.13, 0.07, 0.04], k=1)[0]
        discount = rng.choices([0, 5, 10, 15, 20, 25], weights=[0.48, 0.14, 0.16, 0.11, 0.07, 0.04], k=1)[0]

        # Higher return rate on Apparel & Electronics gives Operations dashboard clear signal
        base_return_prob = 0.11 if prod["category"] == "Apparel" else (0.08 if prod["category"] == "Electronics" else 0.045)
        roll = rng.random()
        if roll < base_return_prob:
            raw_status = rng.choice(["returned", "Returned", "REFUNDED", " returned "])
            clean_returned_count += 1
            if rng.random() < 0.75:
                raw_qty = -qty
                return_norm_count += 1
            else:
                raw_qty = qty
        elif roll < base_return_prob + 0.05:
            raw_status = rng.choice(["pending", "PENDING"])
            raw_qty = qty
        else:
            raw_status = rng.choice(["completed", "Completed", "COMPLETED"])
            raw_qty = qty

        # Choose currency biased by customer region
        if cust["region"] == "EMEA" and rng.random() < 0.65:
            currency = rng.choice(["EUR", "GBP"])
        elif cust["region"] == "North America" and rng.random() < 0.18:
            currency = "CAD"
        else:
            currency = "USD"

        local_price = round(prod["unit_price_usd"] / FX_RATES[currency], 2)
        if currency != "USD":
            fx_conversion_count += 1

        # Format price strings with realistic legacy messiness
        sym = CURRENCY_SYMBOLS[currency]
        price_style = rng.random()
        if sym and price_style < 0.35:
            raw_price = f"{sym}{local_price:,.2f}"
            raw_currency = "" if rng.random() < 0.35 else currency.lower()
        elif price_style < 0.55:
            raw_price = f"{local_price:,.2f}"
            raw_currency = f" {currency} "
        else:
            raw_price = f"{local_price:.2f}"
            raw_currency = currency

        channel = rng.choices(channels, weights=channel_weights, k=1)[0]
        raw_channel = channel.upper() if rng.random() < 0.20 else channel

        raw_orders.append(
            {
                "order_id": oid,
                "order_date": raw_date,
                "customer_id": cust["customer_id"],
                "product_id": prod["product_id"],
                "quantity": str(raw_qty),
                "unit_price_raw": raw_price,
                "currency": raw_currency,
                "discount_pct": str(discount),
                "status": raw_status,
                "channel": raw_channel,
            }
        )

    # Helper to construct a baseline-valid order row before injecting one exact quarantine fault
    next_id = 1201

    def make_valid_base_order() -> dict[str, Any]:
        nonlocal next_id
        oid = f"ORD-{next_id:05d}"
        next_id += 1
        cust = rng.choice(canonical_customers)
        prod = rng.choice(canonical_products)
        return {
            "order_id": oid,
            "order_date": "2026-06-15",
            "customer_id": cust["customer_id"],
            "product_id": prod["product_id"],
            "quantity": "2",
            "unit_price_raw": f"{prod['unit_price_usd']:.2f}",
            "currency": "USD",
            "discount_pct": "10",
            "status": "completed",
            "channel": "web",
        }

    # Quarantine Rule 1: invalid_order_date (16 rows)
    bad_dates = ["2026-02-30", "TBD", "2099-05-01", "1999-12-31", "", "not-a-date", "2027-01-10", "2025-11-30"]
    for i in range(16):
        row = make_valid_base_order()
        row["order_date"] = bad_dates[i % len(bad_dates)]
        raw_orders.append(row)

    # Quarantine Rule 2: invalid_unit_price (14 rows)
    bad_prices = [
        ("N/A", "USD"),
        ("", "USD"),
        ("-45.00", "USD"),
        ("0.00", "USD"),
        ("120.00", "JPY"),
        ("free", "USD"),
        ("-$19.99", "USD"),
    ]
    for i in range(14):
        row = make_valid_base_order()
        p_val, c_val = bad_prices[i % len(bad_prices)]
        row["unit_price_raw"] = p_val
        row["currency"] = c_val
        raw_orders.append(row)

    # Quarantine Rule 3: orphan_foreign_key (18 rows: 10 bad customer_id, 8 bad product_id)
    for i in range(10):
        row = make_valid_base_order()
        row["customer_id"] = f"CUST-99{i:02d}"
        raw_orders.append(row)
    for i in range(8):
        row = make_valid_base_order()
        row["product_id"] = f"PRD-99{i}"
        raw_orders.append(row)

    # Quarantine Rule 4: invalid_discount_or_quantity (15 rows)
    bad_disc_qty = [
        ("0", "10"),
        ("", "5"),
        ("2", "75"),
        ("1", "120"),
        ("3", "-15"),
    ]
    for i in range(15):
        row = make_valid_base_order()
        q_val, d_val = bad_disc_qty[i % len(bad_disc_qty)]
        row["quantity"] = q_val
        row["discount_pct"] = d_val
        raw_orders.append(row)

    # Quarantine Rule 5: negative_quantity_non_return (11 rows)
    for i in range(11):
        row = make_valid_base_order()
        row["quantity"] = str(-rng.randint(1, 4))
        row["status"] = "completed" if i % 2 == 0 else "pending"
        raw_orders.append(row)

    # Exact duplicate orders (28 rows sampled from the first 1,200 cleanable orders)
    dup_order_sources = rng.sample(raw_orders[:1200], 28)
    for src in dup_order_sources:
        raw_orders.append(dict(src))

    rng.shuffle(raw_orders)
    with (output_dir / "orders.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(
            fh,
            fieldnames=[
                "order_id",
                "order_date",
                "customer_id",
                "product_id",
                "quantity",
                "unit_price_raw",
                "currency",
                "discount_pct",
                "status",
                "channel",
            ],
        )
        writer.writeheader()
        writer.writerows(raw_orders)

    manifest = {
        "seed": SEED,
        "products": {
            "raw_count": len(raw_products),
            "duplicates_removed": 2,
            "clean_count": 40,
            "imputed_product_costs": len(imputed_cost_indices),
            "dirty_categories": len(dirty_cat_indices),
            "string_prices": len(price_string_indices),
        },
        "customers": {
            "raw_count": len(raw_customers),
            "duplicates_removed": 12,
            "clean_count": 220,
            "nulled_invalid_emails": len(bad_email_indices),
            "normalized_regions": customer_region_norm_count,
            "normalized_segments": customer_segment_norm_count,
            "normalized_signup_dates": customer_date_norm_count,
        },
        "orders": {
            "raw_count": len(raw_orders),
            "duplicates_removed": 28,
            "quarantined_count": 74,
            "clean_count": 1200,
            "returned_count": clean_returned_count,
            "normalized_dates": order_date_norm_count,
            "fx_conversions": fx_conversion_count,
            "return_qty_normalizations": return_norm_count,
            "quarantine_by_reason": {
                "invalid_order_date": 16,
                "invalid_unit_price": 14,
                "orphan_foreign_key": 18,
                "invalid_discount_or_quantity": 15,
                "negative_quantity_non_return": 11,
            },
        },
    }

    if manifest_out is not None:
        manifest_out.parent.mkdir(parents=True, exist_ok=True)
        with manifest_out.open("w", encoding="utf-8") as fh:
            json.dump(manifest, fh, indent=2)

    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate dirty synthetic e-commerce raw data.")
    parser.add_argument("--output-dir", type=Path, required=True, help="Directory to write raw data files.")
    parser.add_argument("--manifest-out", type=Path, default=None, help="Optional path for expected counts manifest.")
    args = parser.parse_args()
    manifest = generate_dataset(args.output_dir, args.manifest_out)
    print(
        f"Generated raw data in {args.output_dir}: "
        f"{manifest['orders']['raw_count']} orders, "
        f"{manifest['customers']['raw_count']} customers, "
        f"{manifest['products']['raw_count']} products."
    )


if __name__ == "__main__":
    main()
