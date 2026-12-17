---
id: "pr1575-prefetch-calls-getmanifestfile-instead-of-getmanifestfileent"
pr: 1575
pr_title: "Antalya 26.1 Backport of #96191 - Introduce async prefetch and staleness for Iceberg metadata"
base: "antalya-26.1"
pr_state: "merged"
title: "Prefetch calls getManifestFile instead of getManifestFileEntriesHandle"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "cache"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergMetadata.cpp"]
settings: []
keywords: ["getManifestFileEntriesHandle", "getManifestFile", "ManifestFileIterator", "cache warming", "prefetch"]
applies_to: ["antalya-26.1"]
finding_source: "description"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1575#issuecomment-4125130996"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1575#issuecomment-4125130996"
decided_at: "2026-03-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1575: Prefetch calls getManifestFile instead of getManifestFileEntriesHandle

## Finding

The backport replaces upstream's `getManifestFileEntriesHandle(...)` with `Iceberg::getManifestFile(...)` in the prefetch loop and does not drain a `ManifestFileIterator`.

## Developer response

Antalya still uses the older `ManifestFileContent` model without the iterator API; the loop only warms the cache and discards the result, and both functions download and cache the manifest.

## Quote

> The entire purpose of this loop is cache warming — the return value `manifest_file_ptr` is immediately discarded. ... Both `getManifestFileEntriesHandle` and `Iceberg::getManifestFile` achieve exactly this

## Guidance for auditors

Do not flag the use of `Iceberg::getManifestFile` instead of `getManifestFileEntriesHandle` in the Iceberg prefetcher: it is an equivalent cache-warming call for the pre-iterator manifest API.
