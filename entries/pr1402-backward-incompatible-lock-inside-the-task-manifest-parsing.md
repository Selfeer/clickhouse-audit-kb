---
id: "pr1402-backward-incompatible-lock-inside-the-task-manifest-parsing"
pr: 1402
pr_title: "Improvements to partition export"
base: "antalya-26.1"
pr_state: "merged"
title: "Backward-incompatible lock_inside_the_task manifest parsing"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h"]
settings: []
keywords: ["manifest", "lock_inside_the_task", "backward compatibility", "metadata.json", "mixed version"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1402#issuecomment-4030786598"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1402#issuecomment-4030823846"
decided_at: "2026-03-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1402: Backward-incompatible lock_inside_the_task manifest parsing

## Finding

AI audit rated High: `fromJsonString` reads `lock_inside_the_task` unconditionally, so upgraded nodes fail to parse older `metadata.json` records for in-flight exports; suggested defaulting the key to false.

## Developer response

The developer repeated that manifest backward compatibility is not a concern for export partition (previously explained: experimental feature with no users), while accepting the other two findings in the same audit.

## Quote

> High: Backward-incompatible manifest parsing for in-flight exports - **This is not an issue**.

## Guidance for auditors

Do not report missing optional/default handling for `lock_inside_the_task` in export partition manifests: the developer has repeatedly rejected manifest backward-compatibility findings for this experimental feature.
