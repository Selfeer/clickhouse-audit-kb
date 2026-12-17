---
id: "pr1841-iceberg-alter-does-not-retry-on-rest-catalog-commit-failure"
pr: 1841
pr_title: "Fixed iceberg alter table modify rename"
base: "antalya-26.3"
pr_state: "closed"
title: "Iceberg ALTER does not retry on REST catalog commit failure"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "datalake-catalog", "alter"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/Mutations.cpp", "src/Databases/DataLake/RestCatalog.cpp"]
settings: []
keywords: ["catalog commit retry", "updateMetadata", "Iceberg::alter", "REST catalog", "DATALAKE_DATABASE_ERROR"]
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

# PR #1841: Iceberg ALTER does not retry on REST catalog commit failure

## Finding

The audit claimed `Iceberg::alter` fails immediately when the REST catalog commit (`updateMetadata`) fails instead of retrying the commit.

## Developer response

Commit-retry is needed in many places and should be solved with a unified approach in a separate PR (https://github.com/Altinity/ClickHouse/pull/1918), not ad hoc in ALTER.

## Quote

> Retry on commit failure should be handled in a lot of places it requires a unified approach see https://github.com/Altinity/ClickHouse/pull/1918

## Guidance for auditors

Do not flag missing retry on Iceberg REST catalog commit failure in ALTER as a PR defect; unified commit retry is handled in https://github.com/Altinity/ClickHouse/pull/1918.
