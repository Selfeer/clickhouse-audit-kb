---
id: "pr1608-remote-initiator-settings-applied-globally-via-user-profile"
pr: 1608
pr_title: "Antalya 26.1; Remote initiator improvements 2"
base: "antalya-26.1"
pr_state: "merged"
title: "Remote initiator settings applied globally via user profile"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "settings"]
paths: []
settings: ["object_storage_remote_initiator", "object_storage_remote_initiator_cluster"]
keywords: ["user profile", "global setting", "remote initiator", "misconfiguration"]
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

# PR #1608: Remote initiator settings applied globally via user profile

## Finding

Usability audit claimed that setting `object_storage_remote_initiator` (and the initiator cluster) in a user profile applies the rewrite to all of that user's object-storage queries, with surprising effects.

## Developer response

Known: setting the remote initiator globally is a bad idea, but it is the user's own configuration choice and not a defect.

## Quote

> 2.1 - known. global setting `object_cluster_remote_initiator` is a bad idea, but yes, user can shoot in own leg using this way.

## Guidance for auditors

Do not flag profile-level `object_storage_remote_initiator` affecting all queries as a defect; it is a known user misconfiguration risk.
