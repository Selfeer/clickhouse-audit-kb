---
id: "pr1328-missing-enable-producing-buckets-out-of-order-in-aggregation"
pr: 1328
pr_title: "Antalya 25.8.14 backport of #87687 - Fix two-level aggregation when using Merge over Distributed"
base: "antalya-25.8"
pr_state: "merged"
title: "Missing enable_producing_buckets_out_of_order_in_aggregation optimization in 25.8 backport"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "commit"
components: ["distributed", "merge-tree"]
paths: []
settings: ["enable_producing_buckets_out_of_order_in_aggregation"]
keywords: ["two-level aggregation", "Merge over Distributed", "buckets out of order", "explain pipeline", "backport"]
applies_to: ["antalya-25.8"]
finding_source: "commit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1328/commits/6332b637832bcef58525c619e5a76aea99681ac5"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1328/commits/6332b637832bcef58525c619e5a76aea99681ac5"
decided_at: "2026-01-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1328: Missing enable_producing_buckets_out_of_order_in_aggregation optimization in 25.8 backport

## Finding

The backported test's expected pipeline output differs from upstream (an extra step appears) because the `enable_producing_buckets_out_of_order_in_aggregation` optimization is missing on antalya-25.8.

## Developer response

The optimization was added upstream later than the backported fix and was judged not worth backporting; the test reference was aligned with the 25.8 pipeline instead.

## Quote

> It is caused by a missing optimization `enable_producing_buckets_out_of_order_in_aggregation` that was added to upstream later and is not worth backporting at this point.

## Guidance for auditors

Do not flag the extra pipeline step in the Merge-over-Distributed two-level aggregation test on 25.8 as a regression: `enable_producing_buckets_out_of_order_in_aggregation` was deliberately not backported.
