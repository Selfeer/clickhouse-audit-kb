---
id: "pr1874-system-tables-shows-partition-sorting-key-for-iceberg-tables"
pr: 1874
pr_title: "Antalya 26.3: Fix empty partition_key and sorting_key in system.table…"
base: "antalya-26.3"
pr_state: "merged"
title: "system.tables shows partition/sorting key for Iceberg tables without snapshots"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "system-tables"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergMetadata.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/Utils.cpp"]
settings: []
keywords: ["partition_key", "sorting_key", "system.tables", "empty snapshot", "Iceberg"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1874#issuecomment-4650083652"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1874#issuecomment-4647113143"
decided_at: "2026-06-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1874: system.tables shows partition/sorting key for Iceberg tables without snapshots

## Finding

After the PR, `system.tables` returns non-empty `partition_key`/`sorting_key` for an Iceberg table with no data snapshot, failing the regression assertion that they are empty.

## Developer response

Partition spec and sort order are table-level metadata, not snapshot-level; the old empty values were the bug (#1235) being fixed, and the regression test was updated.

## Quote

> These are the expected behavior change from this fix, not a real regression.

## Guidance for auditors

Do not flag non-empty `partition_key`/`sorting_key` in `system.tables` for Iceberg tables without data snapshots: this is the intended fix for #1235.
