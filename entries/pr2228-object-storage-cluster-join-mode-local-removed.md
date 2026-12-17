---
id: "pr2228-object-storage-cluster-join-mode-local-removed"
pr: 2228
pr_title: "Remove object_storage_cluster_join_mode=local"
base: "antalya-26.6"
pr_state: "merged"
title: "object_storage_cluster_join_mode=local removed"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["object-storage-cluster", "settings"]
paths: []
settings: ["object_storage_cluster_join_mode"]
keywords: ["join mode", "local", "allow", "legacy setting"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2228"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2228"
decided_at: "2026-10-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2228: object_storage_cluster_join_mode=local removed

## Finding

The `local` value of `object_storage_cluster_join_mode` was removed.

## Developer response

`local` is legacy and behaves the same as `allow` after upstream changes.

## Quote

> 'local' is a legacy setting, behavior is the same as 'allow' after changes in upstream.

## Guidance for auditors

Do not flag the removal of `object_storage_cluster_join_mode=local`; it was equivalent to `allow`.
