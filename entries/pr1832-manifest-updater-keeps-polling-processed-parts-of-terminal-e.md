---
id: "pr1832-manifest-updater-keeps-polling-processed-parts-of-terminal-e"
pr: 1832
pr_title: "Add commit info to partition exports table"
base: "antalya-26.3"
pr_state: "merged"
title: "Manifest updater keeps polling processed parts of terminal exports"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper", "system-tables"]
paths: ["src/Storages/MergeTree/ExportPartitionManifestUpdatingTask.cpp"]
settings: []
keywords: ["processed parts", "terminal state", "Keeper reads", "manifest updater poll", "replicated_partition_exports"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1832#discussion_r3570550134"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1832#discussion_r3571148182"
decided_at: "2026-07-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1832: Manifest updater keeps polling processed parts of terminal exports

## Finding

Codex claimed that for entries already COMPLETED/FAILED/KILLED, the manifest updater still lists `/processed` and batch-gets every processed part on each poll, causing O(total processed parts) Keeper reads indefinitely for historical exports.

## Developer response

The developer chose not to implement this Keeper-read optimization for now.

## Quote

> I opt for ignoring this optimization for now

## Guidance for auditors

Do not report repeated `/processed` Keeper reads for terminal partition-export entries as a defect; skipping them was a deliberately declined optimization.
