---
id: "pr1618-kill-export-partition-can-be-overwritten-to-completed-by-rac"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "KILL EXPORT PARTITION can be overwritten to COMPLETED by racing commit"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp", "src/Storages/StorageReplicatedMergeTree.cpp"]
settings: []
keywords: ["KILL EXPORT PARTITION", "KILLED", "COMPLETED", "race", "trySet", "state machine"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269318321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4309746358"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: KILL EXPORT PARTITION can be overwritten to COMPLETED by racing commit

## Finding

Kill uses a version-checked CAS from PENDING to KILLED, while commit uses an unconditional `trySet(..., -1)` to COMPLETED, so a commit racing with KILL can make the state go PENDING -> KILLED -> COMPLETED.

## Developer response

The race was already discussed repeatedly with the team and accepted: if the commit already happened, reporting COMPLETED is acceptable.

## Quote

> We have already discussed this 100 times, not an issue

## Guidance for auditors

Do not report KILLED being overwritten by COMPLETED when KILL EXPORT PARTITION races an in-flight commit; this is a known, accepted behavior.
