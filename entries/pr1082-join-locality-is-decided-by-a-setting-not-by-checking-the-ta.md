---
id: "pr1082-join-locality-is-decided-by-a-setting-not-by-checking-the-ta"
pr: 1082
pr_title: "25.8 Antalya: Fix joins with Iceberg tables"
base: "antalya-25.8"
pr_state: "merged"
title: "Join locality is decided by a setting, not by checking the table"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["object-storage-cluster", "iceberg", "analyzer"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_cluster_join_mode"]
keywords: ["CollectUsedColumnsForSourceVisitor", "local table", "join mode", "remote node", "columns from other sources"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1082#discussion_r2531961262"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1082#discussion_r2533663160"
decided_at: "2025-11-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1082: Join locality is decided by a setting, not by checking the table

## Finding

The code treats the joined table as local without checking whether it exists on remote nodes. Columns from other sources are collected and assumed to be local.

## Developer response

The code cannot know whether the other table is local. The user says so explicitly with `object_storage_cluster_join_mode='local'`, and the code then collects only the columns that belong to the other source.

## Quote

> Actually I don't know is `table2` local or not, but author of query can know. If he used `object_storage_cluster_join_mode='local'`, need to process as if it local.

## Guidance for auditors

Do not report the missing check that the joined table is local: `object_storage_cluster_join_mode='local'` is the user's declaration that it is.
