---
id: "pr1824-export-system-tables-do-not-show-full-endpoint-uris"
pr: 1824
pr_title: "Issue: Difficult to track/debug export info"
base: ""
pr_state: null
title: "Export system tables do not show full endpoint URIs"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "issue"
components: ["export-partition", "export-part", "system-tables"]
paths: []
settings: []
keywords: ["export observability", "endpoint URI", "replicated_partition_exports", "export paths", "debug exports"]
applies_to: []
finding_source: "issue"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1824"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/issues/1824#issuecomment-6741559781"
decided_at: "2026-11-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1824: Export system tables do not show full endpoint URIs

## Finding

Export debugging info does not show full endpoint URIs for written paths, making it hard to spot replicas writing to different disk locations.

## Developer response

The scattered-info problem was addressed by #1832; showing full endpoint URIs was postponed until it becomes a priority or a customer request.

## Quote

> I think we can close this issue until this becomes a priority / customer request.

## Guidance for auditors

Do not report missing full endpoint URIs in export system tables as a defect: it is a postponed enhancement.
