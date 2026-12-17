---
id: "pr1490-export-partition-manifest-requires-filename-pattern-key"
pr: 1490
pr_title: "add setting to define filename pattern for part exports"
base: "antalya-26.1"
pr_state: "merged"
title: "Export partition manifest requires filename_pattern key"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "export-part", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h"]
settings: []
keywords: ["manifest", "filename_pattern", "backward compatibility", "fromJsonString", "upgrade"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1490#discussion_r2905545136"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1490#discussion_r2906783060"
decided_at: "2026-03-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1490: Export partition manifest requires filename_pattern key

## Finding

Deserialization now requires `filename_pattern` unconditionally, so older `exports/.../metadata.json` manifests throw in `fromJsonString` after upgrade, breaking in-flight export management and cancellation.

## Developer response

The export feature has no users yet, so backward-incompatible manifest changes are acceptable.

## Quote

> Nobody is using this feature yet, it is ok to introduce backwards incompatible changes like this. We literally have 0 users so far.

## Guidance for auditors

Do not flag missing backward compatibility for `filename_pattern` in export partition manifests: breaking manifest changes are accepted while the feature has no users.
