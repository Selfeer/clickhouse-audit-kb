---
id: "pr1847-ephemeral-commit-lock-child-would-block-removal-of-export-en"
pr: 1847
pr_title: "Export partition - Introduce commit lock"
base: "antalya-26.3"
pr_state: "merged"
title: "Ephemeral commit_lock child would block removal of export entry"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper", "replication"]
paths: []
settings: []
keywords: ["commit_lock", "ephemeral node", "ZNOTEMPTY", "entry_path", "export partition commit"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "il9ue"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1847#issuecomment-4581125520"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1847#issuecomment-4583112866"
decided_at: "2026-05-30"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1847: Ephemeral commit_lock child would block removal of export entry

## Finding

The reviewer claimed that because the ephemeral `commit_lock` is a child of `entry_path` and held until scope exit, a non-recursive `zk->remove(entry_path)` on the successful-commit path would fail with `ZNOTEMPTY`.

## Developer response

The commit path never removes the entry node; it only sets `entry_path/status` to COMPLETED or FAILED, so the child lock cannot cause `ZNOTEMPTY`.

## Quote

> commit path won't remove the entry, it will just set `entry_path/status` to completed or failed.

## Guidance for auditors

Do not flag `ZNOTEMPTY` risk from the export-partition `commit_lock` child node: the commit path only updates `status` and does not remove `entry_path`.
