---
id: "pr980-cached-build-report-links-sometimes-incorrect"
pr: 980
pr_title: "Antalya 25.6.5 Cached builds report"
base: "antalya-25.6.5"
pr_state: "merged"
title: "Cached build report links sometimes incorrect"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["ci"]
paths: []
settings: []
keywords: ["cached build", "workflow report", "links", "upstream bug"]
applies_to: ["antalya-25.6.5"]
finding_source: "description"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/980"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/980"
decided_at: "2025-08-28"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #980: Cached build report links sometimes incorrect

## Finding

Links in the cached build report of the workflow report are sometimes incorrect.

## Developer response

The wrong links are caused by an upstream bug.

## Quote

> Support cached build report in workflow report. Due to an upstream bug, these links are sometimes incorrect.

## Guidance for auditors

Do not flag occasionally wrong cached build links in the workflow report; it is an upstream bug.
