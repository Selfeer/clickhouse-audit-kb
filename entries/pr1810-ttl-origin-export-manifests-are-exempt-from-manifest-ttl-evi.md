---
id: "pr1810-ttl-origin-export-manifests-are-exempt-from-manifest-ttl-evi"
pr: 1810
pr_title: "Antalya-26.3 Added support for TTL EXPORT"
base: "antalya-26.3"
pr_state: "closed"
title: "TTL-origin export manifests are exempt from manifest TTL eviction"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["export-partition", "ttl", "keeper"]
paths: []
settings: ["export_merge_tree_partition_mark_as_ttl"]
keywords: ["export_origin", "TTL EXPORT", "manifest eviction", "replicated_partition_exports", "ttl manifest"]
applies_to: ["antalya-26.3"]
finding_source: "commit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1810/commits/0664ab8bfa5867d5594040796b84cf8ed71b88cb"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1810/commits/0664ab8bfa5867d5594040796b84cf8ed71b88cb"
decided_at: "2026-05-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1810: TTL-origin export manifests are exempt from manifest TTL eviction

## Finding

Partition export manifests with `export_origin = ttl` are never removed by the background manifest-TTL cleanup, unlike `alter`-origin manifests.

## Developer response

TTL-origin manifests are owned by the TTL export scheduler (at most one per source/destination pair), so they are deliberately skipped by manifest-TTL eviction.

## Quote

> `ttl`-origin manifests are skipped by manifest-TTL eviction

## Guidance for auditors

Do not flag ttl-origin partition export manifests surviving manifest TTL cleanup as a leak: they are excluded on purpose.
