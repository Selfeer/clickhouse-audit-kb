---
id: "pr2551-drop-flow-and-upstream-only-helpers-differ-in-external-paths"
pr: 2551
pr_title: "Antalya-26.8: Iceberg: support external paths in tables"
base: "antalya-26.8"
pr_state: "merged"
title: "Drop flow and upstream-only helpers differ in external paths port"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg"]
paths: []
settings: ["data_lake_delete_data_on_drop", "iceberg_delete_data_on_drop"]
keywords: ["external paths", "prepareForDrop", "drop", "upstream-only", "backport"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2551"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2551"
decided_at: "2026-10-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2551: Drop flow and upstream-only helpers differ in external paths port

## Finding

The port uses `prepareForDrop` + `drop(bool)` instead of upstream's `drop(ContextPtr)`, and omits upstream-only context such as masked URI helpers, foreign-namespace helpers, row lineage and `makeQueryConditionCacheKey`.

## Developer response

The branch already has the drop flow from the backport of PR 98670, and the omitted helpers depend on upstream code not on antalya-26.8.

## Quote

> Upstream-only context (masked URI helpers in `URI.cpp`, foreign-namespace helpers in `IcebergPath.cpp`, row-lineage code, `makeQueryConditionCacheKey`, `read_settings` in the position-delete transform) is not pulled in.

## Guidance for auditors

Do not flag the antalya-26.8 Iceberg external paths port for using `drop(bool)` or lacking upstream-only helpers; this was deliberate.
