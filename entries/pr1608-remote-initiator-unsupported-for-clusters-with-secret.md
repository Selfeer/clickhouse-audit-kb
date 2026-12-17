---
id: "pr1608-remote-initiator-unsupported-for-clusters-with-secret"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Remote initiator unsupported for clusters with secret"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_remote_initiator_cluster"]
keywords: ["cluster secret", "remote function", "NOT_IMPLEMENTED", "remote initiator", "convertToRemote"]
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

# PR #1608: Remote initiator unsupported for clusters with secret

## Finding

Usability audit claimed `object_storage_remote_initiator_cluster` pointing at a cluster with `<secret>` fails only at runtime with `Can't convert query to remote when cluster uses secret` (NOT_IMPLEMENTED), ruling out secured clusters without warning.

## Developer response

This is a known limitation: the remote initiator is implemented via the `remote` table function, which currently cannot work with cluster secrets.

## Quote

> 1.3 - known. Initiator is created with `remote` function, this function can't work with secrets now.

## Guidance for auditors

Do not flag the NOT_IMPLEMENTED error for secret-secured clusters in remote initiator mode; it is a known limitation of the `remote` function.
