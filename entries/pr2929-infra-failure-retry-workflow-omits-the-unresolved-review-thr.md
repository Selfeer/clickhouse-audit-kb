---
id: "pr2929-infra-failure-retry-workflow-omits-the-unresolved-review-thr"
pr: 2929
pr_title: "Antalya 26.6 - Configure retry infra failures workflow"
base: "antalya-26.6"
pr_state: "merged"
title: "Infra-failure retry workflow omits the unresolved-review-threads suppression"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "commit"
components: ["ci"]
paths: []
settings: []
keywords: ["retry infra failures", "workflow", "unresolved review threads", "result_pr.json", "Praktika"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2929/commits/b9c92bf44296068e4ae4089def4c013aba7d9669"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/2929/commits/b9c92bf44296068e4ae4089def4c013aba7d9669"
decided_at: "2026-11-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2929: Infra-failure retry workflow omits the unresolved-review-threads suppression

## Finding

The Altinity infra-failure retry workflow drops upstream's suppression based on unresolved review threads.

## Developer response

The suppression was omitted on purpose because nothing on this branch writes the data it depends on.

## Quote

> The unresolved-review-threads suppression is omitted: nothing on this branch writes

## Guidance for auditors

Do not flag the missing unresolved-review-threads suppression in the infra-failure retry workflow: it was omitted because this branch produces no input for it.
