---
id: "pr2490-old-analyzer-keeps-server-constant-group-by-keys-in-secondar"
pr: 2490
pr_title: "Fix GROUP BY server constants over s3Cluster and object_storage_cluster"
base: "antalya-26.6"
pr_state: "merged"
title: "Old analyzer keeps server-constant GROUP BY keys in secondary queries"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["analyzer", "object-storage-cluster", "s3"]
paths: []
settings: []
keywords: ["GROUP BY", "server constant", "hostName", "distributed_depth", "secondary query", "old analyzer", "Dynamic"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2490/commits/26d3a68f3e62bd9e55af0a6e243966e023efeaff"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2490/commits/26d3a68f3e62bd9e55af0a6e243966e023efeaff"
decided_at: "2026-10-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2490: Old analyzer keeps server-constant GROUP BY keys in secondary queries

## Finding

The old analyzer drops folded server-constant GROUP BY keys (e.g. `hostName()`) for local queries but still keeps them for secondary queries, which is inconsistent.

## Developer response

A server constant is an ordinary constant only when one server runs the query. Secondary queries keep the key on purpose, because cluster table function workers also have `distributed_depth` 0 and their values differ per server.

## Quote

> A local query has one server, so a folded server constant is an ordinary constant. ... Secondary queries still keep the key, because cluster table function workers also have `distributed_depth` 0.

## Guidance for auditors

Do not flag that server-constant GROUP BY keys are dropped only for local queries in the old analyzer: secondary queries must keep them.
