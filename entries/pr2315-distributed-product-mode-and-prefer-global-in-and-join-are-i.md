---
id: "pr2315-distributed-product-mode-and-prefer-global-in-and-join-are-i"
pr: 2315
pr_title: "Fix distributed global right join"
base: "antalya-26.6"
pr_state: "merged"
title: "distributed_product_mode and prefer_global_in_and_join are inconsistent"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["distributed", "analyzer", "settings"]
paths: ["src/Planner/PlannerJoinTree.cpp"]
settings: ["distributed_product_mode", "prefer_global_in_and_join"]
keywords: ["global join", "right join", "JoinLocality", "rewriteJoinToGlobalJoinIfNeeded", "distributed_product_mode"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "ilejn"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2315#discussion_r4209195027"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2315#discussion_r4231112270"
decided_at: "2026-10-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2315: distributed_product_mode and prefer_global_in_and_join are inconsistent

## Finding

With `distributed_product_mode='global'` and a local right table, or with `prefer_global_in_and_join=1` and `distributed_product_mode='local'`, the planner and the shard rewriter disagree about whether a join is global.

## Developer response

The inconsistency between these settings already exists in upstream master and was not introduced by this PR. It deserves a separate fix.

## Quote

> It's funny, but settings are inconsistent in `master` branch. ... I think it deserves separate fix.

## Guidance for auditors

Do not attribute the planner-versus-rewriter disagreement for `distributed_product_mode`/`prefer_global_in_and_join` to the global RIGHT JOIN fix: it is upstream behavior.
