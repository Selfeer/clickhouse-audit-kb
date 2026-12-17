---
id: "pr2290-replicated-partition-exports-also-lists-plain-mergetree-expo"
pr: 2290
pr_title: "Plain merge tree partition exports"
base: "antalya-26.6"
pr_state: "merged"
title: "replicated_partition_exports also lists plain MergeTree exports"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "system-tables"]
paths: ["docs/en/antalya/partition_export.md"]
settings: []
keywords: ["replicated_partition_exports", "plain MergeTree", "system table alias", "deprecated system table"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2290#discussion_r3995792228"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2290#discussion_r4007695725"
decided_at: "2026-09-14"
last_verified_at: null
followup: null
documented_in: "docs/en/antalya/partition_export.md"
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2290: replicated_partition_exports also lists plain MergeTree exports

## Finding

`system.replicated_partition_exports` also returns partition exports from plain (non-replicated) MergeTree tables, which is counter-intuitive given its name.

## Developer response

Users do not need replicated and plain exports separated. The split exists only because the features were implemented in that order. ClickHouse has no deprecation mechanism for system tables, so the same storage is attached under a second name with a comment.

## Quote

> I don't think users will want to separate replicated from plain, this is a separation that naturally popped up simply because of the order these features were implemented.

## Guidance for auditors

Do not flag `system.replicated_partition_exports` for showing exports from non-replicated MergeTree tables: both names expose the same storage on purpose.
