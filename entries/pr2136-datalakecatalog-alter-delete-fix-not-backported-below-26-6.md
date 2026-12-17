---
id: "pr2136-datalakecatalog-alter-delete-fix-not-backported-below-26-6"
pr: 2136
pr_title: "Issue: Iceberg DataLakeCatalog: ALTER DELETE fails with Metadata is not initialized (LOGICAL_ERROR)"
base: "antalya-26.3"
pr_state: null
title: "DataLakeCatalog ALTER DELETE fix not backported below 26.6"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["iceberg", "datalake-catalog", "alter"]
paths: []
settings: ["allow_insert_into_iceberg"]
keywords: ["ALTER DELETE", "Metadata is not initialized", "DataLakeCatalog", "supportsDelete", "position deletes", "backport"]
applies_to: ["antalya-26.3"]
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2136"
responder: "DimensionWieldr"
response_url: "https://github.com/Altinity/ClickHouse/issues/2136#issuecomment-5370339667"
decided_at: "2026-08-21"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2157"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2136: DataLakeCatalog ALTER DELETE fix not backported below 26.6

## Finding

`ALTER TABLE ... DELETE` on an Iceberg table through DataLakeCatalog fails with LOGICAL_ERROR `Metadata is not initialized` on 26.3.

## Developer response

Fixed in 26.6 by #2157 (same bug as upstream ClickHouse#104891); it was decided not to backport to older Antalya versions.

## Quote

> Fixed by #2157 , version 26.6, no need to backport to older versions.

## Guidance for auditors

Do not report DataLakeCatalog Iceberg `ALTER DELETE` `Metadata is not initialized` on antalya versions before 26.6: the fix is intentionally not backported.
