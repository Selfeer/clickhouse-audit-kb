---
id: "pr1659-hybrid-segment-pruning-ignores-table-disjunctions"
pr: 1659
pr_title: "Antalya 26.1 - Add ALTER TABLE MODIFY SETTING support for Hybrid watermarks "
base: "antalya-26.1"
pr_state: "merged"
title: "Hybrid segment pruning ignores _table disjunctions"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["distributed"]
paths: []
settings: []
keywords: ["segment pruning", "_table", "disjunction", "OR predicate", "Hybrid"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1659#issuecomment-4280950478"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1659#issuecomment-4295215211"
decided_at: "2026-04-22"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1659: Hybrid segment pruning ignores _table disjunctions

## Finding

Segment pruning does not recognize predicates like `(_table = 'A' AND ...) OR (_table = 'B' AND ...)`, so such queries read all segments.

## Developer response

Supporting such disjunctions is a significant change unrelated to watermark ALTER support.

## Quote

> This is quite a significant change outside the scope of this PR, I would leave it as-is for now.

## Guidance for auditors

Do not raise `_table` disjunction pruning on Hybrid watermark PRs; it is a separate pruning enhancement.
