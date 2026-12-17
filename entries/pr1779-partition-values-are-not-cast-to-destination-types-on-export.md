---
id: "pr1779-partition-values-are-not-cast-to-destination-types-on-export"
pr: 1779
pr_title: "Auto cast values on export part and partition just like insert select"
base: "antalya-26.3"
pr_state: "merged"
title: "Partition values are not cast to destination types on export"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "export-partition", "iceberg"]
paths: ["src/Storages/MergeTree/ExportPartTask.cpp"]
settings: []
keywords: ["auto cast", "partition value", "canBeSafelyCast", "block_with_partition_values", "type conversion"]
applies_to: ["antalya-26.3"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1779#discussion_r3420114370"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1779#discussion_r3422559221"
decided_at: "2026-06-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1779: Partition values are not cast to destination types on export

## Finding

When a partition key column needs a cast (e.g. `UInt16` source to `String` Iceberg partition column), only the row stream is converted; `block_with_partition_values` and the Iceberg commit still use source-typed `partition.value`, so paths/manifest partition values are source-typed.

## Developer response

The developer states that leaving partition values unconverted is the intended behavior for now.

## Quote

> It is expected, at least for now.

## Guidance for auditors

Do not flag that export auto-cast does not convert partition values used for import/commit; only row data is cast by design for now.
