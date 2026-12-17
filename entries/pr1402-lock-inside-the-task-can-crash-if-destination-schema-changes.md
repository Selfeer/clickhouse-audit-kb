---
id: "pr1402-lock-inside-the-task-can-crash-if-destination-schema-changes"
pr: 1402
pr_title: "Improvements to partition export"
base: "antalya-26.1"
pr_state: "merged"
title: "lock_inside_the_task can crash if destination schema changes"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "description"
components: ["export-partition"]
paths: []
settings: ["lock_inside_the_task"]
keywords: ["lock_inside_the_task", "schema change", "destination table", "crash", "validation"]
applies_to: ["antalya-26.1"]
finding_source: "description"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1402"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1402"
decided_at: "2026-03-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1402: lock_inside_the_task can crash if destination schema changes

## Finding

With `lock_inside_the_task`, if the user schedules an export and then changes the destination table schema before it runs, the server may crash because validation is not repeated at execution time.

## Developer response

The setting and the whole feature are not production ready; this corner case is knowingly ignored for now.

## Quote

> `lock_inside_the_task` is not production ready as of now (the entire feature is not production ready tbh) - there is a possible crash in case the user schedules an export, changes the schema of the destination table, and the export executes.

## Guidance for auditors

Do not report the destination-schema-change crash with `lock_inside_the_task` as new; it is a known accepted limitation of experimental export partition.
