---
id: "pr2409-storagemerge-keeps-use-column-identifier-as-action-node-name"
pr: 2409
pr_title: "Antalya 26.6: __aliasMarker refactoring to cover complex cases with ALIASes"
base: "antalya-26.6"
pr_state: "merged"
title: "StorageMerge keeps use_column_identifier_as_action_node_name=false for child ALIAS columns"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "commit"
components: ["analyzer", "merge-tree"]
paths: ["src/Storages/StorageMerge.cpp"]
settings: []
keywords: ["StorageMerge", "use_column_identifier_as_action_node_name", "ALIAS", "__aliasMarker", "PlannerActionsVisitor", "Merge table"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2409/commits/63e9fed077177b3a10365662137a671bdb1e6fde"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2409/commits/63e9fed077177b3a10365662137a671bdb1e6fde"
decided_at: "2026-09-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2409: StorageMerge keeps use_column_identifier_as_action_node_name=false for child ALIAS columns

## Finding

StorageMerge should set `use_column_identifier_as_action_node_name` to `true` so that an `ALIAS` column defined over another `ALIAS` resolves against the child stream instead of being expanded again by `PlannerActionsVisitor`.

## Developer response

The change to `true` (and a second StorageMerge change) was reverted because it was argued from cases that cannot occur: no column node with an expression reaches `PlannerActionsVisitor` on that path, so the setting does nothing while touching every Merge table with child ALIAS columns.

## Quote

> Both were argued from cases that cannot occur, and both sit in a path every `Merge` table with child `ALIAS` columns goes through. `use_column_identifier_as_action_node_name` goes back to `false`.

## Guidance for auditors

Do not flag `use_column_identifier_as_action_node_name = false` in StorageMerge as breaking nested ALIAS columns: setting it to `true` was tried and reverted as a no-op.
