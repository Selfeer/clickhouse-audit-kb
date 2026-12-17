---
id: "pr1405-global-list-objects-cache-enables-cross-credential-list-resu"
pr: 1405
pr_title: "Antalya 26.1 - Forward port of list objects cache #1040"
base: "antalya-26.1"
pr_state: "merged"
title: "Global list objects cache enables cross-credential list result reuse"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["cache", "s3", "rbac"]
paths: ["src/Storages/Cache/ObjectStorageListObjectsCache.cpp", "src/Storages/ObjectStorage/StorageObjectStorageSource.cpp"]
settings: ["use_object_storage_list_objects_cache"]
keywords: ["list objects cache", "KeyHasher", "credential scope", "authorization bypass", "tenant isolation"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1405#issuecomment-4008066658"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1405#issuecomment-4008100263"
decided_at: "2026-03-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1405: Global list objects cache enables cross-credential list result reuse

## Finding

AI audit rated High: `ObjectStorageListObjectsCache::Key` equality/hash omit principal or credential scope, so a privileged user's cached listing can be served to a less privileged user, bypassing backend ListObjects authorization.

## Developer response

The credential-scoping question was discussed extensively when the feature was built and the conclusion was that the current key design is fine.

## Quote

> We have discussed this extensively in the past, and the conclusion was that it was fine this way

## Guidance for auditors

Do not report the ListObjects cache as a cross-user authorization bypass because its key lacks credentials: the design was deliberately accepted.
