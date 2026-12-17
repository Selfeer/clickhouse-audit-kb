---
id: "pr1575-iceberg-prefetch-uses-global-context-copy-instead-of-backgro"
pr: 1575
pr_title: "Antalya 26.1 Backport of #96191 - Introduce async prefetch and staleness for Iceberg metadata"
base: "antalya-26.1"
pr_state: "merged"
title: "Iceberg prefetch uses global context copy instead of background context"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "settings"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergMetadata.cpp"]
settings: ["iceberg_metadata_async_prefetch_period_ms"]
keywords: ["getBackgroundContext", "createCopy", "global context", "background profile", "prefetch"]
applies_to: ["antalya-26.1"]
finding_source: "description"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1575#issuecomment-4125130996"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1575#issuecomment-4125130996"
decided_at: "2026-03-25"
last_verified_at: null
followup: "https://github.com/ClickHouse/ClickHouse/pull/93905"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1575: Iceberg prefetch uses global context copy instead of background context

## Finding

The Iceberg metadata prefetcher uses `Context::createCopy(Context::getGlobalContextInstance())` instead of upstream's `getBackgroundContext()`, so the background settings profile and `is_background_operation` flag are not applied.

## Developer response

`getBackgroundContext()` does not exist on the branch yet; the call should be switched to upstream's code once upstream #93905 is backported.

## Quote

> We can (and should) change it to the upstream's code once upstream's #93905 is backported.

## Guidance for auditors

Do not flag the Iceberg prefetcher using a global context copy instead of `getBackgroundContext()` on antalya-26.1: it is a known deviation until upstream #93905 is backported.
