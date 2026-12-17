---
id: "pr1841-iceberg-alter-catalog-commit-failure-fix-not-backported-belo"
pr: 1841
pr_title: "Issue: Iceberg ALTER TABLE via REST catalog fails when catalog commit fails after metadata is already written to S3"
base: "antalya-26.3"
pr_state: null
title: "Iceberg ALTER catalog commit failure fix not backported below 26.6"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["iceberg", "datalake-catalog", "alter"]
paths: []
settings: []
keywords: ["catalog commit failed", "Iceberg ALTER", "REST catalog", "metadata.json", "DATALAKE_DATABASE_ERROR", "backport"]
applies_to: ["antalya-26.3"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2090"
responder: "DimensionWieldr"
response_url: "https://github.com/Altinity/ClickHouse/issues/2090#issuecomment-5370349008"
decided_at: "2026-08-21"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2157"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1841: Iceberg ALTER catalog commit failure fix not backported below 26.6

## Finding

After 150+ ALTERs on an Iceberg table via REST catalog, ALTER fails with `catalog commit failed ... after metadata file was written successfully` (DATALAKE_DATABASE_ERROR) on 26.3.

## Developer response

Fixed in 26.6 by #2157; it was decided not to backport to older versions.

## Quote

> Fixed by #2157 , version 26.6, no need to backport to older versions.

## Guidance for auditors

Do not report Iceberg REST catalog ALTER `catalog commit failed` errors on antalya versions before 26.6: the fix is intentionally not backported.
