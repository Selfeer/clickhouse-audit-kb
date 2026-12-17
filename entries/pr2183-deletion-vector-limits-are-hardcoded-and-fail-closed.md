---
id: "pr2183-deletion-vector-limits-are-hardcoded-and-fail-closed"
pr: 2183
pr_title: "Iceberg deletion vector support (attempt #2)"
base: "antalya-26.6"
pr_state: "merged"
title: "Deletion vector limits are hardcoded and fail closed"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg", "cache"]
paths: []
settings: []
keywords: ["deletion vector", "ceiling", "fail-closed", "isEtagUsableAsCacheKey", "puffin footer"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2183"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2183"
decided_at: "2026-08-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2183: Deletion vector limits are hardcoded and fail closed

## Finding

Deletion vector reading uses hardcoded absolute ceilings (16 MiB footer, 2 GiB blob, etc.) instead of FormatSettings knobs, and skips the cache for weak or empty ETags.

## Developer response

These are intentional fail-closed product decisions: fixed ceilings aligned with Iceberg, strict footer binding, cache keys with full identity, cloned bitmaps, and no caching on unusable ETags.

## Quote

> Reviewers should treat these as product decisions, not accidental omissions: - **Absolute ceilings** (not FormatSettings knobs): footer payload (16 MiB), DV blob size (2 GiB, Iceberg-aligned)

## Guidance for auditors

Do not flag hardcoded deletion vector ceilings, strict footer binding or skipped caching on weak ETags; they are deliberate fail-closed choices.
