---
id: "pr2878-uint32-bounds-width-on-iceberg-insert-follows-the-iceberg-sc"
pr: 2878
pr_title: "Antalya 26.8 - Backport of #118596 and drop `export_merge_tree_part_allow_lossy_cast`, allowing it by default"
base: "antalya-26.8"
pr_state: "merged"
title: "UInt32 bounds width on Iceberg insert follows the Iceberg schema"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "export-part"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergWrites.cpp"]
settings: []
keywords: ["bounds", "UInt32", "int vs long", "sample_block", "Iceberg schema", "PyIceberg"]
applies_to: ["antalya-26.8"]
finding_source: "review"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2878#discussion_r4613724652"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2878#discussion_r4615101069"
decided_at: "2026-11-18"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2878: UInt32 bounds width on Iceberg insert follows the Iceberg schema

## Finding

Iceberg bounds are written as an 8-byte `long` whenever the ClickHouse column is `UInt32`, taken from the ClickHouse `sample_block`, so inserts into tables whose Iceberg field type is `int` write invalid 8-byte bounds.

## Developer response

For regular inserts, `updateExternalDynamicMetadataIfExists` and `buildStorageMetadataFromState` load the sample block from the Iceberg metadata schema, so the claim does not hold there. Only export part/partition is affected, and that was handled separately.

## Quote

> It is false for the regular insert path this comment is referring to because the methods `updateExternalDynamicMetadataIfExists` and `buildStorageMetadataFromState` are called and load the sample block based on the schema specified in the iceberg metadata files.

## Guidance for auditors

Do not claim that regular Iceberg INSERT derives bound widths from a stale ClickHouse table definition: the sample block is rebuilt from the Iceberg schema. Only the export path needed attention.
