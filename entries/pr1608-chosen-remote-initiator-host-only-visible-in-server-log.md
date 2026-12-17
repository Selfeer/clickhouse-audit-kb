---
id: "pr1608-chosen-remote-initiator-host-only-visible-in-server-log"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Chosen remote initiator host only visible in server log"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "system-tables"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_remote_initiator_cluster"]
keywords: ["observability", "query_log", "chosen host", "remote initiator", "random replica"]
applies_to: ["antalya-26.1"]
finding_source: "qa-review"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4305350174"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1608#issuecomment-4305605108"
decided_at: "2026-04-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1608: Chosen remote initiator host only visible in server log

## Finding

Usability audit claimed the randomly chosen remote initiator host is only logged via `LOG_INFO("Choose remote initiator ...")` and not exposed in `system.query_log`, `system.processes`, or the client response.

## Developer response

There is no other suitable place for this information, and the behavior matches the `cluster` function, which also silently picks a random replica per shard.

## Quote

> I can't find other place except logs where to put this information. But for example `cluster` function chooses random replica for each shard, so this 'silent' behavior is not unique.

## Guidance for auditors

Do not flag the remote initiator host choice being visible only in server logs; it matches how the `cluster` function silently picks replicas.
