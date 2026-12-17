---
id: "pr1844-planner-header-conversion-falls-back-to-positional-matching"
pr: 1844
pr_title: "__aliasMarker refactoring to cover complex cases with ALIASes (antalya-26.3)"
base: "antalya-26.3"
pr_state: "closed"
title: "Planner header conversion falls back to positional matching"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["analyzer", "distributed"]
paths: []
settings: []
keywords: ["makeConvertingActionsPreferNameThenPosition", "position fallback", "MatchColumnsMode", "__aliasMarker", "header conversion", "StorageMerge"]
applies_to: ["antalya-26.3"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1844/commits/e7ae5150b045f9d943c49f73431a759aec34558a"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/1844/commits/e7ae5150b045f9d943c49f73431a759aec34558a"
decided_at: "2026-05-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1844: Planner header conversion falls back to positional matching

## Finding

`makeConvertingActionsPreferNameThenPosition` falls back to matching columns by position when name matching fails, which could silently pair the wrong columns, and the fallback is only logged at TRACE.

## Developer response

Positional fallback is restricted to `THERE_IS_NO_COLUMN` / `NUMBER_OF_COLUMNS_DOESNT_MATCH`, the cases name matching cannot handle (e.g. remote aggregate-state columns matched by ordinal); other errors are rethrown. The fallback is load-bearing for normal distributed aggregation and common, hence TRACE.

## Quote

> only fall back to positional matching for THERE_IS_NO_COLUMN / NUMBER_OF_COLUMNS_DOESNT_MATCH (the cases name matching legitimately cannot handle, e.g. a remote aggregate-state column matched by ordinal)

## Guidance for auditors

Do not flag the name-then-position header conversion fallback or its TRACE log level as masking errors: it is limited to the two unmatched-name error classes and is an expected path for distributed aggregation.
