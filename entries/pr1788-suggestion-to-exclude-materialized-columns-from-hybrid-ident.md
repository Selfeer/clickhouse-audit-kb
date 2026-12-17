---
id: "pr1788-suggestion-to-exclude-materialized-columns-from-hybrid-ident"
pr: 1788
pr_title: "Antalya 26.3 Hybrid: added support for segment pruning"
base: "antalya-26.3"
pr_state: "merged"
title: "Suggestion to exclude MATERIALIZED columns from Hybrid identity key"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed", "hybrid"]
paths: ["src/Storages/StorageDistributed.cpp", "src/Storages/HybridSegmentPruner.cpp"]
settings: []
keywords: ["HybridSegmentPruner", "MATERIALIZED", "identity key", "getAllPhysical", "segment pruning"]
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

# PR #1788: Suggestion to exclude MATERIALIZED columns from Hybrid identity key

## Finding

The audit suggested that, besides dropping ALIAS/EPHEMERAL columns, `HybridSegmentPruner` should also drop MATERIALIZED columns with non-trivial expressions from the identity key built in `StorageDistributed::computeHybridPruningVerdict`.

## Developer response

MATERIALIZED columns are physically stored; their expression only runs at INSERT time. On the read path they behave like ordinary columns and user filters can reference them directly, so excluding them would lose valid pruning.

## Quote

> MATERIALIZED columns are physically stored. The expression only runs at INSERT to populate the stored value. From the read path's perspective they're the same as ordinary columns, and the user's filter can reference them directly. Excluding them would be wrong.

## Guidance for auditors

Do not suggest excluding MATERIALIZED columns from the Hybrid segment-pruning identity key: they are physical columns and `getAllPhysical()` correctly keeps them.
