---
id: "pr2551-iceberg-external-paths-gated-on-antalya-protocol-version-not"
pr: 2551
pr_title: "Antalya-26.8: Iceberg: support external paths in tables"
base: "antalya-26.8"
pr_state: "merged"
title: "Iceberg external paths gated on Antalya protocol version, not upstream protocol slot 12"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["iceberg", "object-storage-cluster"]
paths: []
settings: []
keywords: ["DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION", "DBMS_ANTALYA_PROTOCOL_VERSION", "external paths", "delete files", "protocol version", "read task"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2551/commits/d5ab48ba204162e2b04c302cfb18f0ab391af050"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2551/commits/d5ab48ba204162e2b04c302cfb18f0ab391af050"
decided_at: "2026-10-12"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2551: Iceberg external paths gated on Antalya protocol version, not upstream protocol slot 12

## Finding

The port of upstream #90740 does not bump `DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION` to 12 as upstream does for absolute Iceberg delete-file paths in the cluster read-task payload.

## Developer response

Antalya versions its own wire changes with `DBMS_ANTALYA_PROTOCOL_VERSION`, negotiated per connection in the Hello, so the upstream bump is undone and the change is gated on Antalya protocol version 2 instead.

## Quote

> Antalya versions its own wire changes with `DBMS_ANTALYA_PROTOCOL_VERSION`, negotiated per connection in the `Hello` ... so the upstream bump is undone and the change is gated on Antalya protocol version 2 instead.

## Guidance for auditors

Do not flag a missing `DBMS_CLUSTER_PROCESSING_PROTOCOL_VERSION` bump for Iceberg external paths: Antalya gates it on `DBMS_ANTALYA_PROTOCOL_VERSION` 2.
