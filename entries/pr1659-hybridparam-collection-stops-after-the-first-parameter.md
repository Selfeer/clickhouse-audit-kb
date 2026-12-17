---
id: "pr1659-hybridparam-collection-stops-after-the-first-parameter"
pr: 1659
pr_title: "Antalya 26.1 - Add ALTER TABLE MODIFY SETTING support for Hybrid watermarks "
base: "antalya-26.1"
pr_state: "merged"
title: "hybridParam collection stops after the first parameter"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["distributed", "hybrid", "alter"]
paths: ["src/Storages/StorageDistributed.cpp"]
settings: []
keywords: ["hybridParam", "watermark", "recursive walk", "early return", "Hybrid"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1659#discussion_r3101489267"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1659#discussion_r3122527162"
decided_at: "2026-04-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1659: hybridParam collection stops after the first parameter

## Finding

The recursive `walk` returns after it finds a `hybridParam`, so a predicate with several `hybridParam` calls collects only the first one.

## Developer response

The `return` only exits the current recursive call. The parent loop still visits the siblings, so every `hybridParam` in the predicate is collected. Nested `hybridParam(hybridParam(...))` is impossible.

## Quote

> `return` here exits the current recursive invocation of `walk`, not the whole traversal, and the siblings will be visited by the parent's loop.

## Guidance for auditors

Do not report that Hybrid watermark collection misses all but the first `hybridParam`: the early return is per recursion level.
