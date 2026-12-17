---
id: "pr1405-list-objects-cache-key-not-scoped-to-credentials"
pr: 1405
pr_title: "Antalya 26.1 - Forward port of list objects cache #1040"
base: "antalya-26.1"
pr_state: "merged"
title: "List objects cache key not scoped to credentials"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["cache", "s3", "azure"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageSource.cpp", "src/Storages/Cache/ObjectStorageListObjectsCache.cpp"]
settings: ["use_object_storage_list_objects_cache"]
keywords: ["list objects cache", "cache key", "credentials", "cross-tenant", "ListObjects", "authorization"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1405#discussion_r2807796913"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1405#discussion_r2810347894"
decided_at: "2026-02-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1405: List objects cache key not scoped to credentials

## Finding

The list-objects cache key is built only from description/bucket/prefix (endpoint-based), so sessions with different object-store credentials share cached listings, leaking object names and causing reads of objects the current credentials cannot access.

## Developer response

This was discussed earlier when the cache was designed and the team concluded that sharing entries across credentials is acceptable.

## Quote

> IIRC, we did discuss this and came to the conclusion it was ok.

## Guidance for auditors

Do not flag the ListObjects cache key lacking credential/user identity: this was discussed and accepted by design.
