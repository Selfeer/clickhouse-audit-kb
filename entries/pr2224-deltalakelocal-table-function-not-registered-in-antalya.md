---
id: "pr2224-deltalakelocal-table-function-not-registered-in-antalya"
pr: 2224
pr_title: "Antalya 25.8: bump to 25.8.30"
base: "antalya-25.8"
pr_state: "merged"
title: "deltaLakeLocal table function not registered in Antalya"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["delta-lake", "object-storage-cluster", "functions"]
paths: []
settings: []
keywords: ["deltaLakeLocal", "TableFunctionObjectStorageClusterFallback", "icebergLocal", "UNKNOWN_FUNCTION", "table function"]
applies_to: ["antalya-25.8"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2224/commits/04f6f265a75ff22eb5bcb8e23681ce01cf167906"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2224/commits/04f6f265a75ff22eb5bcb8e23681ce01cf167906"
decided_at: "2026-08-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2224: deltaLakeLocal table function not registered in Antalya

## Finding

The `deltaLakeLocal` table function is unavailable (`UNKNOWN_FUNCTION`) on Antalya, unlike upstream.

## Developer response

In the fork, data-lake table functions come from `TableFunctionObjectStorageClusterFallback`, where only `icebergLocal` has a *Local definition; upstream's `registerTableFunctionIceberg` is dead code on this branch. The test was adapted.

## Quote

> The upstream test reads the table through the deltaLakeLocal table function, which the Antalya fork does not register: data-lake table functions come from TableFunctionObjectStorageClusterFallback, and only icebergLocal has a *Local definition there

## Guidance for auditors

Do not flag the absence of `deltaLakeLocal` on Antalya as a backport regression: the fork registers data-lake functions via the cluster fallback, which only defines `icebergLocal`.
