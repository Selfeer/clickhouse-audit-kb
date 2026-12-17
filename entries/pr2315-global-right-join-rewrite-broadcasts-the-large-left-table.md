---
id: "pr2315-global-right-join-rewrite-broadcasts-the-large-left-table"
pr: 2315
pr_title: "Fix distributed global right join"
base: "antalya-26.6"
pr_state: "merged"
title: "GLOBAL RIGHT JOIN rewrite broadcasts the large left table"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["distributed", "analyzer"]
paths: []
settings: ["distributed_product_mode"]
keywords: ["GLOBAL RIGHT JOIN", "swap", "broadcast", "tryRewriteGlobalRightJoinAsLeftJoin", "performance"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "ilejn"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2315#issuecomment-6047157709"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2315#issuecomment-6060897578"
decided_at: "2026-10-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2315: GLOBAL RIGHT JOIN rewrite broadcasts the large left table

## Finding

Rewriting a multi-shard `GLOBAL RIGHT JOIN` as a `LEFT JOIN` with swapped sides broadcasts the original left table, which users expect to be the large one, so the query may exceed system capacity.

## Developer response

A slow but correct result is preferred over a fast incorrect one; making it both correct and fast needs a completely different implementation. The reviewer accepted the approach provided the user-facing change is documented.

## Quote

> Slow query with correct result is better than fast with incorrect. To make it correct and fast need to implement completely new implementation like Konstantin idea.

## Guidance for auditors

Do not flag the GLOBAL RIGHT JOIN to LEFT JOIN swap for broadcasting the larger left table: correctness was deliberately prioritized over performance.
