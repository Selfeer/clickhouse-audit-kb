---
id: "pr1788-alias-column-expression-cannot-throw-in-hybridsegmentpruner"
pr: 1788
pr_title: "Antalya 26.3 Hybrid: added support for segment pruning"
base: "antalya-26.3"
pr_state: "merged"
title: "ALIAS column expression cannot throw in HybridSegmentPruner constructor"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "hybrid"]
paths: ["src/Storages/StorageDistributed.cpp", "src/Storages/HybridSegmentPruner.cpp"]
settings: []
keywords: ["HybridSegmentPruner", "ALIAS column", "EPHEMERAL", "getKeyFromAST", "exception", "identity key"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1788#issuecomment-4460122631"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1788#issuecomment-4460368527"
decided_at: "2026-05-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1788: ALIAS column expression cannot throw in HybridSegmentPruner constructor

## Finding

The audit claimed that building the Hybrid identity key over `getColumns().getAll()` could make an ALIAS expression fail inside `KeyDescription::getKeyFromAST`, throwing from the `HybridSegmentPruner` constructor and breaking previously working SELECTs.

## Developer response

Only the column name and type reach `KeyDescription` (via `ColumnsDescription` built from a `NamesAndTypesList`), never the alias expression, so no exception path exists; the worst case was wasted analysis work. The switch to `getAllPhysical()` was done only as a cleanup.

## Quote

> An exception cannot happen in pruner's constructor, because the alias's expression never reaches `KeyDescription`, only the column's name and type do. The worse case scenario would be just wasted work, there wouldn't be any correction issue.

## Guidance for auditors

Do not claim ALIAS/EPHEMERAL columns can throw in `HybridSegmentPruner` construction: only names and types are passed to `KeyDescription::getKeyFromAST`.
