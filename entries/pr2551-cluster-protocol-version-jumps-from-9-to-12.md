---
id: "pr2551-cluster-protocol-version-jumps-from-9-to-12"
pr: 2551
pr_title: "Antalya-26.8: Iceberg: support external paths in tables"
base: "antalya-26.8"
pr_state: "merged"
title: "Cluster protocol version jumps from 9 to 12"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg", "object-storage-cluster"]
paths: []
settings: []
keywords: ["protocol version", "ICEBERG_ABSOLUTE_PATH", "version gap", "cluster processing"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2551"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2551"
decided_at: "2026-10-14"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2551: Cluster protocol version jumps from 9 to 12

## Finding

`DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION_WITH_ICEBERG_ABSOLUTE_PATH` is 12 while versions 10 and 11 do not exist on the branch.

## Developer response

Upstream's number is kept for compatibility; versions 10 (CDC reading) and 11 (deletion vectors) are upstream features not on this branch.

## Quote

> `DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION_WITH_ICEBERG_ABSOLUTE_PATH` keeps upstream's number 12; versions 10 (CDC reading) and 11 (deletion vectors) do not exist here, so the branch jumps from 9 to 12.

## Guidance for auditors

Do not flag the gap from 9 to 12 in the cluster processing protocol version on antalya-26.8; it matches upstream numbering.
