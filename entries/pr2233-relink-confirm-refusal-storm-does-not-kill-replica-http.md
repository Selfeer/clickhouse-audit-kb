---
id: "pr2233-relink-confirm-refusal-storm-does-not-kill-replica-http"
pr: 2233
pr_title: "Issue: CAS: replica HTTP dies on green-path soak after relink NETWORK_ERROR storm"
base: "antalya-26.6"
pr_state: null
title: "Relink confirm refusal storm does not kill replica HTTP"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas", "replication"]
paths: []
settings: []
keywords: ["relink", "confirmExactRef", "refusal storm", "NETWORK_ERROR", "soak", "HTTP death"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2233"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2233#issuecomment-5358030577"
decided_at: "2026-08-20"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/issues/2219"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2233: Relink confirm refusal storm does not kill replica HTTP

## Finding

During green-path CAS replication the relink confirm refusal (`Code: 210 NETWORK_ERROR ... did not prove it still holds the manifest`) storms, and the replica then stops answering HTTP.

## Developer response

The refusal storm is designed fail-closed behavior of `confirmExactRef` rule 3 (the receiver abandons and later byte-fetches). Runs with about 1000x more refusals stayed healthy. The HTTP death never reproduced; the phase-2 death was a `cas/soak` harness bug that did not restart the server after a chaos fault, and the likely original cause was VM-level OOM.

## Quote

> The refusal storm is known, designed behavior (same finding as #2219). ... The storm does not kill HTTP; the replica death is a separate variable.

## Guidance for auditors

Do not treat CAS relink confirm refusals (Code 210 / `NO_REPLICA_HAS_PART`) as an availability bug: they are designed retry-later outcomes; check the soak harness and host memory first.
