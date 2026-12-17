---
id: "pr2051-correlated-subquery-segfault-under-parallel-replicas-on-anta"
pr: 2051
pr_title: "Issue: stable-25.8: correlated subquery over MergeTree crashes under parallel replicas — Cannot clone ReadFromPreparedSource (NOT_IMPLEMENTED)"
base: "antalya-26.1"
pr_state: null
title: "Correlated-subquery segfault under parallel replicas on antalya-26.1 will not be fixed"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["analyzer", "parallel-replicas"]
paths: ["src/Planner/PlannerCorrelatedSubqueries.cpp"]
settings: ["optimize_using_constraints", "convert_query_to_cnf", "optimize_substitute_columns", "enable_parallel_replicas"]
keywords: ["correlated subquery", "ReadFromPreparedSource", "parallel replicas", "decorrelateQueryPlan", "segfault", "getColumnSource"]
applies_to: ["antalya-26.1"]
finding_source: "issue"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2051"
responder: "CarlosFelipeOR"
response_url: "https://github.com/Altinity/ClickHouse/issues/2051#issuecomment-5097922371"
decided_at: "2026-07-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2051: Correlated-subquery segfault under parallel replicas on antalya-26.1 will not be fixed

## Finding

A correlated subquery with constraint optimizations under parallel replicas segfaults in `ColumnNode::getColumnSource` on antalya-26.1 (and fails with NOT_IMPLEMENTED `Cannot clone ReadFromPreparedSource` on 25.8).

## Developer response

The antalya-26.1 crash is identical to upstream 26.1, it is fixed from 26.3 onward, and no new antalya-26.1 release is planned, so no fix is made there.

## Quote

> But the **antalya-26.1 crash is identical to upstream 26.1**, and we do **not** plan to ship a new antalya-26.1 release, so no fix is needed there.

## Guidance for auditors

Do not report the parallel-replicas correlated-subquery segfault on antalya-26.1: it is upstream behavior and that branch gets no further releases.
