# Analytical review and remaining limits

**2 December update:** the relocated local project passed a fresh 33-query profiler/metric run and independent raw-CSV monetary checks. All nine source hashes match. All 27 saved/native/exported DAX definitions and 12 Power Query expressions agree; the preserved PBIX retains the same financial/delivery baselines. The 15 stories now express explicit business decisions and share canonical evidence states; [decision and nonfunctional acceptance records](19_decision_and_acceptance.md) distinguish historical results from pending operational gates. See the [dated verification record](../evidence/acceptance/review-2026-12-02.json). No fresh Desktop engine acceptance or refresh is claimed. Update `ProjectRoot` after moving the project before refreshing in Desktop.

Reviewed 28 November 2026. Scope: the historical Olist BA/DA case study and its actual-data commercial extension. This review does not certify a production process or a complete FP&A model.

## Assessment

The case demonstrates problem framing, reproducible SQL, Power BI measures, monetary reconciliation, requirements traceability and English business communication. It supports reporting and analytical internship applications. The central decision remains delivery exception management, supplemented by actual commercial controls.

Cost/profit reporting, budget comparison, forecasting, projected P&L, break-even, ROI and SaaS unit economics are not demonstrated. The Excel requirements register is not a financial model. These remain application-evidence gaps; invented financial inputs would not close them.

## Resolved findings

- **A-01 · Same-day delivery exclusion.** The distribution query used `delivery_days > 0`. It now includes zero-day deliveries while excluding negative/missing durations. The fixture (0, 2, −1, NULL) failed before the fix and passes afterward. The observed minimum changes from 1 to 0 days; displayed percentiles and the 12.5-day rounded mean do not change. Headline eligibility and lateness metrics remain unchanged.
- **A-02 · Financial terminology.** SQL comments now distinguish item GMV from revenue and customer freight charges from operating costs. Late-order GMV is associated exposure, not loss or savings. Existing filenames remain compatible.
- **A-03 · Underused reconciliation evidence.** F-06 now identifies the 775 payment-without-item orders. A new query breaks them down by observed final status, without inventing refunds, fees or settlement outcomes.
- **A-04 · Comparable actual periods.** The new H1/2017–H1/2018 comparison uses identical January–June boundaries, explicit populations, child aggregation per order and weighted ratios. It avoids the sparse September/October 2018 tail, without certifying complete source coverage or equal segment mix.
- **A-05 · Diagram fidelity.** Lineage separates native CSV/Power Query/DAX ingestion from independent DuckDB validation. The lifecycle treats review as optional and ETA as a reference. The proposed pilot includes readiness failure and monitoring loops. Editable sources and previews share one specification.
- **A-06 · Stale release identity.** The current binary was read back and its release hashes refreshed. Historical Desktop acceptance is dated separately from fresh SQL and readback checks.

## Verification scope

The profiler regenerated **33 analysis queries** and source/code hashes. Metric regressions cover SLA boundaries, order/seller grain, monthly gaps and same-day delivery. The commercial check independently recomputes H1 counts, amounts, AOV, weighted freight and missing-item statuses from raw CSVs using Decimal arithmetic. It verifies the **R$165,318.88** net reconciliation. A deliberately wrong created-order denominator is rejected by the check.

Current PBIX readback confirms **27 measures**, item GMV **R$13,591,643.70**, payments **R$16,008,872.12**, **96,470** eligible deliveries and **6,534** late orders. Artifact hashes identify versions; they do not constitute sponsor approval.

The **26 native SQL–DAX engine cases and relocated cache-free Desktop refresh were executed on 27 November**, and were not rerun in this review. A static MoM binding check and binary readback do not replace engine execution. Customer and Delivery previews were recaptured on 28 November; the other three retain their earlier captures.

## Remaining limits

- **Financial data:** budgets, cost ledgers, commissions, payouts and settlement/refund records are absent. The commercial brief is not P&L or cash flow.
- **Report usability:** some chart/table viewports scroll and category/seller labels can truncate. The restored five-page PBIX was preserved. Supplementary charts provide readable views of the new findings.
- **Operational evidence:** the queue, communications and experiment remain proposed. No live intervention, sponsor approval or measured savings is claimed.
- **Customer follow-up:** snapshot repeat share is not retention. The mature-window SQL also depends on an extract cutoff whose sparse tail limits assurance of complete follow-up.
- **Next financial evidence:** verified company records, or a separate explicitly labeled educational case, would be needed for budget/P&L/forecast work. Such modeling is outside this actual-data-only extension.

See the [commercial brief](17_commercial_performance.md), [findings](06_findings_log.md), [UAT](14_dashboard_uat.md) and [operational handoff](16_operational_handoff.md).
