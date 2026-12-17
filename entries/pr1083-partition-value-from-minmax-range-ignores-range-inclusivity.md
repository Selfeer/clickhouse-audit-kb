---
id: "pr1083-partition-value-from-minmax-range-ignores-range-inclusivity"
pr: 1083
pr_title: "Allow any partition strategy to accept part export"
base: "antalya-25.8"
pr_state: "merged"
title: "Partition value from minmax range ignores range inclusivity"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part", "merge-tree"]
paths: ["src/Storages/MergeTree/IMergeTreeDataPart.cpp"]
settings: []
keywords: ["minmax index", "left_included", "right_included", "shrinkToIncludedIfPossible", "partition value"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "Enmk"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1083#discussion_r2433637492"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1083#discussion_r2433854767"
decided_at: "2025-10-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1083: Partition value from minmax range ignores range inclusivity

## Finding

When it derives a partition value for an exported part from the minmax index `Range`, the code drops `left_included` and `right_included`.

## Developer response

`shrinkToIncludedIfPossible` only works for (U)Int64 types. The only general alternative is to read the part data to get a real value, which the author chose not to do.

## Quote

> I would really like to avoid reading the merge tree part just to get any value out of it..

## Guidance for auditors

Do not flag the ignored `Range::left_included`/`right_included` when export computes a partition value from the minmax index: reading part data instead was deliberately avoided.
