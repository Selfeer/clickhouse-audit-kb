---
id: "pr2074-iceberg-commit-cannot-recover-after-exported-source-parts-ar"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Iceberg commit cannot recover after exported source parts are cleaned up"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "iceberg", "replication"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["NO_SUCH_DATA_PART", "commit retry", "outdated parts", "representative partition values", "backoff", "getPartitionSourceBlockForIcebergCommit"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3645546876"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3661414919"
decided_at: "2026-07-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Iceberg commit cannot recover after exported source parts are cleaned up

## Finding

If an Iceberg catalog commit is retried long enough for exported parts to be merged and cleaned up, the lookup for a manifest-named part throws `NO_SUCH_DATA_PART`, and retrying can never succeed because the manifest stores only part names, not representative partition values.

## Developer response

The error is intentionally kept retryable so another replica that still has the parts can pick up the commit, and a backoff policy prevents wasting resources on repeated retries.

## Quote

> There is a backoff policy that prevents wasting rsources upon retries. We must keep it retryable so other replicas can pick it up.

## Guidance for auditors

Do not flag `NO_SUCH_DATA_PART` during export partition Iceberg commit as a permanent-failure bug; it is retryable by design so other replicas can commit, with backoff limiting cost.
