---
id: "pr2157-failed-schema-commit-on-non-transactional-catalog-wedges-alt"
pr: 2157
pr_title: "Antalya 26:6 Multiple fixes for Iceberg operations"
base: "antalya-26.6"
pr_state: "merged"
title: "Failed schema commit on non-transactional catalog wedges ALTER"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "datalake-catalog", "alter"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/Mutations.cpp", "src/Storages/ObjectStorage/DataLakes/Iceberg/Utils.cpp"]
settings: []
keywords: ["Glue", "non-transactional catalog", "updateSchema", "orphan metadata.json", "ALTER retry", "concurrent modifications"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2157#issuecomment-5281402893"
responder: "subkanthi"
response_url: "https://github.com/Altinity/ClickHouse/pull/2157#issuecomment-5282777762"
decided_at: "2026-08-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2157: Failed schema commit on non-transactional catalog wedges ALTER

## Finding

For Glue/Unity/Hive catalogs, `Mutations.cpp` writes `v<N+1>.metadata.json` itself and then calls `catalog->updateSchema`; if that fails, retries re-read version N, collide with the orphaned N+1 file, exhaust 100 retries with a misleading 'concurrent modifications' message, and every later ALTER on the table repeats this.

## Developer response

The retry loop structure is pre-existing and the Glue catalog commit issues are tracked separately; the author chose to fix them in a separate PR rather than in this Iceberg ALTER PR.

## Quote

> for #5 Glue catalog we have separate issues which I thought is better to go in a separate PR.

## Guidance for auditors

Do not attribute the non-transactional (Glue/Unity/Hive) ALTER retry wedge with an orphaned next metadata file to PR 2157: it is pre-existing and deferred to a separate Glue catalog fix.
