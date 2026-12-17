---
id: "pr2548-force-replacement-allowed-while-the-old-export-task-is-commi"
pr: 2548
pr_title: "Antalya 26.8 - Forward port of #2290 - Plain merge tree partition export"
base: "antalya-26.8"
pr_state: "merged"
title: "Force replacement allowed while the old export task is committing"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: []
settings: []
keywords: ["force replacement", "committing", "export task", "forward port", "race"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2548#issuecomment-6182280925"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2548#issuecomment-6191473685"
decided_at: "2026-10-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2548: Force replacement allowed while the old export task is committing

## Finding

AI audit (also raised by Codex as P1) flagged that a forced export partition replacement is not rejected while the previous task is still committing, marked as a High defect.

## Developer response

The PR is a forward port of #2290; the force-replacement race already exists in the original PR and is not introduced by the port.

## Quote

> Both of these exist in the original PR. This is a port

## Guidance for auditors

Do not block a forward-port PR of export partition on the force-replacement-while-committing race; it is inherited from the original #2290 and belongs in a separate issue.
