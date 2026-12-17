---
id: "pr1984-export-merge-tree-partition-max-retries-removed"
pr: 1984
pr_title: "Partition export per part local backoff policy"
base: "antalya-26.3"
pr_state: "merged"
title: "export_merge_tree_partition_max_retries removed"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["export-partition", "settings"]
paths: []
settings: ["export_merge_tree_partition_max_retries"]
keywords: ["max retries", "backoff", "task timeout", "retryable errors"]
applies_to: ["antalya-26.3"]
finding_source: "description"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1984"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1984"
decided_at: "2026-07-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1984: export_merge_tree_partition_max_retries removed

## Finding

The `export_merge_tree_partition_max_retries` setting was removed, so retries are bounded only by the task timeout.

## Developer response

A retry count conflicts with the local backoff policy; the task timeout bounds retries and errors are classified so non-retryable ones fail immediately.

## Quote

> Removes `export_merge_tree_partition_max_retries` as it would conflict with a local backoff policy implementation. We already have a task time out anyways.

## Guidance for auditors

Do not flag the removal of `export_merge_tree_partition_max_retries`; retries are bounded by the task timeout and error classification.
