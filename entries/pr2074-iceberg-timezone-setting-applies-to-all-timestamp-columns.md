---
id: "pr2074-iceberg-timezone-setting-applies-to-all-timestamp-columns"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Iceberg timezone setting applies to all timestamp columns"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "iceberg", "settings"]
paths: ["src/Storages/ExportReplicatedMergeTreePartitionManifest.h"]
settings: []
keywords: ["timezone", "iceberg timestamp", "UTC", "per-column timezone", "export manifest"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3829039631"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#discussion_r3829959266"
decided_at: "2026-08-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Iceberg timezone setting applies to all timestamp columns

## Finding

The timezone setting stored in the export manifest is applied to every column, so a table with several columns in different timezones gets the same timezone for all of them.

## Developer response

The setting was designed to apply globally. Iceberg timestamp types are always UTC per the spec. The setting came from an earlier misreading that per-column timezones were possible.

## Quote

> I think that's how this setting was designed ... when it was believed we could tweak the timezone of an apache iceberg column. When in reality, according to 3rd party docs, the types are always UTC.

## Guidance for auditors

Do not flag that the Iceberg timezone setting applies the same timezone to all columns in exports: it is global by design, and Iceberg timestamps are UTC.
