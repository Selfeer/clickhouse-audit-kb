---
id: "pr2489-legacy-json-retry-command-not-decoded-during-rolling-upgrade"
pr: 2489
pr_title: "Use Antalya protocol for `lock_object_storage_task_distribution_ms` instead of JSON"
base: "antalya-26.6"
pr_state: "merged"
title: "Legacy JSON retry command not decoded during rolling upgrade"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["swarm", "object-storage-cluster"]
paths: ["src/Disks/DiskObjectStorage/ObjectStorages/IObjectStorage.h"]
settings: ["lock_object_storage_task_distribution_ms"]
keywords: ["rolling upgrade", "retry_after_us", "Antalya protocol", "legacy JSON", "initiator", "backward compatibility"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2489#discussion_r4194386758"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2489#discussion_r4195059046"
decided_at: "2026-10-06"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2489: Legacy JSON retry command not decoded during rolling upgrade

## Finding

An upgraded worker paired with an older Antalya v2 initiator treats the legacy `{"retry_after_us":...}` path as an ordinary object key, so with the distribution lock and an imbalanced workload the worker tries to fetch that key and the query fails.

## Developer response

If the initiator is upgraded first and swarm nodes later, queries fall back to ignoring `lock_object_storage_task_distribution_ms`, which is considered sufficient compatibility.

## Quote

> If update initiator first and swarm nodes later, query fall back to behavior with ignoring `lock_object_storage_task_distribution_ms` setting. I think it is enough.

## Guidance for auditors

Do not flag lack of legacy JSON retry-command decoding for mixed-version swarms: the supported upgrade order is initiator first, which degrades to ignoring the setting.
