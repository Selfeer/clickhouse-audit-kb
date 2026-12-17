---
id: "pr780-lost-replica-tasks-are-not-rescheduled-after-partial-results"
pr: 780
pr_title: "Restart cluster tasks on connection lost"
base: "antalya-25.6.5"
pr_state: "merged"
title: "Lost replica tasks are not rescheduled after partial results"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["object-storage-cluster", "swarm"]
paths: ["src/Storages/ObjectStorage/StorageObjectStorageStableTaskDistributor.cpp"]
settings: []
keywords: ["connection lost", "replica lost", "reschedule", "processed_files", "partial result", "task distributor"]
applies_to: ["antalya-25.6.5"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/780#pullrequestreview-2862105907"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/780#issuecomment-2909349746"
decided_at: "2025-05-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #780: Lost replica tasks are not rescheduled after partial results

## Finding

A replica marked lost is never reconnected in the query, and its files are not rescheduled once it has returned partial data; `processed_files` in `StorageObjectStorageStableTaskDistributor` is not updated per completed file.

## Developer response

Each replica processes several files in parallel (4 by default) and partial responses carry no source-file information, so data already merged into the response cannot be separated per file. Tasks can therefore only be rescheduled when the initiator received nothing from that replica, and the replica is not reused in the same query.

## Quote

> We can reschedule task only when initiator did not get any parts of data, because this parts are merged into response, and now impossible to "unmerge" them back

## Guidance for auditors

Do not flag cluster task restart for not rescheduling files of a replica that already returned partial data: that is impossible because partial responses are not attributable to files.
