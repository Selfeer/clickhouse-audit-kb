---
id: "pr2134-timezone-exemption-propagates-through-nested-functions-in-pa"
pr: 2134
pr_title: "Export partition - check name and pos of columns in partition key."
base: "antalya-26.3"
pr_state: "merged"
title: "Timezone exemption propagates through nested functions in partition key"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["timezone exemption", "toDate", "toUnixTimestamp", "DateTime timezone mismatch", "allowlist"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2134#discussion_r3729935020"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2134#discussion_r3735270823"
decided_at: "2026-08-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2134: Timezone exemption propagates through nested functions in partition key

## Finding

For a partition key like `toUnixTimestamp(toDate(ts))`, the inherited timezone-invariant flag stays true while traversing `toDate`, so `ts` is never added to the timezone-check set and a source/destination timezone mismatch bypasses the guard.

## Developer response

The PR only adds name and position checks for partition-key columns; DateTime timezone handling problems exist but are not part of this change.

## Quote

> The comment isn't related to the current changes — yes, we have a problem with DateTime (and more), but I'm adding name and position checks for the column in the partition by expression.

## Guidance for auditors

Do not raise DateTime timezone-invariance allowlist issues against the partition-key name/position check PR; they are known, separate problems.
