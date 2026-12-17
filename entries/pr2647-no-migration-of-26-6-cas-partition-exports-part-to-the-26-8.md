---
id: "pr2647-no-migration-of-26-6-cas-partition-exports-part-to-the-26-8"
pr: 2647
pr_title: "Issue: CAS: EXPORT PARTITION descriptors written by 26.6.x are lost after upgrading to 26.8"
base: "antalya-26.8"
pr_state: null
title: "No migration of 26.6 CAS `partition_exports` part to the 26.8 table-level directory"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["export-partition", "cas", "merge-tree"]
paths: []
settings: ["allow_experimental_export_merge_tree_partition"]
keywords: ["partition_exports", "CAS upgrade", "descriptor migration", "system.partition_exports", "26.6 to 26.8", "cas-migrate-pool"]
applies_to: ["antalya-26.8"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2957"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2957#issuecomment-7157444759"
decided_at: "2026-11-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2647: No migration of 26.6 CAS `partition_exports` part to the 26.8 table-level directory

## Finding

On a CAS disk, 26.6.x stored plain MergeTree EXPORT PARTITION descriptors as a part named `partition_exports`; 26.8 (#2647) reads `partition_exports/` as a reserved table-level directory and nothing migrates the old part, so pending exports are never resumed and vanish from `system.partition_exports`.

## Developer response

EXPORT PARTITION from a plain MergeTree table on a CAS disk was never tested or guaranteed in 26.6.x (its tests were tagged `no-cas-storage`). 26.8 has the correct layout and runs those tests on CAS, so no migration for 26.6 descriptors will be added; ReplicatedMergeTree is unaffected because it keeps export state in Keeper.

## Quote

> We will not add a migration for descriptors written by 26.6.x. `ReplicatedMergeTree` is not affected: it keeps export state in Keeper.

## Guidance for auditors

Do not flag the missing upgrade migration of 26.6 CAS `partition_exports` descriptors for plain MergeTree: that combination was unsupported in 26.6 and the gap is accepted.
