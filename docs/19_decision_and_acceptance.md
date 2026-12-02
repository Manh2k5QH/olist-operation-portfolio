# Decision and acceptance pack

Prepared 2 December 2026. Historical Olist portfolio; proposed operational decisions. This pack makes the [stakeholder decision plan](02_stakeholders_raci.md) reviewable. Accountable roles are proposed responsibilities, not named Olist approvers. No stakeholder sign-off, pilot result or funding approval has been recorded.

## Options and recommendation

Use qualitative criteria: evidence strength, actionability, implementation dependencies, reversible scope and ability to measure outcomes. Costs, budgets and business returns cannot be scored from the supplied snapshot.

| Option | Assessment against those criteria |
|---|---|
| Continue historical reporting | Strongest existing evidence and fewest operational dependencies; explains patterns but cannot test intervention effectiveness. Retain as the fallback. |
| Broad operational rollout | Requires unverified event feeds, staffing, authority, privacy controls and causal outcome evidence. Exposure would expand before these are established; defer. |
| Bounded pilot readiness | Uses historical reporting to select candidate cohorts while validating operational feasibility and measurement. Scope is reversible, but a live pilot still needs the gates below. Proposed recommendation. |

The [observed baseline](../evidence/kpis.json) contains 6,534 calendar-late orders among 96,470 eligible deliveries (6.77%). Reviewed late/on-time means are 2.27/4.29, an association rather than intervention evidence. SP/RJ have substantial late volume, but destination state does not identify a carrier route or responsibility. Recommend readiness work before deciding whether to launch a bounded pilot; retain the existing five-page report. No extra report page, automated service or financial model is implied.

## Decision records

### D-001 — Calendar-date baseline

- **Options:** timestamp lateness; calendar-date lateness; postpone classification pending operational clarification.
- **Criteria/evidence:** interpretability of a day-level promise, reproducibility and sensitivity to same-day delivery. [BR-002](09_business_rules.md#br-002-delivery-experience-comparison), [metric contract](04_kpi_tree.md) and [native acceptance](14_dashboard_uat.md#final-local-acceptance) support calendar-date classification; same-day delivery is on time and missing dates remain unknown.
- **Recommendation/status:** calendar-date comparison adopted for the portfolio baseline; operational acceptance pending. This is an analytical assumption, not confirmed Olist policy.
- **Accountable role:** BI/data owner for the analytical contract; Logistics owns operational policy confirmation.
- **Missing inputs/revisit:** confirm promise semantics, governing timezone and event corrections. Revisit on contrary source documentation, changed promise granularity or a parity failure. No operational effective date or expiry is assigned.

### D-002 — Pilot scope

- **Options:** the three alternatives above.
- **Criteria/evidence:** [problem](01_problem_statement.md), [TO-BE design](11_to_be_process.md) and [handoff](16_operational_handoff.md) establish historical need and unverified operational dependencies. Three-day lead time and a 10% relative reduction remain hypotheses.
- **Recommendation/status:** bounded readiness assessment proposed; neither pilot launch nor expansion approved.
- **Accountable role:** Executive sponsor for launch/expansion; Logistics prepares readiness evidence.
- **Missing inputs/revisit:** actionable events, capacity, authority, cohort/comparator, sample size, follow-up, intervention costs and guardrail/stopping limits. Revisit when owners supply these inputs; retain reporting if readiness fails. Expansion requires observed outcomes with uncertainty and acceptable guardrails. Decision date and review deadline await owner assignment.

### D-003 — Publication conditions

- **Options:** local review only; publish aggregates/screenshots; redistribute the data-embedded PBIX or source bundle.
- **Criteria/evidence:** distribution purpose, permitted content and release identity. [Attribution](../DATA_ATTRIBUTION.md) records the publisher/license check and unknown download version; [release manifest](../evidence/report_release.json) identifies artifacts. Hashes do not establish permission or privacy compliance.
- **Recommendation/status:** the user authorized public GitHub distribution. Updated artifacts remain subject to the recorded release checks; the repository commit and release manifest identify the distributed version. This pack grants no organizational/legal clearance from Olist.
- **Accountable role:** Project owner, consulting the data/privacy owner where needed.
- **Missing inputs/revisit:** verify applicable conditions, embedded identifiers and approved contents for the updated package. Exclude personal skills, AI instruction files, Word working documents and caches from uploads. Revisit before distribution changes; record owner, date and conditions.

## Acceptance register

Results below cite retained evidence; this documentation change reruns no Desktop or operational tests. The [UAT](14_dashboard_uat.md) records 27 November engine/UI execution; [analytical review](18_analytical_review.md) records 28 November SQL/readback checks. Neither provides universal usability, privacy or performance certification.

| ID | Verifiable scope and artifact | Recorded result | Remaining gate / accountable role |
|---|---|---|---|
| NFR-001 | Clean installation; nine source hashes, versions, regenerated controls and KPI parity. [Clean-copy record](../evidence/acceptance/clean_copy.json), [manifest](../evidence/reproducibility_manifest.json). | 27 Nov isolated profiler/regression exited 0; nine hashes matched; parity tolerance 1e-8. Historical path retained. | Repeat on changed inputs/dependencies or relocation; BI owner. |
| NFR-002 | Five pages; date/population/denominator context, empty and small samples, readable export. [UAT](14_dashboard_uat.md). | 27 Nov: 26/26 native cases and specified manual selections passed. [Review](18_analytical_review.md) retains scrolling/truncated-label limitations. | BA/BI inspect target exports and remaining labels; no blanket usability pass. |
| NFR-003 | Snapshot label or last successful refresh; delayed/missing feed clearly stale. [Handoff](16_operational_handoff.md). | Historical snapshot identified; no live freshness/failure scenario executed. | BI owner agrees SLA and retains delayed/missing-event results before live use. |
| NFR-004 | Role access, approved export, revoked consent and unauthorized read/write. [Handoff](16_operational_handoff.md). | Scenarios specified only; no privacy/access validation claimed. | Data owner approves matrix and records target-system tests before customer processing. |
| NFR-005 | Metric/policy version, actor/event times, duplicate and correction replay. [Lineage](15_metric_visual_lineage.md), handoff. | Analytical lineage/release identity documented; queue audit/replay unexecuted. | Logistics/BI retain replay evidence proving one case and consistent state before launch. |
| NFR-006 | Measured refresh/queue latency, recovery and duplicate-free reprocessing. Handoff. | Historical relocated Desktop refresh passed; no benchmark, agreed production target or recovery drill. | BI/IT establish volume/targets and record failure/recovery results before SLA commitment. |
| TR-001 | Named owners, training, contacts and complete case rehearsal. Handoff. | Proposed workflow only; no training or rehearsal completion. | Logistics records attendance, escalation verification and rehearsal before launch. |
| TR-002 | Calendar-date migration, restatement explanation and archived timestamp baseline. [Rules](09_business_rules.md), UAT. | Calendar-date SQL/DAX baseline documented and tested historically; migration communication/archive acceptance not evidenced. | BA/BI preserve prior baseline and obtain operational acknowledgment before adoption. |
| TR-003 | Specific publication package checked against distribution conditions. Attribution, D-003. | Historical attribution/license check and owner-authorized public distribution. Version-specific checks and publication status are recorded in the release evidence and repository. | Project owner retains package checks, reviewer, date and conditions; user authorization does not establish Olist clearance. |

Accept analytical evidence within its recorded scope. Keep open gates open until the accountable person records the tested artifact, result, date and decision; a completed document does not close an operational gate.
