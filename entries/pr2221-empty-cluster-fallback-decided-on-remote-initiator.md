---
id: "pr2221-empty-cluster-fallback-decided-on-remote-initiator"
pr: 2221
pr_title: "Antalya 26.6: Allow empty object storage cluster"
base: "antalya-26.6"
pr_state: "merged"
title: "Empty-cluster fallback decided on remote initiator"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["object-storage-cluster", "swarm"]
paths: []
settings: ["object_storage_remote_initiator", "object_storage_remote_initiator_cluster", "object_storage_cluster"]
keywords: ["empty cluster", "fallback", "remote initiator", "object_storage_cluster"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2221"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2221"
decided_at: "2026-10-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2221: Empty-cluster fallback decided on remote initiator

## Finding

With `object_storage_remote_initiator=1`, the local node does not decide whether to fall back when `object_storage_cluster` is empty or unknown.

## Developer response

The cluster may be unknown on the local node, so the fallback decision must be made on the remote initiator.

## Quote

> decision about falling back must be made on remote initiator, on local node `object_storage_cluster` can be unknown.

## Guidance for auditors

Do not flag that the local node skips the empty-cluster fallback check with a remote initiator; the remote initiator owns that decision.
