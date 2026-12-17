---
id: "pr1009-export-part-to-a-table-function-is-not-supported"
pr: 1009
pr_title: "simple export part"
base: "antalya-25.6.5"
pr_state: "merged"
title: "EXPORT PART to a table function is not supported"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part", "s3"]
paths: ["src/Storages/MergeTree/MergeTreeData.cpp"]
settings: []
keywords: ["EXPORT PART TO s3", "table function", "destination schema", "inherit columns"]
applies_to: ["antalya-25.6.5"]
finding_source: "review"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1009#discussion_r2341042652"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1009#discussion_r2342011365"
decided_at: "2025-09-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1009: EXPORT PART to a table function is not supported

## Finding

Export part only targets existing tables with matching structure. It does not support table-function destinations such as `EXPORT PART TO s3(...)` that would inherit columns from the source.

## Developer response

Supporting table-function destinations needs more engineering. The author asked to merge the first version as-is so users could start trying the feature.

## Quote

> Hm, that'll require some more engineering. But it should be doable. Can we put it in the same bucket of "it is ok like this for now"?

## Guidance for auditors

Do not flag the lack of table-function destinations for EXPORT PART as a defect: it was deliberately postponed.
