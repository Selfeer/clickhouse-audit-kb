---
id: "pr1875-ddl-worker-context-no-longer-secondary-query-for-cluster-tab"
pr: 1875
pr_title: "Backport of #104881 to 25.8: Use explicit flag for secondary on cluster queries"
base: "stable-25.8"
pr_state: "merged"
title: "DDL worker context no longer SECONDARY_QUERY for *Cluster table functions"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "s3", "object-storage-cluster"]
paths: ["src/Interpreters/DDLTask.cpp", "src/TableFunctions/TableFunctionFileCluster.cpp", "src/TableFunctions/TableFunctionURLCluster.cpp"]
settings: []
keywords: ["SECONDARY_QUERY", "isDDLOrOnClusterInternal", "makeQueryContext", "s3Cluster", "CTAS ON CLUSTER", "DDL worker"]
applies_to: ["stable-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1875#discussion_r3363353212"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1875#discussion_r3371584117"
decided_at: "2026-06-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1875: DDL worker context no longer SECONDARY_QUERY for *Cluster table functions

## Finding

Codex claimed that after `DDLTask::makeQueryContext` stops setting `SECONDARY_QUERY`, `*Cluster` table functions (`fileCluster`, `urlCluster`, `s3Cluster`) executed by a DDL worker for CTAS ON CLUSTER would fan out to the whole cluster again, multiplying reads and duplicating inserted data.

## Developer response

This is a faithful backport and upstream master still uses `query_kind == SECONDARY_QUERY` in those table functions, so the same behavior exists upstream; the original upstream author also said it is irrelevant to DDL.

## Quote

> Good catch, but upstream `master` branch still uses `query_kind == SECONDARY_QUERY`, so this issue also there.

## Guidance for auditors

Do not flag `*Cluster` table functions checking `query_kind == SECONDARY_QUERY` under the new `isDDLOrOnClusterInternal` flag in this backport; upstream has identical behavior.
