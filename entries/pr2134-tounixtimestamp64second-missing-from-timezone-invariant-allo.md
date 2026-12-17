---
id: "pr2134-tounixtimestamp64second-missing-from-timezone-invariant-allo"
pr: 2134
pr_title: "Export partition - check name and pos of columns in partition key."
base: "antalya-26.3"
pr_state: "merged"
title: "`toUnixTimestamp64Second` missing from timezone-invariant allowlist"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["toUnixTimestamp64Second", "timezone allowlist", "DateTime64", "BAD_ARGUMENTS", "timezone check"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2134#discussion_r3729935034"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2134#discussion_r3735270083"
decided_at: "2026-08-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2134: `toUnixTimestamp64Second` missing from timezone-invariant allowlist

## Finding

`toUnixTimestamp64Second` is omitted from the timezone-invariant function allowlist although it is timezone-independent like the milli/micro/nano variants, so valid exports with differing `DateTime64` timezones are rejected with `BAD_ARGUMENTS`.

## Developer response

The PR only adds name and position checks for partition-key columns; the timezone allowlist is unrelated to this change.

## Quote

> The comment isn't related to the current changes — yes, we have a problem with DateTime (and more), but I'm adding name and position checks for the column in the partition by expression.

## Guidance for auditors

Do not raise timezone allowlist omissions such as `toUnixTimestamp64Second` against the partition-key name/position check PR.
