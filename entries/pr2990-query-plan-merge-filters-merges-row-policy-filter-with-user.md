---
id: "pr2990-query-plan-merge-filters-merges-row-policy-filter-with-user"
pr: 2990
pr_title: "Row policies and stateless auth for swarm reads of object storage tables"
base: "antalya-26.8"
pr_state: "open"
title: "query_plan_merge_filters merges row policy filter with user WHERE, throwIf leaks rows"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["swarm", "object-storage-cluster", "rbac", "analyzer"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["query_plan_merge_filters", "additional_table_filters"]
keywords: ["row policy", "tryMergeFilters", "throwIf", "short-circuit", "filter merge", "PREWHERE"]
applies_to: ["antalya-26.8"]
finding_source: "copilot"
auditor: "copilot-pull-request-reviewer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2990#discussion_r4798737628"
responder: "lizardoluis"
response_url: "https://github.com/Altinity/ClickHouse/pull/2990#discussion_r4798856649"
decided_at: "2026-12-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2990: query_plan_merge_filters merges row policy filter with user WHERE, throwIf leaks rows

## Finding

With `query_plan_merge_filters = 1` and short-circuit evaluation disabled, `tryMergeFilters` merges the forwarded row-policy filter with the user's `WHERE`, so `throwIf(tenant_id = 2)` evaluates on policy-excluded rows and reveals their existence via an exception.

## Developer response

This is general planner behavior for storages without native `PREWHERE`: a local `merge` table with a row policy shows the same exception. Keeping the policy-before-user boundary through `tryMergeFilters` is a planner change affecting every storage, so it is listed as not covered.

## Quote

> That is how the planner treats filters of storages without native `PREWHERE` support: a local `merge` table with a row policy shows the same exception, while a local `MergeTree` table does not. Keeping the boundary through `tryMergeFilters` is a planner change that affects every storage

## Guidance for auditors

Do not flag row-policy filters being merged with user predicates by `tryMergeFilters` on swarm reads as a swarm-specific leak: it affects every storage without native `PREWHERE` (e.g. `merge` tables) and is a planner-wide issue.
