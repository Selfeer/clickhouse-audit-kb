---
id: "pr2548-legacy-keeper-keys-not-preserved-during-export-partition-mig"
pr: 2548
pr_title: "Antalya 26.8 - Forward port of #2290 - Plain merge tree partition export"
base: "antalya-26.8"
pr_state: "merged"
title: "Legacy Keeper keys not preserved during export partition migration"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper", "merge-tree"]
paths: []
settings: []
keywords: ["legacy Keeper keys", "migration", "forward port", "export partition", "plain merge tree"]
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

# PR #2548: Legacy Keeper keys not preserved during export partition migration

## Finding

AI audit (also raised by Codex as P1) flagged that the plain MergeTree partition export does not preserve legacy Keeper keys during migration, marked as a High defect.

## Developer response

The PR is a forward port of #2290; the behavior already exists in the original PR, so it is not introduced by the port and should be tracked separately.

## Quote

> Both of these exist in the original PR. This is a port

## Guidance for auditors

Do not block a forward-port PR of export partition on the legacy Keeper key migration issue; it is inherited from the original #2290 and belongs in a separate issue.
