---
id: "pr1841-modify-column-first-after-fails-on-iceberg-catalog-tables"
pr: 1841
pr_title: "Fixed iceberg alter table modify rename"
base: "antalya-26.3"
pr_state: "closed"
title: "MODIFY COLUMN ... FIRST/AFTER fails on Iceberg catalog tables"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog", "alter"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/Mutations.cpp", "src/Databases/DataLake/RestCatalog.cpp"]
settings: []
keywords: ["MODIFY COLUMN FIRST", "AFTER", "column reorder", "catalog commit failed", "Iceberg ALTER"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1841#issuecomment-4741892430"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/1841#issuecomment-4746431570"
decided_at: "2026-06-18"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1841: MODIFY COLUMN ... FIRST/AFTER fails on Iceberg catalog tables

## Finding

QA reproduced that `ALTER TABLE ... MODIFY COLUMN col2 Nullable(Int32) FIRST` on a REST-catalog Iceberg table fails with `DATALAKE_DATABASE_ERROR` (catalog commit failed after metadata file was written).

## Developer response

Column reordering via FIRST/AFTER is not implemented for Iceberg ALTER; it would require changing the catalog update payload. Plain MODIFY COLUMN type changes work.

## Quote

> Modify column should work, but `first/after` is not currently implemented that requires an update to the Payload.

## Guidance for auditors

Do not report Iceberg `MODIFY COLUMN ... FIRST/AFTER` failures as a regression of the ALTER fix; column reordering is not implemented yet.
