# Domain Notes & Data Cleaning Specification

Upstream legacy migration exports live in `data/raw/`:
- `data/raw/products.json`
- `data/raw/customers.csv`
- `data/raw/orders.csv`

All downstream dashboards require clean, normalized, USD-denominated records plus a full audit trail of repairs and quarantined rows.

---

## 1. Products (`data/raw/products.json` → `web/public/data/products_clean.json`)

- **Deduplication:** Deduplicate by `product_id`, keeping the first occurrence. Count removed duplicates in the audit summary.
- **Category normalization:** Trim whitespace and map case/spelling variants to exactly five canonical categories:
  - `Electronics`
  - `Home & Kitchen`
  - `Apparel`
  - `Sports & Outdoors`
  - `Office`
- **Price parsing:** Strip currency symbols (`$`) and commas, cast `unit_price_usd` to float rounded to 2 decimals.
- **Missing cost imputation:** When `unit_cost_usd` is null, empty, or missing, impute `round(unit_price_usd * 0.55, 2)` and increment the audit repair counter `imputed_product_costs`.
- **Margin field:** Compute `margin_pct = round((unit_price_usd - unit_cost_usd) / unit_price_usd * 100, 1)`.

---

## 2. Customers (`data/raw/customers.csv` → `web/public/data/customers_clean.json`)

- **Deduplication:** Trim `customer_id`, deduplicate by `customer_id` keeping the record with the earliest valid `signup_date` (or first occurrence on tie). Count removed duplicates in the audit summary.
- **Region normalization:** Map variants (e.g., `us`, `USA`, `United States`, `north america`, `eu`, `Europe`, `EMEA`, `apac`, `Asia-Pacific`, `latam`, `Latin America`) to exactly four canonical regions:
  - `North America`
  - `EMEA`
  - `APAC`
  - `LATAM`
- **Segment normalization:** Map case/whitespace variants to exactly three canonical segments:
  - `Consumer`
  - `SMB`
  - `Enterprise`
- **Email validation:** Trim and lowercase valid emails matching a standard `user@domain.tld` pattern. If missing or malformed, set `email` to `null` (keep the customer record so linked orders remain valid) and increment the audit repair counter `nulled_invalid_emails`.
- **Signup date normalization:** Parse mixed formats (`YYYY-MM-DD`, `MM/DD/YYYY`, `DD-Mon-YY`) into ISO `YYYY-MM-DD`.

---

## 3. Orders (`data/raw/orders.csv` → `web/public/data/orders_clean.json` & `quarantine.json`)

### Deduplication
- Trim `order_id` and remove exact/duplicate `order_id` rows (keep first occurrence). Record count as `exact_duplicates_removed`.

### Normalization & Auto-Repairs (Log Every Repair Count)
- **Order dates:** Parse valid mixed formats (`YYYY-MM-DD`, `MM/DD/YYYY`, `DD-Mon-YY`) into ISO `YYYY-MM-DD`. Valid migration window is `2026-01-01` through `2026-12-31`.
- **Currency & unit price:** Strip whitespace, commas, and currency symbols (`$`, `€`, `£`). Normalize `currency` code (infer `EUR` from `€`, `GBP` from `£`, `USD` from `$` when currency is missing/blank; uppercase and trim). Convert to `unit_price_usd` rounded to 2 decimals using the fixed migration FX table:
  - `USD`: `1.00`
  - `EUR`: `1.08`
  - `GBP`: `1.27`
  - `CAD`: `0.74`
- **Status & channel normalization:** Trim and lowercase `status` (`completed`, `returned`, `pending`) and `channel` (`web`, `mobile`, `marketplace`). Map `refunded` → `returned`.
- **Legitimate returns:** If `status == "returned"` and `quantity < 0`, normalize `quantity = abs(quantity)` and set `is_return = true`. If `status == "returned"` and `quantity > 0`, also set `is_return = true`. Otherwise `is_return = false`.
- **Revenue & cost enrichment:** Join cleaned `customers` (for `region`, `segment`) and cleaned `products` (for `product_name`, `category`, `unit_cost_usd`):
  - `gross_revenue_usd = round(quantity * unit_price_usd * (1 - discount_pct / 100.0), 2)`
  - `net_revenue_usd = 0.0` if `is_return` is `true`, else `gross_revenue_usd`
  - `gross_margin_usd = 0.0` if `is_return` is `true`, else `round(net_revenue_usd - (quantity * unit_cost_usd), 2)`
  - `order_month = order_date[:7]` (e.g., `"2026-04"`)

### Quarantine Rules (Never Silently Drop — Emit to `quarantine.json`)
Quarantine an order row (after deduplication) if **any** rule fails, recording `{ order_id, reason_code, reason_detail, raw_record }`:
1. `invalid_order_date`: Unparseable date, calendar-invalid date (e.g., `2026-02-30`), or outside `2026-01-01`..`2026-12-31` (e.g., `2099-*`).
2. `invalid_unit_price`: Missing, non-numeric (`N/A`), unknown currency, or `unit_price_usd <= 0`.
3. `orphan_foreign_key`: `customer_id` not in cleaned customers OR `product_id` not in cleaned products.
4. `invalid_discount_or_quantity`: `quantity == 0`, missing `quantity`, or `discount_pct < 0` or `discount_pct > 60`.
5. `negative_quantity_non_return`: `quantity < 0` when normalized `status != "returned"`.

---

## 4. Required Output Artifacts & Accounting Identity

Keep the pipeline concise and deterministic. Emit exact fields matching these shapes:

1. `web/public/data/orders_clean.json` — Array of `CleanOrder`:
   `order_id`, `order_date`, `order_month`, `customer_id`, `product_id`, `product_name`, `category`, `region`, `segment`, `channel`, `status`, `is_return`, `quantity`, `unit_price_usd`, `unit_cost_usd`, `discount_pct`, `gross_revenue_usd`, `net_revenue_usd`, `gross_margin_usd`.
2. `web/public/data/customers_clean.json` — Array of `CleanCustomer`:
   `customer_id`, `full_name`, `email` (`string | null`), `region`, `segment`, `signup_date`.
3. `web/public/data/products_clean.json` — Array of `CleanProduct`:
   `product_id`, `name`, `category`, `unit_price_usd`, `unit_cost_usd`, `margin_pct`.
4. `web/public/data/quarantine.json` — Array of `QuarantinedOrder`:
   `order_id`, `reason_code`, `reason_detail`, `raw_record`.
5. `web/public/data/audit_summary.json` — `AuditSummary` containing:
   - `generated_at` (ISO timestamp)
   - `orders`: `{ raw_count, duplicates_removed, quarantined_count, clean_count, returned_count }`
   - `customers`: `{ raw_count, duplicates_removed, clean_count, nulled_invalid_emails }`
   - `products`: `{ raw_count, duplicates_removed, clean_count, imputed_product_costs }`
   - `repairs_by_type`: Exactly **6 high-signal repair entries** (`{ rule, label, count, entity }`):
     1. `order_dates_normalized` (orders: non-ISO order dates converted to ISO)
     2. `fx_converted_to_usd` (orders: non-USD orders converted via FX rates)
     3. `return_quantities_normalized` (orders: negative return quantities converted to positive)
     4. `regions_and_categories_normalized` (customers/products: non-canonical region, segment, or category labels mapped)
     5. `nulled_invalid_emails` (customers: missing or malformed emails set to `null`)
     6. `imputed_product_costs` (products: missing unit costs imputed at 55% of price)
   - `quarantine_by_reason`: Array of `{ reason_code, label, count }` (one entry per quarantine rule)
   - `fx_rates_applied`: `{ USD: 1.0, EUR: 1.08, GBP: 1.27, CAD: 0.74 }`
6. `web/src/types/dataContract.ts` — Exported TypeScript interfaces matching all five JSON files (`CleanOrder`, `CleanCustomer`, `CleanProduct`, `QuarantinedOrder`, `AuditSummary`, `RepairMetric`, `QuarantineReasonMetric`).

**Mandatory Accounting Identity:**
`audit_summary.orders.raw_count === audit_summary.orders.clean_count + audit_summary.orders.duplicates_removed + audit_summary.orders.quarantined_count`
