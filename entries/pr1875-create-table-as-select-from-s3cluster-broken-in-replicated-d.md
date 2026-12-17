---
id: "pr1875-create-table-as-select-from-s3cluster-broken-in-replicated-d"
pr: 1875
pr_title: "Backport of #104881 to 25.8: Use explicit flag for secondary on cluster queries"
base: "stable-25.8"
pr_state: "merged"
title: "CREATE TABLE AS SELECT FROM s3Cluster broken in Replicated database"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "s3", "replication"]
paths: ["src/Interpreters/DDLTask.cpp", "src/TableFunctions/TableFunctionObjectStorageCluster.cpp"]
settings: []
keywords: ["DatabaseReplicated", "s3Cluster", "CREATE TABLE AS SELECT", "NOT_FOUND_COLUMN_IN_BLOCK", "SECONDARY_QUERY", "03579_create_table_populate_from_s3"]
applies_to: ["stable-25.8"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1875#issuecomment-4670949227"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1875#issuecomment-4672546757"
decided_at: "2026-06-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1875: CREATE TABLE AS SELECT FROM s3Cluster broken in Replicated database

## Finding

The audit claimed that dropping `setQueryKind(SECONDARY_QUERY)` in `DDLTaskBase::makeQueryContext` / `DatabaseReplicatedTask::makeQueryContext` breaks `CREATE TABLE ... AS SELECT FROM s3Cluster/fileCluster/urlCluster` in a `Replicated` database with `NOT_FOUND_COLUMN_IN_BLOCK` (seen in `03579_create_table_populate_from_s3`).

## Developer response

The developer reproduced the same `NOT_FOUND_COLUMN_IN_BLOCK` failure on upstream master and filed it upstream (https://github.com/ClickHouse/ClickHouse/issues/107057); the fork accepts the behavior as long as upstream has it. The CI failure was also a one-off that passed on rerun.

## Quote

> I think we can live with this while upstream can.

## Guidance for auditors

Do not flag CTAS from `s3Cluster` in a Replicated database failing with `NOT_FOUND_COLUMN_IN_BLOCK` as a backport regression; it reproduces on upstream master (ClickHouse/ClickHouse#107057).
