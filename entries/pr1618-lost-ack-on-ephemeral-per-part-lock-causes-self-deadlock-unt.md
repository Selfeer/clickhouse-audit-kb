---
id: "pr1618-lost-ack-on-ephemeral-per-part-lock-causes-self-deadlock-unt"
pr: 1618
pr_title: "Export partition to apache iceberg"
base: "antalya-26.1"
pr_state: "merged"
title: "Lost ACK on ephemeral per-part lock causes self-deadlock until session expiry"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "keeper"]
paths: []
settings: []
keywords: ["lost ACK", "ephemeral lock", "self-deadlock", "session expiry", "ZooKeeper"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "vzakaznikov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269318321"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1618#issuecomment-4269627054"
decided_at: "2026-04-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1618: Lost ACK on ephemeral per-part lock causes self-deadlock until session expiry

## Finding

If ZooKeeper creates the ephemeral per-part lock node but the ACK is lost, the replica cannot reacquire its own lock and deadlocks until the ZooKeeper session expires.

## Developer response

Defending against lost acknowledgements from the coordination service is unreasonable, comparable to not trusting a 200 from S3; session expiry resolves it.

## Quote

> I can't prepare for such cases, it is the same as me sending a PUT to S3 and not trusting the 200 status

## Guidance for auditors

Do not flag lost-ACK scenarios on ZooKeeper ephemeral lock creation in export partition; the code relies on Keeper responses being trustworthy.
