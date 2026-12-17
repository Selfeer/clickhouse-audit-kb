---
id: "pr1416-wide-part-forcing-triggered-by-non-physical-object-columns"
pr: 1416
pr_title: "MergeTreeData: force Wide part format when the table has deprecated Object columns"
base: "releases/25.8.16"
pr_state: "merged"
title: "Wide-part forcing triggered by non-physical Object columns"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["merge-tree"]
paths: ["src/Storages/MergeTree/MergeTreeData.cpp"]
settings: ["write_marks_for_substreams_in_compact_parts"]
keywords: ["Wide part", "Object('json')", "hasDynamicSubcolumnsDeprecated", "alias column", "compact part"]
applies_to: ["releases/25.8.16"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1416#discussion_r2818560779"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1416#discussion_r2819121355"
decided_at: "2026-02-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1416: Wide-part forcing triggered by non-physical Object columns

## Finding

`hasDynamicSubcolumnsDeprecated` iterates the full `ColumnsDescription`, so a table with an alias typed `Object('json')` but no stored Object data would always get Wide parts, an unnecessary performance regression.

## Developer response

Non-physical/alias columns are not expected to have the deprecated Object type, so the scenario is bogus; a commit addressing it was added and then removed.

## Quote

> Yeah this one is bogus. Initially I added a commit addressing this, but now I've force-pushed to remove that commit.

## Guidance for auditors

Do not flag Wide-part forcing for deprecated Object columns as affecting alias/virtual columns: such columns cannot carry the deprecated Object type.
