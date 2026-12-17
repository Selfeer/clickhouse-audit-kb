---
id: "pr2753-add-files-name-mapping-not-maintained-or-consulted"
pr: 2753
pr_title: "Antalya 26.8 - Added feature to add/register new external files(parquet) in iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "add_files name mapping not maintained or consulted"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "parquet", "alter"]
paths: ["src/Processors/Formats/Impl/Parquet/SchemaConverter.cpp"]
settings: ["allow_insert_into_iceberg"]
keywords: ["add_files", "name mapping", "schema.name-mapping.default", "field IDs", "RENAME COLUMN", "Spark"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2753#pullrequestreview-5956491331"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/2753#issuecomment-7018571621"
decided_at: "2026-11-19"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/issues/2940"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2753: add_files name mapping not maintained or consulted

## Finding

Files registered with `ALTER TABLE ... EXECUTE add_files` lack Iceberg field IDs; `schema.name-mapping.default` is not updated by later ADD/RENAME COLUMN, and ClickHouse itself matches such files by column name without consulting the mapping, so Spark and ClickHouse can return different results after a rename.

## Developer response

Handling the name mapping under schema evolution needs more investigation into how other Iceberg clients behave, so both problems were moved to a separate issue.

## Quote

> I would suggest that these 2 issues be addressed separately as more investigation is required on how the other iceberg-clients do this when the schema is changed.

## Guidance for auditors

Do not re-report stale or unconsulted `schema.name-mapping.default` for add_files-registered files after ADD/RENAME COLUMN: it is tracked in issue 2940.
