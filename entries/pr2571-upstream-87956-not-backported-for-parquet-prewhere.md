---
id: "pr2571-upstream-87956-not-backported-for-parquet-prewhere"
pr: 2571
pr_title: "Antalya 25.8: Fix non-UInt8 PREWHERE filters in the Parquet v3 reader"
base: "antalya-25.8"
pr_state: "merged"
title: "Upstream #87956 not backported for Parquet PREWHERE"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["parquet", "formats"]
paths: []
settings: []
keywords: ["PREWHERE", "non-UInt8 filter", "Parquet v3", "getBool"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2571"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2571"
decided_at: "2026-10-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2571: Upstream #87956 not backported for Parquet PREWHERE

## Finding

The non-UInt8 PREWHERE fix for the Parquet v3 reader does not backport upstream #87956.

## Developer response

The upstream filter refactoring depends on numeric-filter conversion absent from 25.8, so `IColumn::getBool()` is used to keep the fix local.

## Quote

> did not backport it: its shared filter refactoring depends on numeric-filter conversion support absent from this branch. Use the existing IColumn::getBool() interface instead

## Guidance for auditors

Do not flag the antalya-25.8 Parquet PREWHERE fix for diverging from upstream #87956; the local `getBool()` approach was deliberate.
