---
id: "pr1673-partition-export-preserves-only-selected-query-settings"
pr: 1673
pr_title: "Add design for ALTER TABLE EXPORT + design review skill"
base: "antalya-26.1"
pr_state: "merged"
title: "Partition export preserves only selected query settings"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "settings", "keeper"]
paths: ["antalya/docs/design/alter-table-export-part-partition.md"]
settings: ["export_merge_tree_part_max_bytes_per_file", "iceberg_insert_max_bytes_in_data_file", "iceberg_insert_max_rows_in_data_file"]
keywords: ["settings preservation", "zookeeper manifest", "partition export", "background task", "serialize settings"]
applies_to: ["antalya-26.1"]
finding_source: "review"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1673#discussion_r3124473932"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1673#discussion_r3132532597"
decided_at: "2026-04-23"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1673: Partition export preserves only selected query settings

## Finding

Part export keeps all query settings for the background task, but partition export serializes only a few settings to ZooKeeper, so other settings are not applied to background partition export work.

## Developer response

Settings must be serialized into ZooKeeper for partition export. So far that is done only for the most important ones, such as `export_merge_tree_part_max_bytes_per_file` and later the Iceberg max rows and bytes. A general mechanism has not been built yet.

## Quote

> For partition export, it is slightly harder to preserve the settings because we need to serialize them in ZooKeeper. I have done that only for a few very important settings

## Guidance for auditors

Do not report each query setting that partition export ignores as a new bug: only selected settings are deliberately stored in the ZooKeeper manifest, and full preservation is postponed.
