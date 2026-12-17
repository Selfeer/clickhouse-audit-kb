---
id: "pr1349-iceberg-partition-timezone-write-path-is-not-tested"
pr: 1349
pr_title: "Timezone for partitioning of Iceberg tables"
base: "antalya-25.8"
pr_state: "merged"
title: "Iceberg partition timezone write path is not tested"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg"]
paths: []
settings: []
keywords: ["timezone", "partitioning", "iceberg write", "untested"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1349"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1349"
decided_at: "2026-03-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1349: Iceberg partition timezone write path is not tested

## Finding

Support for the partitioning timezone on Iceberg writes is added without tests.

## Developer response

The write path could not be tested because writing in that scenario does not work in either the Antalya branch or upstream master, for reasons unrelated to this PR.

## Quote

> Support for writing is added but not tested, due to it not working in antalya branch and in upstream master (no related to current PR)

## Guidance for auditors

Do not flag missing write-path tests for Iceberg partition timezone in this PR; writing was broken independently in Antalya and upstream.
