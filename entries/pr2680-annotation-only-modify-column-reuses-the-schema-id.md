---
id: "pr2680-annotation-only-modify-column-reuses-the-schema-id"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Annotation-only MODIFY COLUMN reuses the schema ID"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "aggregate-states", "datalake-catalog", "alter"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/MetadataGenerator.cpp", "src/Databases/DataLake/RestCatalog.cpp"]
settings: []
keywords: ["schema id", "clickhouse.type", "SimpleAggregateFunction", "MODIFY COLUMN", "time travel", "annotation"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4422399700"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#discussion_r4441773861"
decided_at: "2026-11-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Annotation-only MODIFY COLUMN reuses the schema ID

## Finding

Codex P1: an annotation-only `MODIFY COLUMN` on a `SimpleAggregateFunction` overwrites the `clickhouse.type` property for the existing Iceberg schema id, so time-travel reads of older snapshots with that schema id see the new annotation.

## Developer response

Only the custom name of `SimpleAggregateFunction` can change this way and the physical type is identical, so it is metadata-only as in MergeTree; a REST catalog reuses the id of an equivalent schema, so a new id is impossible, and time-travel showing the new type is accepted.

## Quote

> A new schema id is not an option here: a REST catalog reuses the id of an equivalent schema instead of allocating a new one... As a consequence, time-travel reads of snapshots with that schema id report the new type, which is accepted.

## Guidance for auditors

Do not demand a new Iceberg schema id for annotation-only `SimpleAggregateFunction` changes; REST catalogs reuse equivalent schema ids and time-travel reporting the new annotation is accepted.
