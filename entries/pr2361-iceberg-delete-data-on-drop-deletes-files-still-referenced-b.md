---
id: "pr2361-iceberg-delete-data-on-drop-deletes-files-still-referenced-b"
pr: 2361
pr_title: "Antalya 26.6 - Drop partition for Iceberg"
base: "antalya-26.6"
pr_state: "closed"
title: "iceberg_delete_data_on_drop deletes files still referenced by older snapshots"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "alter"]
paths: []
settings: ["iceberg_delete_data_on_drop"]
keywords: ["DROP PARTITION", "purge", "older snapshots", "time travel", "physical delete", "snapshot reachability"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2361#issuecomment-5920193613"
responder: "xieandrew"
response_url: "https://github.com/Altinity/ClickHouse/pull/2361#issuecomment-5994711660"
decided_at: "2026-10-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2361: iceberg_delete_data_on_drop deletes files still referenced by older snapshots

## Finding

With `iceberg_delete_data_on_drop = 1`, Iceberg DROP PARTITION physically deletes data and delete files that ancestor snapshots still reference, breaking time travel and readers on the parent snapshot; purge errors are only logged.

## Developer response

Purging is the intended purpose of the option: there is almost always an older snapshot referencing the partition, and only after snapshot expiry would none exist, so requiring no references would make purge a no-op.

## Quote

> This is an intentional part of drop partition, because most of the time there will be at least 1 older snapshot that references the partition. The case of no older snapshots would only be if expire snapshots was run.

## Guidance for auditors

Do not flag Iceberg DROP PARTITION purge deleting files referenced by older snapshots: physical deletion despite snapshot history is the point of `iceberg_delete_data_on_drop`.
