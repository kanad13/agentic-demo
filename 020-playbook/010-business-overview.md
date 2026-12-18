# Enterprise Scenario: From Broken Migration Data to Trusted Decisions

Every enterprise runs into the same bottleneck after a system migration: raw business exports arrive full of silent errors—duplicate orders, mixed currencies, broken dates, missing product costs, and orphaned customer IDs—while leadership and operations teams need reliable answers right away.

In this live demo, engineers direct an agentic AI workflow to turn a messy e-commerce export (**Northstar Commerce**) into a verified dataset and three live interactive dashboards in under five minutes, with full auditability and zero silent data loss.

**Diagram: Engineer-directed automation turns a broken migration export into three audited dashboards.**

```mermaid
---
title: "From Corrupted Legacy Export to Trusted Business Decisions"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    RAW["Broken Migration Export<br/>━━━<br/>Orders, Customers, Products"]:::c5
    CLEAN["Automated Cleansing<br/>━━━<br/>Repairs and Quarantine Log"]:::c2
    TRUST["Verified Dataset<br/>━━━<br/>100 Percent Row Accounting"]:::c3
    VIEWS["3 Live Dashboards<br/>━━━<br/>Quality, Executive, Operations"]:::c1

    RAW -->|"applies business rules"| CLEAN
    CLEAN -->|"passes audit checks"| TRUST
    TRUST -->|"feeds in parallel"| VIEWS
```

## 1. Why One Dataset Needs Three Different Views

Enterprise teams rarely share one generic dashboard because different roles make different decisions from the same underlying business data. Packing every metric onto one screen hides critical signals; splitting the data into three purpose-built views gives each stakeholder immediate clarity:

- **Data & Compliance Lead — Data Quality Audit:** Confirms whether leadership can trust the migration by inspecting total rows ingested, automatic fixes applied, and every rejected record with its exact reason.
- **Executive Leadership — Revenue & Growth:** Tracks net revenue, order volume, average order value, and return rate across regions, sales channels, and customer segments with instant live filtering.
- **Operations & Merchandising — Operations Explorer:** Pinpoints which product categories deliver strong margins, where return rates or heavy discounting erode profit, and which products and customers drive the business.

**Diagram: One verified commerce dataset powers three stakeholder dashboards with zero metric drift.**

```mermaid
---
title: "Three Role-Specific Views Built on One Trusted Dataset"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    DATA["Verified Commerce Dataset<br/>━━━<br/>Single Source of Truth"]:::c3
    DQ["Data Quality Audit<br/>━━━<br/>Trust and Quarantined Rows"]:::c4
    EXEC["Executive Revenue<br/>━━━<br/>Growth, Mix, Return Rate"]:::c1
    OPS["Operations Explorer<br/>━━━<br/>Margins, Products, Customers"]:::c2

    DATA -->|"Data Steward"| DQ
    DATA -->|"Leadership"| EXEC
    DATA -->|"Operations Team"| OPS
```

## 2. Traditional Delivery vs. Engineer-Led Agentic Delivery

Traditionally, turning a corrupted legacy export into stakeholder-ready views takes days of sequential handoffs: data engineers profile and scrub spreadsheets, pass files downstream, and frontend engineers build views one by one—often discovering mismatched totals late in the cycle.

With engineer-led agentic delivery, **engineers remain the architects and decision-makers**. They define the business rules, currency rates, design standards, and quality checks upfront. Specialized AI assistants then execute the repeatable data cleansing and build all three dashboards in parallel, handing back verified, review-ready work in minutes instead of days.

**Diagram: Engineer-led agentic delivery replaces multi-day sequential handoffs with parallel verified execution.**

```mermaid
---
title: "Traditional Sequential Handoffs vs. Engineer-Led Agentic Delivery"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    REQ["Enterprise Data Request<br/>━━━<br/>Clean Data and 3 Views"]:::c1
    TRAD["Traditional Workflow<br/>━━━<br/>Manual Sequential Handoffs"]:::c4
    SLOW["Multi-Day Wait<br/>━━━<br/>Late Metric Mismatches"]:::c5
    AGENT["Engineer-Led Agentic Flow<br/>━━━<br/>Defined Rules and Parallel AI"]:::c2
    FAST["Ready in Minutes<br/>━━━<br/>Verified for Human Review"]:::c3

    REQ -->|"manual process"| TRAD
    TRAD -->|"team bottlenecks"| SLOW
    REQ -->|"engineer-directed"| AGENT
    AGENT -->|"automated checks"| FAST
```

## 3. How Engineers Stay in Control: Trust, Auditability, and Governance

Business leaders rightly ask how to trust AI-built analytics when accuracy matters. Four built-in safeguards ensure transparency and human accountability at every step:

1. **Original files remain untouched:** Source migration exports are never modified or overwritten.
2. **Zero silent data loss:** Defective orders never vanish quietly; every rejected record lands in a searchable quarantine log displaying the original bad values and the exact rule violated.
3. **End-to-end reconciliation:** Automated checks verify that every single raw order is accounted for (`raw = clean + duplicates + quarantined`), and all three dashboards read one shared verified dataset so executive revenue and operational margin reconcile to the penny.
4. **Human review before release:** Each deliverable lands in an isolated, reviewable workspace so engineers inspect and approve every line before anything reaches production.

**Diagram: Four governance safeguards keep human engineers accountable from raw data to release.**

```mermaid
---
title: "Built-In Governance and Human Accountability Safeguards"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    IMM["Untouched Source Data<br/>━━━<br/>Read-Only Raw Exports"]:::c1
    QUAR["Quarantine Audit Log<br/>━━━<br/>Zero Silent Row Drops"]:::c4
    RECON["Full Reconciliation<br/>━━━<br/>Reconciled Across All Views"]:::c3
    HUMAN["Human Engineer Review<br/>━━━<br/>Inspect and Approve Work"]:::c2
    PROD["Production Release<br/>━━━<br/>Audited Business Analytics"]:::c3

    IMM -->|"preserves evidence"| HUMAN
    QUAR -->|"explains rejections"| HUMAN
    RECON -->|"proves accuracy"| HUMAN
    HUMAN -->|"explicit sign-off"| PROD
```

## 4. What You Will See Live Today

During this five-minute live session, we kick off the request in real time and walk through the live outcomes together:

1. **Inspect the messy source export** to see the real data defects before automation begins.
2. **Watch automated cleansing and audit checks** repair valid records and quarantine bad ones with full accounting.
3. **Explore all three live dashboards side-by-side**—filtering quarantined errors, slicing executive revenue by region, and drilling into category margins and top customers.
4. **Go under the hood for engineering teams** in [020-technical-architecture.md](020-technical-architecture.md) to see how specialized AI subagents, isolated workspaces, and automated build gates make this repeatable.

**Diagram: The five-minute live session moves from raw export inspection to three interactive dashboards.**

```mermaid
---
title: "Five-Minute Live Demo Journey"
---
flowchart LR
    classDef default fill:#64748B1F,stroke:#64748B,stroke-width:1.5px;
    classDef c1 fill:#2563EB24,stroke:#3B82F6,stroke-width:2px;
    classDef c2 fill:#7C3AED24,stroke:#8B5CF6,stroke-width:1.5px;
    classDef c3 fill:#05966924,stroke:#10B981,stroke-width:1.5px;
    classDef c4 fill:#D9770624,stroke:#F59E0B,stroke-width:1.5px;
    classDef c5 fill:#DC262624,stroke:#EF4444,stroke-width:2px;

    S1["1 - Inspect Raw Data<br/>━━━<br/>See Real Migration Defects"]:::c5
    S2["2 - Automated Cleansing<br/>━━━<br/>Clean, Test, Quarantine"]:::c2
    S3["3 - Parallel App Builds<br/>━━━<br/>Three Stakeholder Views"]:::c4
    S4["4 - Live Walkthrough<br/>━━━<br/>Filter and Verify Live"]:::c3

    S1 -->|"kick off live"| S2
    S2 -->|"publishes data"| S3
    S3 -->|"opens in browser"| S4
```
