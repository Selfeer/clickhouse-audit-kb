---
id: "pr1294-throw-on-pending-mutations-setting-also-changes-snapshot-fla"
pr: 1294
pr_title: "export part - skip or throw on pending mutations and patch parts"
base: "antalya-25.8"
pr_state: "merged"
title: "Throw-on-pending-mutations setting also changes snapshot flags"
verdict: "expected"
status: "active"
agreed: false
source_kind: "review"
components: ["export-part", "merge-tree", "settings"]
paths: ["src/Storages/MergeTree/MergeTreeData.cpp"]
settings: ["export_merge_tree_part_throw_on_pending_mutations", "export_merge_tree_part_throw_on_pending_patch_parts"]
keywords: ["pending mutations", "patch parts", "need_data_mutations", "mutations_snapshot", "setting naming"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1294#discussion_r2698571231"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1294#discussion_r2698589016"
decided_at: "2026-01-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1294: Throw-on-pending-mutations setting also changes snapshot flags

## Finding

`export_merge_tree_part_throw_on_pending_mutations` does more than throw: it sets `need_data_mutations` in `mutations_snapshot_params`, which changes behavior, so the setting name is misleading.

## Developer response

In this code path the snapshot and alter conversions are used only to detect pending mutations or patch parts. The `need_*` flags must be true for the snapshot to contain them, and the code throws when they are present. The setting has no other effect.

## Quote

> To throw, I need to know if it exists. To know if it exists, I need to set it to true.

## Guidance for auditors

Do not claim that the export throw-on-pending settings change export behavior through `need_data_mutations`: the snapshot is used only to detect pending mutations so that the code can throw.
