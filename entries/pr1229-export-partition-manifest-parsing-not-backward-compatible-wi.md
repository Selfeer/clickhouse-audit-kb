---
id: "pr1229-export-partition-manifest-parsing-not-backward-compatible-wi"
pr: 1229
pr_title: "split large parquet files on part export, preserve entire settings object in part export"
base: "antalya-25.8"
pr_state: "merged"
title: "Export partition manifest parsing not backward compatible with new fields"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h"]
settings: []
keywords: ["manifest", "backward compatibility", "fromJsonString", "paths_in_destination", "max_bytes_per_file", "upgrade"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1229#discussion_r2627300040"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1229#discussion_r2627308396"
decided_at: "2025-12-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1229: Export partition manifest parsing not backward compatible with new fields

## Finding

`fromJsonString` now requires `max_bytes_per_file`, `max_rows_per_file` and a `paths_in_destination` array, so ZooKeeper manifests written by earlier versions (with `path_in_destination` string) throw or crash after upgrade and pending exports never commit.

## Developer response

Nobody uses export partition yet, and even if they did, old ZooKeeper entries would have expired unless an unusually large TTL was set. The reviewer dismissed the repeated legacy-entry variant the same way.

## Quote

> Nobody is using the export partition feature for now, and even if they were, the zookeeper entries would have expired (unless a big TTL was set, which I doubt)

## Guidance for auditors

Do not flag missing defaults for new export partition manifest fields (`max_bytes_per_file`, `paths_in_destination`, etc.): the feature has no users and old Keeper entries expire.
