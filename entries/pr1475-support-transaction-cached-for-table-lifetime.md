---
id: "pr1475-support-transaction-cached-for-table-lifetime"
pr: 1475
pr_title: "Antalya 25.8 backports of #88490 and #89999"
base: "antalya-25.8"
pr_state: "merged"
title: "support_transaction cached for table lifetime"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["merge-tree"]
paths: ["src/Storages/StorageMergeTree.h"]
settings: []
keywords: ["support_transaction", "supportsTransactions", "storage_policy", "MODIFY SETTING", "backport"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1475#discussion_r2882698765"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1475#discussion_r2883021523"
decided_at: "2026-03-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1475: support_transaction cached for table lifetime

## Finding

`support_transaction` is a `const bool` computed in the `StorageMergeTree` constructor, so after `ALTER ... MODIFY SETTING disk/storage_policy` `supportsTransactions()` can return a stale value that no longer matches disk capabilities.

## Developer response

Acknowledged as a valid point, but the PR is a backport of upstream changes and the developer does not want to diverge from upstream by fixing it there.

## Quote

> Good point, but don't want to fix it in backport.

## Guidance for auditors

Do not demand a fix for the constructor-cached `support_transaction` flag in backport PRs: it mirrors upstream code and is out of scope for a backport.
