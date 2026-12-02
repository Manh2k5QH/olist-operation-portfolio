# Olist Operations Diagnostic

## 1. Business question

**Where should marketplace operations test delivery exception management to reduce missed delivery promises and improve customer experience?**

This BA/DA case study supports logistics, customer experience and seller-management decisions using Olist orders placed between **4 September 2016 and 17 October 2018**.

**Tools:** SQL · Python · Power BI

[Download Power BI report](https://github.com/Manh2k5QH/olist-operation-portfolio/raw/refs/heads/main/project.pbix) · [Executive memo](docs/12_executive_memo.pdf) · [DAX measures](dax/measures.md)

## 2. Data sources

The [Olist Brazilian E-Commerce Public Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) contains **9 supplied CSV files and 1,550,922 source rows**, including **99,441 orders** and **112,650 item rows**. Each source has a different observation unit; rows cannot be treated as interchangeable transactions.

The publisher lists **CC BY-NC-SA 4.0**. See [attribution and transformations](DATA_ATTRIBUTION.md). Raw CSVs are excluded from this repository.

<details>
<summary>Source tables and row counts</summary>

| Source | Rows | Observation unit |
|---|---:|---|
| Orders | 99,441 | Order |
| Customers | 99,441 | Order-linked customer record |
| Order items | 112,650 | Item within an order |
| Payments | 103,886 | Payment sequence |
| Reviews | 99,224 | Review submission |
| Products | 32,951 | Product |
| Sellers | 3,095 | Seller |
| Geolocation | 1,000,163 | Geolocation observation |
| Category translation | 71 | Category translation |

The snapshot includes sparse edge months. The [data dictionary](docs/05_data_dictionary.md) and [source manifest](evidence/reproducibility_manifest.json) describe the analyzed copy.

</details>

## 3. Preparation and analytical choices

- **Define delivery promises by calendar date.** Same-date delivery counts as on time. The eligible population is **96,470 delivered orders with both dates**; 8 delivered orders with incomplete dates are excluded.
- **Prevent duplicated outcomes and amounts.** Aggregate reviews and item financials by order before joining. Count seller–order pairs once and identify people with `customer_unique_id`.
- **Keep financial populations explicit.** Item GMV includes all item statuses. Delivery metrics use the eligible delivery population. Freight share is the ratio of total freight to total item price plus freight.

[Data lineage](images/diagram-data-lineage.png) · [KPI definitions](docs/04_kpi_tree.md) · [SQL](sql/)

## 4. Key findings

1. **Late delivery is associated with lower review scores.** **6,534 of 96,470** eligible orders were late (**6.77%**). Reviewed late orders averaged **2.27/5**, versus **4.29/5** for on-time orders—a **2.02-point gap** supporting further investigation.
2. **Rate and volume suggest different geographic priorities.** SP recorded **1,820 late orders at 4.49%**; RJ recorded **1,495 at 12.11%**. A pilot should consider both operational scale and delivery risk.
3. **Recorded payments need reconciliation.** Payments exceed item price plus customer freight by **R$165,318.88**. Of this net difference, **R$162,591.95** relates to 775 payment-bearing orders without item rows. This identifies a source-control investigation, not fees or profit.
4. **Higher GMV does not mean higher value per order.** Comparing January–June 2018 with the same months in 2017, item GMV increased **176.13%** while item-order AOV fell **2.93%**. See the [actual commercial performance brief](docs/17_commercial_performance.md) for populations, controls and limitations.

![Comparable H1 commercial actuals](images/chart-commercial-h1.png)

The comparison uses observed purchase-date actuals; it is not an actual-versus-budget or profit analysis. The [commercial controls SQL](sql/analysis/07_actual_commercial_controls.sql) and [independent CSV/decimal checks](scripts/check_commercial_evidence.py) reproduce the amounts.

## Dashboard

![Marketplace overview](images/dashboard-overview.png)

*Actual Power BI Desktop previews captured on 27–28 November. Customer and Delivery previews were recaptured during the latest review. Some chart and table viewports scroll; open the PBIX to inspect the remaining periods and rows.*

<details>
<summary>View the other four report pages</summary>

### Sales and orders

![Sales and orders](images/dashboard-sales.png)

*Category contribution, monthly item GMV and customer freight charges.*

### Customer insights

![Customer insights](images/dashboard-customers.png)

*Distinct customers, geographic reach and repeat activity within the selected window.*

### Delivery performance

![Delivery performance](images/dashboard-delivery.png)

*Destination risk, monthly late rates, guarded MoM comparison and seller exposure.*

### Customer reviews

![Customer reviews](images/dashboard-reviews.png)

*Order-weighted review scores, review coverage and the late/on-time comparison.*

</details>

## 5. Recommendation

**Assess SP and RJ for a controlled delivery-exception pilot**, provided current-status events, assigned owners and handling capacity are available.

The proposed workflow flags unconfirmed deliveries **3 calendar days before ETA**, subject to operational validation. Compare late delivery outcomes alongside cancellations, review coverage, workload and handling cost before deciding whether to expand. See the [proposed pilot and workflow](docs/11_to_be_process.md).

## 6. Known limitations

- **Historical, final-status data:** live intervention requires current events and operational validation of the calendar-date promise assumption.
- **Association rather than causation:** the review gap does not establish intervention effects or responsibility for a seller or carrier.
- **Incomplete economics:** GMV, payments and customer freight charges do not establish profit, actual delivery cost or pilot savings.
- **Unequal coverage:** sparse months, small samples, missing reviews and different customer observation windows affect comparisons. Stakeholder roles and approvals are portfolio simulations.
- **Financial-planning scope:** no source budget, operating-cost ledger, recognized platform revenue or settlement calendar is supplied. This case demonstrates actual reporting and controls; it does not demonstrate P&L, budget variance, forecasting, ROI or SaaS unit economics.

## Project deliverables

- [Problem statement](docs/01_problem_statement.md) and [executive memo](docs/12_executive_memo.pdf).
- [Business requirements](docs/07_BRD.md), [user stories](docs/08_user_stories.md) and [traceability matrix](docs/10_RTM.md).
- [AS-IS process](docs/03_as_is_process.md), [TO-BE process](docs/11_to_be_process.md) and editable [draw.io diagrams](docs/diagrams/).
- [27 DAX measures](dax/measures.md), [SQL analysis](sql/analysis/) and [aggregate evidence](evidence/).
- [Actual commercial performance and payment reconciliation](docs/17_commercial_performance.md), with comparable-period commentary and source-control actions.
- [Decision and acceptance pack](docs/19_decision_and_acceptance.md): assessed alternatives, proposed decisions, nonfunctional requirements and launch gates.

## Validation

**33 SQL queries, raw-CSV monetary controls and BA consistency checks passed in the 2 December review.** All nine source hashes match the prior snapshot. The current PBIX's 27 measures and headline amounts were read back independently. The **26 native SQL–DAX engine comparisons and relocated Desktop refresh were executed on 27 November**; they were not rerun in December. See [executed UAT](docs/14_dashboard_uat.md), [dated verification](evidence/acceptance/review-2026-12-02.json) and the [analytical review](docs/18_analytical_review.md). [Operational readiness](docs/16_operational_handoff.md) remains separate.

## How to view and run

Download [project.pbix](https://github.com/Manh2k5QH/olist-operation-portfolio/raw/refs/heads/main/project.pbix) and open it in **Power BI Desktop**. Imported data is embedded, so the report can be viewed without refreshing.

<details>
<summary>Refresh the report or reproduce the SQL evidence</summary>

Download the nine source CSV files from the linked Olist dataset and place them in `data/`.

To refresh Power BI, open **Transform data**, edit `ProjectRoot` in the **OlistAll** query to the local project folder, and refresh.

The embedded query retains its authoring-machine path. Moving or cloning the project does not update that parameter automatically; change it before refreshing. December verification covered saved-data readback and SQL at the new folder, not a fresh Desktop refresh.

To regenerate the analytical evidence, run from the repository root with **Python 3.12**:

```powershell
python -m pip install -r requirements.txt
python -I scripts/profile_olist.py
python -I scripts/check_metrics.py
python -I scripts/check_commercial_evidence.py
python -I scripts/check_ba_consistency.py
```

The profiler writes to `evidence/` and preserves authored reports and images.

To regenerate the supplementary chart PNGs, install the optional dependencies with `python -m pip install -r requirements-viz.txt`, then run `python scripts/render_commercial_charts.py`. Diagram sources and their renderer are retained together in [docs/diagrams](docs/diagrams/).

</details>
