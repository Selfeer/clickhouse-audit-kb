---
id: "pr2840-outbound-tls-hostname-verification-backport-126138-reverted"
pr: 2840
pr_title: "Revert \"Stable 26.3 Backport of #126138 - Revert \"Revert \"Verify the server certificate hostname on outbound TLS connections\"\"\""
base: "stable-26.3"
pr_state: "merged"
title: "Outbound TLS hostname verification backport (#126138) reverted"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "commit"
components: ["tls", "security"]
paths: []
settings: []
keywords: ["TLS", "hostname verification", "server certificate", "126138", "outbound", "revert"]
applies_to: ["stable-26.3"]
finding_source: "commit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2840/commits/78cab508469c2298c2659ee83a0e8fc964d6065c"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2840/commits/78cab508469c2298c2659ee83a0e8fc964d6065c"
decided_at: "2026-11-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2840: Outbound TLS hostname verification backport (#126138) reverted

## Finding

Outbound TLS connections do not verify the server certificate hostname on this branch; the backport of upstream #126138 is missing.

## Developer response

The backport of upstream #126138 was deliberately reverted on this branch by a dedicated revert PR; the commit gives no further reason.

## Quote

> Revert "Stable 26.3 Backport of #126138 - Revert "Revert "Verify the server certificate hostname on outbound TLS connections"""

## Guidance for auditors

Do not report the absence of outbound TLS certificate hostname verification from upstream #126138 as an accidental omission: its backport was deliberately reverted on this branch.
