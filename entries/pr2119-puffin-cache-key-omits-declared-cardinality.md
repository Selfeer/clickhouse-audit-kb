---
id: "pr2119-puffin-cache-key-omits-declared-cardinality"
pr: 2119
pr_title: "Iceberg deletion vector support"
base: "antalya-26.6"
pr_state: "closed"
title: "Puffin cache key omits declared cardinality"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg", "cache"]
paths: ["src/Storages/ObjectStorage/DataLakes/PuffinFilesCache.cpp"]
settings: []
keywords: ["PuffinFilesCacheKey", "expected_cardinality", "cache key", "deletion vector cache", "record_count"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2119#discussion_r3672389843"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2119#discussion_r3672506401"
decided_at: "2026-07-29"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2119: Puffin cache key omits declared cardinality

## Finding

`PuffinFilesCacheKey` uses path, ETag, slice and referenced data file but not the manifest `record_count`, so a second manifest declaring a different cardinality for the same blob gets the cached bitmap without its cardinality check.

## Developer response

A cache entry is created only after an uncached load whose bitmap cardinality exactly matches the declaration, and the same path/ETag/slice means the same bytes, so a later hit returns the correct on-disk bitmap; the only loss is detection of inconsistent metadata, not wrong query results. Left as is for this PR.

## Quote

> It is not a silent wrong-bitmap / wrong-answer bug for consistent Iceberg tables. Prefer to leave the key as-is for this PR

## Guidance for auditors

Do not flag the Puffin files cache key lacking expected cardinality as a wrong-result bug; cached bitmaps are always validated on first load and match the on-disk blob.
