---
id: "pr1330-export-partition-manifest-requires-query-id-key"
pr: 1330
pr_title: "Add query id to `system.part_log`, `system_exports` and `system.replicated_partition_exports`"
base: "antalya-25.8"
pr_state: "merged"
title: "Export partition manifest requires query_id key"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper", "system-tables"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h"]
settings: []
keywords: ["manifest", "query_id", "backward compatibility", "fromJsonString", "upgrade"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1330#discussion_r2717523641"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1330#discussion_r2717528402"
decided_at: "2026-01-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1330: Export partition manifest requires query_id key

## Finding

Manifest parsing now requires `query_id`, so manifests created by older versions throw on `getValue<String>("query_id")` and in-flight replicated exports cannot be resumed or inspected after upgrade.

## Developer response

The export partition feature is very experimental and unused, so breaking manifest changes are acceptable.

## Quote

> As always, I have to explain: this feature is still very experimental and not used at all. Completely fine to make breaking changes

## Guidance for auditors

Do not flag missing backward compatibility for `query_id` or other new keys in export partition manifests: breaking changes are accepted for this experimental feature.
