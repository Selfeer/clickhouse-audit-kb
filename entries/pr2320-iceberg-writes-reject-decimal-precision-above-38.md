---
id: "pr2320-iceberg-writes-reject-decimal-precision-above-38"
pr: 2320
pr_title: "Antalya 26.6 Backport of #115832: Support decimal types for writing in data lakes"
base: "antalya-26.6"
pr_state: "merged"
title: "Iceberg writes reject Decimal precision above 38"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["iceberg"]
paths: []
settings: []
keywords: ["getIcebergType", "Decimal256", "precision 38", "Iceberg decimal", "type mapping"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2320/commits/e3edda0f5eeb7d024cb97097287c0359eb35b67d"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2320/commits/e3edda0f5eeb7d024cb97097287c0359eb35b67d"
decided_at: "2026-09-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2320: Iceberg writes reject Decimal precision above 38

## Finding

Writing a ClickHouse `Decimal` with precision above 38 (e.g. `Decimal256`) to Iceberg is refused, unlike upstream's unguarded type mapping.

## Developer response

The Iceberg spec caps decimal precision at 38; without the guard ClickHouse would silently write metadata other engines reject. The branch guard was restored after the backport overwrote it.

## Quote

> The Iceberg spec caps `decimal(P, S)` at precision 38, while ClickHouse `Decimal256` goes up to 76.

## Guidance for auditors

Do not flag the Iceberg write path rejecting Decimal precision > 38 as a divergence from upstream: it enforces the Iceberg spec.
