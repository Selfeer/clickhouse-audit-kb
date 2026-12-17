---
id: "pr1294-patch-parts-throw-path-has-no-explicit-setting-check"
pr: 1294
pr_title: "export part - skip or throw on pending mutations and patch parts"
base: "antalya-25.8"
pr_state: "merged"
title: "Patch-parts throw path has no explicit setting check"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["export-part", "merge-tree"]
paths: ["src/Storages/MergeTree/MergeTreeData.cpp"]
settings: ["export_merge_tree_part_throw_on_pending_patch_parts"]
keywords: ["patch parts", "throw", "redundant check", "mutations snapshot"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1294#discussion_r2698573569"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1294#discussion_r2698590521"
decided_at: "2026-01-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1294: Patch-parts throw path has no explicit setting check

## Finding

The code throws on pending patch parts without explicitly checking `export_merge_tree_part_throw_on_pending_patch_parts` at that point.

## Developer response

The snapshot contains patch parts only when the setting enabled collecting them. If any are present, the setting is necessarily on, so an extra check would be redundant.

## Quote

> I can add the check if you think it is more clear, but it is not needed at all

## Guidance for auditors

Do not flag the missing explicit `export_merge_tree_part_throw_on_pending_patch_parts` check before the throw: the snapshot contains patch parts only when the setting is on.
