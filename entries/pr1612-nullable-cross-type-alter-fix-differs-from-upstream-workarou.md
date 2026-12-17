---
id: "pr1612-nullable-cross-type-alter-fix-differs-from-upstream-workarou"
pr: 1612
pr_title: "25.8 Fix for #84770 backport - Fix Nullable(X)->Y cross-type ALTER MODIFY COLUMN"
base: "releases/25.8.16"
pr_state: "open"
title: "Nullable cross-type ALTER fix differs from upstream workaround"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["alter"]
paths: []
settings: ["use_variant_as_common_type"]
keywords: ["ALTER MODIFY COLUMN", "Nullable", "NO_COMMON_TYPE", "backport"]
applies_to: ["releases/25.8.16"]
finding_source: "description"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1612"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1612"
decided_at: "2026-04-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1612: Nullable cross-type ALTER fix differs from upstream workaround

## Finding

The fix for Nullable cross-type ALTER MODIFY COLUMN does not follow upstream ClickHouse#96790.

## Developer response

The upstream workaround relies on `use_variant_as_common_type=true`, which is not available on 24.8/25.8, so a different fix is required.

## Quote

> Upstream workaround ([ClickHouse#96790](https://github.com/ClickHouse/ClickHouse/pull/96790)) depends on `use_variant_as_common_type=true` which is not available on 24.8/25.8.

## Guidance for auditors

Do not flag that the 25.8 Nullable ALTER fix diverges from upstream #96790; that approach needs a setting not available on 25.8.
