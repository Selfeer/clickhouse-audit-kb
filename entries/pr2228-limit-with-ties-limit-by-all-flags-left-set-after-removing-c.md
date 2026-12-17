---
id: "pr2228-limit-with-ties-limit-by-all-flags-left-set-after-removing-c"
pr: 2228
pr_title: "Remove object_storage_cluster_join_mode=local"
base: "antalya-26.6"
pr_state: "merged"
title: "`limit_with_ties` / `limit_by_all` flags left set after removing clauses"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["allow_experimental_analyzer"]
keywords: ["limit_with_ties", "limit_by_all", "LIMIT WITH TIES", "FetchColumns", "query rewrite"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2228#discussion_r4340052220"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2228#discussion_r4340155340"
decided_at: "2026-10-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2228: `limit_with_ties` / `limit_by_all` flags left set after removing clauses

## Finding

The no-join rewrite removes `ORDER BY` and LIMIT nodes but leaves `limit_with_ties` and `limit_by_all` set, so reanalysis in `IStorageCluster::read` would throw `LIMIT WITH TIES without ORDER BY`.

## Developer response

`LIMIT WITH TIES without ORDER BY` is thrown from `executeLimit`, which only runs when `to_stage > FetchColumns`, and formatting omits `WITH TIES` when there is no limit length; `LIMIT BY ALL` is rejected by `TreeRewriter` for every old-analyzer query before this rewrite, so neither failure is reachable.

## Quote

> Neither failure described here is reached. `LIMIT WITH TIES without ORDER BY` is thrown from `executeLimit`, inside the same `to_stage > FetchColumns` block.

## Guidance for auditors

Do not flag stale `limit_with_ties`/`limit_by_all` flags on the stripped cluster query; they are unreachable at `FetchColumns` stage and in the old analyzer.
