---
id: "pr1388-completed-status-write-can-overwrite-concurrent-kill-export"
pr: 1388
pr_title: "Antalya 26.1 - Forward port of export part and partition"
base: "antalya-26.1"
pr_state: "merged"
title: "COMPLETED status write can overwrite concurrent KILL EXPORT PARTITION"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["KILL EXPORT PARTITION", "race", "COMPLETED", "KILLED", "version -1", "commit"]
applies_to: ["antalya-26.1"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1388#discussion_r2788206569"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1388#discussion_r2789952146"
decided_at: "2026-02-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1388: COMPLETED status write can overwrite concurrent KILL EXPORT PARTITION

## Finding

After committing destination files the code writes `COMPLETED` with version `-1`, so a concurrent `KILL EXPORT PARTITION` that already set `KILLED` can be overwritten and the export finalized anyway.

## Developer response

The PR is only a forward port; the race is not addressed there and is left for PR #1177 or later work.

## Quote

> This is just a port, I don't want to address this right now. Perhaps in https://github.com/Altinity/ClickHouse/pull/1177 or later work.

## Guidance for auditors

Do not raise the KILL vs COMPLETED status race against forward-port PRs of export partition; it is a known issue deferred to follow-up work (see PR #1177).
