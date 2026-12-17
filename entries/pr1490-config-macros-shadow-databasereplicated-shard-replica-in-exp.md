---
id: "pr1490-config-macros-shadow-databasereplicated-shard-replica-in-exp"
pr: 1490
pr_title: "add setting to define filename pattern for part exports"
base: "antalya-26.1"
pr_state: "merged"
title: "Config macros shadow DatabaseReplicated shard/replica in export filename"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-part", "export-partition", "replication"]
paths: ["src/Storages/MergeTree/ExportPartTask.cpp", "src/Common/Macros.cpp"]
settings: ["export_merge_tree_part_filename_pattern"]
keywords: ["macros", "shard", "replica", "DatabaseReplicated", "Macros::expand", "precedence", "filename pattern"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1490#issuecomment-4031682060"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1490#issuecomment-4038756945"
decided_at: "2026-03-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1490: Config macros shadow DatabaseReplicated shard/replica in export filename

## Finding

Audit claimed `buildDestinationFilename` sets `macro_info.shard/replica` from DatabaseReplicated, but `Macros::expand` prefers server-config `<macros>`, so `{shard}`/`{replica}` in the export filename pattern resolve to config values instead of the database identity.

## Developer response

The precedence of explicit config macros over implicit DatabaseReplicated values was discussed with the team lead and deliberately kept as is; it is the standard `Macros::expand` behavior.

## Quote

> Discussed it with dima yesterday and we are keeping it as it is

## Guidance for auditors

Do not flag server-config `{shard}`/`{replica}` macros taking precedence over DatabaseReplicated values in export filename patterns; this precedence was intentionally kept.
