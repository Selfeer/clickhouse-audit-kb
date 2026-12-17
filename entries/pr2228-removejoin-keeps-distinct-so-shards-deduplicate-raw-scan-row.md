---
id: "pr2228-removejoin-keeps-distinct-so-shards-deduplicate-raw-scan-row"
pr: 2228
pr_title: "Remove object_storage_cluster_join_mode=local"
base: "antalya-26.6"
pr_state: "merged"
title: "`removeJoin` keeps DISTINCT so shards deduplicate raw scan rows"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_cluster_join_mode", "allow_experimental_analyzer"]
keywords: ["removeJoin", "DISTINCT", "FetchColumns", "initiator-local join", "executeDistinct"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2228#discussion_r4340052210"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2228#discussion_r4340151392"
decided_at: "2026-10-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2228: `removeJoin` keeps DISTINCT so shards deduplicate raw scan rows

## Finding

With the old analyzer, `removeJoin` preserves `ASTSelectQuery::distinct` for an initiator-local join, so shards would deduplicate source rows before returning them and aggregates like `SELECT DISTINCT count()` would be computed from fewer rows.

## Developer response

The stripped query is requested at `FetchColumns` stage, and `InterpreterSelectQuery` calls `executeDistinct` only when `to_stage > FetchColumns`, so shards return every row and DISTINCT is applied on the initiator to the joined result.

## Quote

> An initiator-local join is requested at `FetchColumns`. `InterpreterSelectQuery` calls `executeDistinct` only when `to_stage > FetchColumns`.

## Guidance for auditors

Do not flag leftover `distinct` on the join-stripped cluster query; it is sent at `FetchColumns` stage where DISTINCT is not executed.
