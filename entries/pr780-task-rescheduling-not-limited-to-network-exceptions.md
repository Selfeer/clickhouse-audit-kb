---
id: "pr780-task-rescheduling-not-limited-to-network-exceptions"
pr: 780
pr_title: "Restart cluster tasks on connection lost"
base: "antalya-25.6.5"
pr_state: "merged"
title: "Task rescheduling not limited to network exceptions"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["swarm", "object-storage-cluster"]
paths: ["src/QueryPipeline/RemoteQueryExecutorReadContext.cpp"]
settings: []
keywords: ["connection lost", "reschedule task", "network exception", "replica error", "retry"]
applies_to: ["antalya-25.6.5"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/780#discussion_r2101043193"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/780#discussion_r2102225844"
decided_at: "2025-05-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #780: Task rescheduling not limited to network exceptions

## Finding

Cluster task restart should catch only network-related exceptions, not every exception from a replica.

## Developer response

Non-network errors such as corrupted data would hit any replica with the same data, so rescheduling them is pointless. Specific exceptions can be added once concrete cases are known.

## Quote

> It replica sent an exception because data corrupted (it may be unpredictable error), other replica with the same data gets the same error. May be possible to reschedule task with some specific exceptions, but need to know this specific cases.

## Guidance for auditors

Do not flag that only connection-loss errors trigger rescheduling of swarm/cluster tasks: other replica errors are deliberately not retried on another node.
