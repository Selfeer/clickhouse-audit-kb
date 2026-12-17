---
id: "pr1119-pattern-based-crossout-makes-excluding-upstream-broken-tests"
pr: 1119
pr_title: "Crossout rework"
base: "antalya-25.8"
pr_state: "merged"
title: "Pattern-based crossout makes excluding upstream BROKEN tests harder"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "description"
components: ["ci"]
paths: []
settings: []
keywords: ["crossout", "broken tests", "pattern matching", "report"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1119"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/1119"
decided_at: "2025-11-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1119: Pattern-based crossout makes excluding upstream BROKEN tests harder

## Finding

Matching test names by pattern in the crossout makes it harder to exclude tests upstream marked as BROKEN from the report.

## Developer response

Acknowledged trade-off; only one upstream test is currently designated BROKEN, so the cost is accepted.

## Quote

> Note that pattern matching on test names makes it more difficult to exclude tests that upstream has designated as BROKEN from the report. However, at this time, there is only one such upstream test.

## Guidance for auditors

Do not flag that crossout pattern matching does not filter upstream BROKEN tests; this trade-off was accepted.
