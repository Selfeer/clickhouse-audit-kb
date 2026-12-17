---
id: "pr1324-export-output-includes-alias-columns-not-in-destination-phys"
pr: 1324
pr_title: "Allow merge tree materialized / alias columns to be exported through part export"
base: "antalya-25.8"
pr_state: "merged"
title: "Export output includes ALIAS columns not in destination physical schema"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "s3"]
paths: ["src/Storages/MergeTree/ExportPartTask.cpp"]
settings: []
keywords: ["ALIAS column", "MATERIALIZED column", "sample block", "physical columns", "destination schema"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1324#discussion_r2706370510"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1324#discussion_r2708312800"
decided_at: "2026-01-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1324: Export output includes ALIAS columns not in destination physical schema

## Finding

The export DAG is built from all source columns including ALIAS, while the sink header is the destination's physical sample block, so if the destination also defines an ALIAS column `StorageObjectStorageSink::consume()` throws on column count mismatch.

## Developer response

Object storage tables do not currently support ALIAS or MATERIALIZED columns, so a destination with an alias column cannot exist.

## Quote

> AS of now, object storage tables do not support "special" columns like alias or materialized. So these scenarios can't happen.

## Guidance for auditors

Do not flag export part failures for destinations with ALIAS/MATERIALIZED columns: object storage destination tables cannot define such columns.
