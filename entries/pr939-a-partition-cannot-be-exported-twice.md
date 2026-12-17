---
id: "pr939-a-partition-cannot-be-exported-twice"
pr: 939
pr_title: "[WIP] Export merge tree partition to object storage"
base: "antalya-25.6.5"
pr_state: "closed"
title: "A partition cannot be exported twice"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["export-partition"]
paths: []
settings: []
keywords: ["re-export", "export twice", "duplicate data", "partition export"]
applies_to: ["antalya-25.6.5"]
finding_source: "description"
auditor: "arthurpassos"
finding_url: "https://github.com/Altinity/ClickHouse/pull/939"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/939"
decided_at: "2025-09-08"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #939: A partition cannot be exported twice

## Finding

EXPORT PARTITION refuses to export the same partition a second time.

## Developer response

On re-export there is no reliable way to tell which parts are new without duplicating data, since parts may have merged with already-exported ones.

## Quote

> A partition can not be exported twice. The limitation comes from the fact upon re-export we don't have a reliable way of telling which parts should be exported (we can't duplicate data).

## Guidance for auditors

Do not flag that a partition cannot be re-exported; this prevents duplicate data and is a design limitation.
