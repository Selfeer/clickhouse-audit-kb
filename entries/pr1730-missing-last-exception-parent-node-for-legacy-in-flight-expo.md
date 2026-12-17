---
id: "pr1730-missing-last-exception-parent-node-for-legacy-in-flight-expo"
pr: 1730
pr_title: "improve observability over exceptions"
base: "antalya-26.3"
pr_state: "merged"
title: "Missing last_exception parent node for legacy in-flight exports"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["last_exception", "exceptions_per_replica", "ZNONODE", "legacy exports", "upgrade", "appendExceptionOps"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1730#discussion_r3185290598"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1730#discussion_r3252547726"
decided_at: "2026-05-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1730: Missing last_exception parent node for legacy in-flight exports

## Finding

For exports created before this change, ZooKeeper has `exceptions_per_replica` but not `last_exception`, so `appendExceptionOps` creating `last_exception/<replica>` fails with ZNONODE and aborts failure-handling multis, leaving legacy tasks stuck PENDING.

## Developer response

As with earlier export partition reviews, upgrade compatibility for in-flight exports of this experimental feature is not a concern.

## Quote

> as previously, I don't think we actually care about it?

## Guidance for auditors

Do not flag ZooKeeper layout incompatibilities for in-flight export partition tasks across upgrades; backward compatibility is not required for this experimental feature.
