# Shared Frontend UI/UX Specification

All three dashboards (`feat/ui-quality`, `feat/ui-executive`, `feat/ui-operations`) belong to one cohesive product suite (**Northstar Commerce Analytics**). Follow this specification so every dashboard looks consistent side-by-side.

---

## 1. Visual Design System (Non-Negotiable)

- **Canvas & Surfaces:** Use the light neutral slate canvas (`bg-slate-50`), crisp white cards (`bg-white border border-slate-200 rounded-xl shadow-xs`), and dark slate primary text (`text-slate-900`) with muted labels (`text-slate-500`). Never switch to a dark theme or invent neon gradients.
- **Typography:** Clean sans-serif (`Inter` / system UI), `tabular-nums` on every KPI number, table figure, and currency value.
- **Semantic Palette (import from `src/styles/tokens.ts`):**
  - Primary Brand / Revenue: `CHART_COLORS.primary` (`#2563eb`, Indigo/Blue-600)
  - Positive / Clean / Pass: `CHART_COLORS.success` (`#059669`, Emerald-600)
  - Warning / Auto-Repaired: `CHART_COLORS.warning` (`#d97706`, Amber-600)
  - Danger / Quarantined / Returns: `CHART_COLORS.danger` (`#dc2626`, Rose/Red-600)
  - Categorical Series: `SERIES_PALETTE` (5 harmonious colors defined in `src/styles/tokens.ts`)
- **Formatting Helpers:** Always use `formatCurrency`, `formatNumber`, `formatPercent`, and `formatCompactCurrency` from `src/lib/format.ts`.

---

## 2. Reusable Primitives (Always Use Instead of Rebuilding)

Import pre-built components from `src/components/ui/`:
- `DashboardShell`: Top navigation bar with brand mark, dashboard title, subtitle, branch badge, status pill, and max-w-7xl responsive main container.
- `KpiCard`: Standardized metric card with label, tabular value, optional sublabel/delta, icon, and semantic accent tone (`neutral` | `primary` | `success` | `warning` | `danger`).
- `ChartCard`: Card wrapper with title, subtitle, optional top-right control slot, and fixed-height responsive chart container so Recharts never collapses to 0px height.
- `DataTable`: Clean, typed sortable/searchable table with compact row spacing, sticky header, and empty state.
- `Badge`: Semantic pill (`neutral` | `primary` | `success` | `warning` | `danger`).
- `FilterBar`: Horizontal filter strip with clean `<select>` / search inputs and a reset button.
- `LoadingState` / `ErrorState`: Standardized loading skeleton and error fallback.

---

## 3. Page Rhythm & Density Rules

1. **Header (`DashboardShell`):** Brand + exact dashboard title + concise 1-line subtitle + branch badge (`feat/ui-quality`, `feat/ui-executive`, `feat/ui-operations`).
2. **Filter Bar (when interactive filters apply):** Single horizontal strip immediately below header.
3. **KPI Strip:** Exactly **4 `KpiCard`s** in a `grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4` row.
4. **Primary Visualizations:** 2-column grid (`grid-cols-1 lg:grid-cols-2 gap-6`) of `ChartCard`s using Recharts (`ResponsiveContainer width="100%" height={300}`), crisp tooltips, clean axis formatters, and subtle gridlines (`stroke="#e2e8f0" strokeDasharray="3 3"`).
5. **Detail Section:** Full-width `ChartCard` or `DataTable` at the bottom for drill-down inspection.

---

## 4. Per-Dashboard Blueprint

### FE-1 (`feat/ui-quality`) — Data Quality & Cleansing Audit
- **Data loaded:** `audit_summary.json`, `quarantine.json`.
- **4 KPI Cards:** Raw Orders Ingested (`neutral`), Clean Orders Published (`success`, with % pass rate), Auto-Repairs Applied (`warning`), Quarantined Rows (`danger`, with % quarantined).
- **Row 1 Charts:**
  - *Left:* Horizontal Bar Chart — **Quarantined Orders by Reason Code** (using `CHART_COLORS.danger`).
  - *Right:* Horizontal Bar Chart — **Auto-Repairs & Normalizations Applied** (using `CHART_COLORS.warning` / `primary`).
- **Row 2 Detail:**
  - Compact **Entity Pipeline Accounting Table** (Orders, Customers, Products: raw → deduped → quarantined → clean) plus an **FX Rates Applied** badge bar.
  - Interactive **Quarantine Log `DataTable`** with reason-code dropdown filter + text search showing `order_id`, `reason_code` badge, `reason_detail`, and key offending raw fields (`order_date`, `unit_price_raw`, `currency`, `customer_id`, `quantity`, `discount_pct`).

### FE-2 (`feat/ui-executive`) — Executive Revenue & Growth
- **Data loaded:** `orders_clean.json`, `audit_summary.json`.
- **FilterBar:** Region dropdown (`All Regions` + 4 regions), Channel dropdown (`All Channels` + 3 channels), Segment dropdown (`All Segments` + 3 segments), optional start/end month selector, plus Reset button. All KPIs and charts react live to filters.
- **4 KPI Cards:** Net Revenue USD (`primary`), Clean Orders (`neutral`), Average Order Value (`success`), Return Rate (`warning` or `danger`).
- **Row 1 Charts:**
  - *Left:* Area/Line Chart — **Monthly Net Revenue Trend (USD)** by `order_month`.
  - *Right:* Bar Chart — **Net Revenue by Category** (sorted descending).
- **Row 2 Charts:**
  - *Left:* Bar Chart — **Net Revenue by Region**.
  - *Right:* Donut/Pie Chart or Stacked Bar — **Orders & Revenue by Sales Channel**.

### FE-3 (`feat/ui-operations`) — Operations, Customer & Product Explorer
- **Data loaded:** `orders_clean.json`, `customers_clean.json`, `products_clean.json`.
- **FilterBar:** Category dropdown (`All Categories` + 5 categories), Segment dropdown (`All Segments` + 3 segments), Search box, Reset button.
- **4 KPI Cards:** Total Gross Margin USD (`success`), Average Product Margin % (`primary`), Active Customers (`neutral`), Returned Order Count (`danger`).
- **Row 1 Charts:**
  - *Left:* Composed/Grouped Bar Chart — **Category Revenue vs. Gross Margin (USD)**.
  - *Right:* Bar Chart — **Return Rate (%) by Product Category**.
- **Row 2 Detail:**
  - Tabbed or side-by-side **Top Products Table** (Product, Category, Units Sold, Net Revenue, Gross Margin, Margin %) and **Top Customers Table** (Customer, Region, Segment, Orders, Net Spend, Return Count) with search and sorting, plus a concise high-discount (`20%+` discount tier) and return-rate insight callout by category.
