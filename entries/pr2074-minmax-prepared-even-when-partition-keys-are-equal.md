---
id: "pr2074-minmax-prepared-even-when-partition-keys-are-equal"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Minmax prepared even when partition keys are equal"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition"]
paths: ["src/Storages/MergeTree/ExportPartitionUtils.cpp"]
settings: []
keywords: ["minmax", "verifyOutputMapsToSinglePartition", "optimization", "partition key equal"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3829987211"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3830060807"
decided_at: "2026-08-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Minmax prepared even when partition keys are equal

## Finding

The minmax index is prepared for every part even when the partition keys are equal, although it is needed only for `verifyOutputMapsToSinglePartition`.

## Developer response

Splitting the loop or computing minmax lazily would add code without a measurable speedup.

## Quote

> Imo, that's somewhat of an unecessary "optimization" that will not give us any speed up with the cost of more code.

## Guidance for auditors

Do not flag the eager minmax preparation in export partition validation as a performance problem: it was judged negligible.
