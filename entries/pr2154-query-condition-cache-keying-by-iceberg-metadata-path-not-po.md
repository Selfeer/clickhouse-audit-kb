---
id: "pr2154-query-condition-cache-keying-by-iceberg-metadata-path-not-po"
pr: 2154
pr_title: "Antalya 26.6: Iceberg: support external paths in tables"
base: "antalya-26.6"
pr_state: "merged"
title: "Query condition cache keying by Iceberg metadata path not ported"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg", "query-cache"]
paths: []
settings: []
keywords: ["query condition cache", "makeQueryConditionCacheKey", "external paths", "ETag"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2154"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2154"
decided_at: "2026-08-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2154: Query condition cache keying by Iceberg metadata path not ported

## Finding

The external paths port lacks query-condition-cache keying by Iceberg metadata path (`makeQueryConditionCacheKey`, `getIdentifierForPath` overloads).

## Developer response

That part depends on upstream query-condition-cache/ETag work not present on antalya-26.6, so it was dropped.

## Quote

> query-condition-cache keying by the Iceberg metadata path (makeQueryConditionCacheKey, ObjectInfo::getIdentifier(bool)/getIdentifierForPath(path, bool) overloads) — depends on upstream query-condition-cache/ETag work not on antalya-26.6

## Guidance for auditors

Do not flag missing `makeQueryConditionCacheKey` in the antalya-26.6 Iceberg external paths port; it depends on absent upstream work.
