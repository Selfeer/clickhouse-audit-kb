---
id: "pr1608-misleading-error-when-object-storage-remote-initiator-set-wi"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Misleading error when object_storage_remote_initiator set without cluster"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "settings"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_remote_initiator", "object_storage_remote_initiator_cluster", "object_storage_cluster"]
keywords: ["remote initiator", "error message", "misleading", "object_storage_cluster"]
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

# PR #1608: Misleading error when object_storage_remote_initiator set without cluster

## Finding

Usability audit claimed the error `Setting 'object_storage_remote_initiator' can be used only with 'object_storage_remote_initiator_cluster' or 'object_storage_cluster'` is misleading because following the `object_storage_cluster` hint leads to a different code path.

## Developer response

The author stated the message and behavior are known and expected.

## Quote

> 1.1 - known, expected.

## Guidance for auditors

Do not flag the `object_storage_remote_initiator` error message mentioning `object_storage_cluster` as misleading; it is intended.
