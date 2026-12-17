---
id: "pr2253-commit-retries-forever-after-manifest-listed-parts-are-clean"
pr: 2253
pr_title: "Export partition (Antalya 26.6) - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.6"
pr_state: "merged"
title: "Commit retries forever after manifest-listed parts are cleaned up"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "iceberg", "replication"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["old_parts_lifetime", "min/max index", "commit retry", "outdated parts", "representative partition values"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2253#discussion_r3844020625"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2253#discussion_r3846938721"
decided_at: "2026-08-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2253: Commit retries forever after manifest-listed parts are cleaned up

## Finding

When a replicated Iceberg export runs longer than `old_parts_lifetime`, all manifest-listed parts can become outdated and be removed, so every subsequent commit attempt finds an uninitialized min/max index and retries until timeout; the auditor asked to persist representative partition values at scheduling time.

## Developer response

The developer flatly rejected the claim; the same finding was rejected on the 26.3 version of this change (PR #2074), where the commit stays retryable so another replica can commit, with a backoff policy.

## Quote

> Not true

## Guidance for auditors

Do not re-raise 'persist representative partition values because exported parts may be cleaned before the Iceberg commit' on export partition PRs; the developer rejected it on both #2074 and #2253.
