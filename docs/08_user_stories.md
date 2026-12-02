# User stories and acceptance criteria

Functional baseline version 3.1 · 27 November 2026 · Story wording reviewed 2 December 2026 · Historical portfolio exercise.

These analyst-authored stories translate the actual Olist evidence and proposed operating design into user needs and business decisions. The actors are proposed roles, not interviewed Olist employees; the stories are not a stakeholder-validated backlog or sponsor authorization. Priority, stage, links, evidence state and functional acceptance contracts follow the [canonical RTM](10_RTM.json), which also holds the actor, need and business-value fields used below.

Historical SQL and native DAX acceptance was recorded on **27 November 2026** in the [acceptance register](14_dashboard_uat.md#final-local-acceptance). This wording review does not rerun those tests. Historical analytical acceptance is separate from live implementation, policy approval and operational acceptance; the [handoff register](16_operational_handoff.md) records those remaining gates.

## US-001 Delivery exception queue

As a logistics operations lead, I want to review one assigned case per open order approaching its estimated delivery date, with the owner, due time and trigger version so that I can prioritize pre-deadline follow-up within the staffed pilot capacity.

Priority is Must. Stage is Pilot design. Links are REQ-001, BR-001, SH-001 and F-01, F-03.

```gherkin
Scenario: AC-001 Delivery exception queue
  Given ETA is within the agreed threshold and delivery is unconfirmed
  When the queue refreshes
  Then one active case appears with order_id, owner, due date, threshold version and flag time
```

Evidence state is Live events and intervention log required.

Acceptance boundary: portfolio process design documented on 27 November 2026; the Gherkin case is a design-only contract for a live queue, not an executed operational test.

## US-002 Delivery experience comparison

As a customer experience manager, I want to compare order-level review scores and review coverage for late and on-time deliveries within the same selected cohort so that I can decide which delivery experience differences warrant investigation without overlooking missing reviews.

Priority is Must. Stage is Analytical implementation. Links are REQ-002, BR-002, SH-002 and F-01, F-02.

```gherkin
Scenario: AC-002 Delivery experience comparison
  Given eligible delivered orders with and without reviews
  When the period and state are selected
  Then late and on-time counts, reviewed counts and mean order-level scores use the same delivery cohort
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-003 State delivery prioritization

As a logistics operations lead, I want to compare states by late-delivery count and rate with eligible order volume and missing-date coverage so that I can shortlist pilot locations using both the scale and frequency of delivery exceptions.

Priority is Must. Stage is Analytical implementation. Links are REQ-003, BR-003, SH-001 and F-03.

```gherkin
Scenario: AC-003 State delivery prioritization
  Given states have differing rate and volume
  When the risk view is opened
  Then both late count and late rate appear with denominator, threshold and missing-date coverage
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-004 Delivery trend

As a BI analyst, I want to compare delivery lateness across adjacent purchase months with eligible counts and explicit unavailable or sparse-period indicators so that I can distinguish interpretable changes from gaps in the historical baseline before escalating a trend.

Priority is Must. Stage is Analytical implementation. Links are REQ-004, BR-004, SH-001 and F-01, F-10.

```gherkin
Scenario: AC-004 Delivery trend
  Given the prior calendar month has no eligible deliveries
  When a monthly change is calculated
  Then the missing comparator is displayed as unavailable and sparse periods are flagged
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-005 Seller exposure scorecard

As a seller manager, I want to review delivery exposure aggregated once per seller-order pair alongside item merchandise amounts so that I can prioritize seller discussions using unduplicated exposure without treating participation as proof of responsibility.

Priority is Must. Stage is Analytical implementation. Links are REQ-005, BR-005, SH-004 and F-07.

```gherkin
Scenario: AC-005 Seller exposure scorecard
  Given a seller has multiple items on one eligible order
  When the scorecard aggregates delivery outcomes
  Then that seller-order counts once and the late count cannot exceed the eligible delivered count
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-006 Seller comparison guardrails

As a seller manager, I want to see the eligible order denominator and an insufficient-sample flag when a seller has fewer than 30 eligible deliveries so that I can defer unsupported seller comparisons and request more evidence before recommending action.

Priority is Must. Stage is Analytical implementation. Links are REQ-006, BR-006, SH-004 and F-07.

```gherkin
Scenario: AC-006 Seller comparison guardrails
  Given a seller has fewer than 30 eligible delivered orders
  When the comparison is displayed
  Then the rate retains its denominator and is marked insufficient sample, with no punitive recommendation
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-007 New seller quality gate

As a seller manager, I want to review a new seller's evidence after an agreed observation threshold and record a human decision with a dispute path so that I can decide whether further support or a policy review is justified under an approved onboarding policy.

Priority is Could. Stage is Future design. Links are REQ-007, BR-007, SH-005 and F-07.

```gherkin
Scenario: AC-007 New seller quality gate
  Given a seller reaches an agreed observation threshold
  When a quality review occurs
  Then a human reviews evidence and records the decision and dispute path
```

Evidence state is Onboarding date and policy required.

Acceptance boundary: design-only contract recorded on 27 November 2026; this future capability has not been implemented or operationally accepted.

## US-008 Customer multi-order baseline

As a growth analyst, I want to measure the share of customers with multiple created orders using customer_unique_id and an explicit observation window so that I can establish a consistent repeat-purchase baseline before deciding which retention questions need further analysis.

Priority is Must. Stage is Analytical implementation. Links are REQ-008, BR-008, SH-006 and F-08.

```gherkin
Scenario: AC-008 Customer multi-order baseline
  Given one customer_unique_id appears on two customer_id values
  When the snapshot share is calculated
  Then the person counts once in the denominator and once in the multi-order numerator
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-009 Customer recovery workflow

As a customer experience manager, I want to assign policy-eligible late-order recovery cases and record consent, authorized action, cost and outcome without duplicate contacts so that I can review recovery execution and decide whether to change the approved process using recorded outcomes.

Priority is Should. Stage is Future design. Links are REQ-009, BR-009, SH-002 and F-02.

```gherkin
Scenario: AC-009 Customer recovery workflow
  Given a confirmed late order meets an approved recovery policy
  When a case is assigned
  Then the action, consent, cost and outcome are recorded and duplicate contacts are prevented
```

Evidence state is Consent, service history and budget required.

Acceptance boundary: design-only contract recorded on 27 November 2026; this future capability has not been implemented or operationally accepted.

## US-010 Review theme analysis

As a customer experience manager, I want to evaluate Portuguese review themes against a manually labeled sample with precision, recall and uncertain predictions so that I can decide whether theme evidence is reliable enough to guide investigation before approving production use.

Priority is Could. Stage is Future design. Links are REQ-010, BR-010, SH-002 and F-02.

```gherkin
Scenario: AC-010 Review theme analysis
  Given a manually labeled Portuguese review sample exists
  When a theme model is evaluated
  Then precision and recall by theme and uncertain predictions are reported before production use
```

Evidence state is Labeled review sample and validation required.

Acceptance boundary: design-only contract recorded on 27 November 2026; this future capability has not been implemented or operationally accepted.

## US-011 Customer cohort follow-up

As a growth analyst, I want to compare customer cohorts over equal calendar follow-up while separating observed zero returns from unobserved periods so that I can identify cohorts for further retention investigation without mistaking incomplete follow-up for customer inactivity.

Priority is Should. Stage is Analytical implementation. Links are REQ-011, BR-011, SH-006 and F-08.

```gherkin
Scenario: AC-011 Customer cohort follow-up
  Given a cohort lacks a full observation window
  When retention is displayed
  Then unobserved periods remain unavailable and observed zero-return periods display zero
```

Evidence state is SQL cohort output accepted; native cohort page outside five-page scope.

Acceptance boundary: historical SQL cohort output accepted on 27 November 2026; a native cohort page remains outside the five-page report scope.

## US-012 Category merchandise and freight

As a commercial lead, I want to compare category item GMV and customer freight charges with freight share calculated from the selected items' summed amounts so that I can prioritize category investigations using reconciled commercial exposure without interpreting charges as profit or operating cost.

Priority is Must. Stage is Analytical implementation. Links are REQ-012, BR-012, SH-007 and F-05, F-09.

```gherkin
Scenario: AC-012 Category merchandise and freight
  Given more than one category is selected
  When freight share is summarized
  Then total freight is divided by total merchandise plus freight for the same selected items
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-013 Freight exposure alert

As a category manager, I want to receive one category investigation case when approved freight-share, sample-size and monetary materiality thresholds are met so that I can focus review capacity on material freight exposure with the supporting amounts and policy version.

Priority is Should. Stage is Future design. Links are REQ-013, BR-013, SH-008 and F-09.

```gherkin
Scenario: AC-013 Freight exposure alert
  Given a category exceeds an agreed ratio and monetary materiality threshold
  When the period closes
  Then one investigation is created with supporting amounts, volume and policy version
```

Evidence state is Configurable materiality threshold required.

Acceptance boundary: design-only contract recorded on 27 November 2026; this future capability has not been implemented or operationally accepted.

## US-014 Monthly merchandise baseline

As a commercial lead, I want to review monthly item GMV reconciled to the selected status population with calendar gaps and incomplete edge months identified so that I can assess historical merchandise movement on a consistent basis before requesting further commercial analysis.

Priority is Must. Stage is Analytical implementation. Links are REQ-014, BR-014, SH-007 and F-05, F-10.

```gherkin
Scenario: AC-014 Monthly merchandise baseline
  Given all-status GMV is selected
  When the monthly trend is totaled
  Then the result reconciles to the all-item control total and identifies incomplete edge months
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## US-015 Metric governance

As a BI analyst, I want to trace each released KPI's version, grain, population and missing-data policy across SQL, evidence, DAX and report acceptance so that I can decide whether the analytical release is consistent and withhold a refreshed-baseline claim when controls fail.

Priority is Must. Stage is Analytical implementation. Links are REQ-015, BR-015, SH-009 and F-05, F-06.

```gherkin
Scenario: AC-015 Metric governance
  Given a KPI definition or source version changes
  When a release is prepared
  Then SQL, evidence, DAX, visual, README and memo identify the same definition and population
```

Evidence state is Historical SQL + native DAX UAT passed; operational acceptance separate.

Acceptance boundary: historical analytical acceptance recorded on 27 November 2026; live process and stakeholder acceptance remain separate.

## Cross-cutting acceptance cases

UAT additionally covers empty selections, invalid date ranges, missing source data, canceled orders, missing reviews, refresh failure and authorized access. A live queue must reject stale event feeds, use an order-level idempotency key, exclude delivered/canceled cases from active work and record reassignment, escalation and closure. A multi-seller case retains seller context without creating duplicate customer actions.

The cross-cutting scope includes specified operational tests. Only the historical analytical and selected report interactions recorded in the acceptance register have execution evidence; live freshness, authorization, recovery and case-management tests remain subject to the operational handoff.
