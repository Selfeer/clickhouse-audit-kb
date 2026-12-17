---
id: "pr1841-orphan-metadata-file-left-when-catalog-updatemetadata-throws"
pr: 1841
pr_title: "Fixed iceberg alter table modify rename"
base: "antalya-26.3"
pr_state: "closed"
title: "Orphan metadata file left when catalog updateMetadata throws"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog", "alter"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/Mutations.cpp"]
settings: []
keywords: ["orphan metadata file", "updateMetadata throws", "removeObjectIfExists", "Iceberg::alter", "cleanup"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1841#issuecomment-4623365008"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/1841#issuecomment-4754759918"
decided_at: "2026-06-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1841: Orphan metadata file left when catalog updateMetadata throws

## Finding

The audit claimed that when `catalog->updateMetadata` throws (rather than returning false) after the new metadata file was written, `Iceberg::alter` leaks an orphan metadata file in object storage.

## Developer response

Cleaning up orphan metadata files belongs to a REST catalog maintenance operation, not to the ALTER write path.

## Quote

> Orphan file cleanup should be a REST catalog maintenance operation.

## Guidance for auditors

Do not flag orphan Iceberg metadata files left after a failed or throwing catalog commit in ALTER; orphan cleanup is considered a catalog maintenance task.
