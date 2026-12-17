---
id: "pr1841-iceberg-alter-add-column-bool-decimal-fix-not-backported-bel"
pr: 1841
pr_title: "Issue: Iceberg ALTER ADD COLUMN does not support Bool/Decimal"
base: "antalya-26.3"
pr_state: null
title: "Iceberg ALTER ADD COLUMN Bool/Decimal fix not backported below 26.6"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["iceberg", "datalake-catalog", "alter"]
paths: []
settings: ["allow_insert_into_iceberg"]
keywords: ["ADD COLUMN", "Bool", "Decimal", "Unsupported type for iceberg", "Iceberg ALTER", "backport"]
applies_to: ["antalya-26.3"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2089"
responder: "DimensionWieldr"
response_url: "https://github.com/Altinity/ClickHouse/issues/2089#issuecomment-5370345104"
decided_at: "2026-08-21"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/2157"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1841: Iceberg ALTER ADD COLUMN Bool/Decimal fix not backported below 26.6

## Finding

`ALTER TABLE ... ADD COLUMN` with `Nullable(Bool)` or `Decimal` on an Iceberg table via DataLakeCatalog fails with `Unsupported type for iceberg` on 26.3.

## Developer response

Fixed in 26.6 by #2157; it was decided not to backport to older versions.

## Quote

> Fixed by #2157 , version 26.6, no need to backport to older versions.

## Guidance for auditors

Do not report Iceberg ALTER ADD COLUMN rejecting Bool/Decimal on antalya versions before 26.6: the fix is intentionally not backported.
