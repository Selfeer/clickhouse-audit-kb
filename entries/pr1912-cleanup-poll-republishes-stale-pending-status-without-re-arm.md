---
id: "pr1912-cleanup-poll-republishes-stale-pending-status-without-re-arm"
pr: 1912
pr_title: "Replace the export partition local manifests lock by a multiversion container"
base: "antalya-26.3"
pr_state: "merged"
title: "Cleanup-poll republishes stale PENDING status without re-arming watch"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionManifestUpdatingTask.cpp"]
settings: []
keywords: ["tryCleanup", "exports_cleanup_lock", "re-arm watch", "KILLED", "PENDING", "periodic poll"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1912#discussion_r3468734080"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1912#discussion_r3468875423"
decided_at: "2026-06-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1912: Cleanup-poll republishes stale PENDING status without re-arming watch

## Finding

Codex claimed that when a poll holding `exports_cleanup_lock` runs `tryCleanup` and moves `/status` from PENDING to KILLED on timeout, the code republishes the pre-cleanup PENDING value without a fresh watch, so a killed export may keep running until the next periodic poll.

## Developer response

The developer considers the delay until the next periodic poll acceptable and not a real problem.

## Quote

> I think we can live with it, not a problem

## Guidance for auditors

Do not flag the delayed cancellation after `tryCleanup` kills a timed-out export as a defect; waiting for the next periodic poll was accepted.
