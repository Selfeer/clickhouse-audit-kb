---
id: "pr2704-fetch-by-relink-selected-by-capability-not-protocol-version"
pr: 2704
pr_title: "CAS after #2647: relink capability, Packed index, test gate, oracles"
base: "antalya-26.8"
pr_state: "merged"
title: "Fetch-by-relink selected by capability, not protocol version 11"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["cas", "replication"]
paths: []
settings: []
keywords: ["fetch-by-relink", "relink_confirm", "replication protocol version", "capability", "mixed cluster"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2704"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2704"
decided_at: "2026-11-04"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2704: Fetch-by-relink selected by capability, not protocol version 11

## Finding

The replication sender answers `server_protocol_version` with upstream's ceiling (10) and ignores `client_protocol_version` 11 for selecting relink.

## Developer response

Relink is negotiated by the `cas_capabilities=relink_confirm` request capability so mixed clusters with upstream builds never misread the version number.

## Quote

> `client_protocol_version` 11 no longer selects anything, so a mixed cluster with an upstream build cannot pair the number with the relink stream shape.

## Guidance for auditors

Do not flag the replication protocol version being capped at 10 for CAS relink; relink is gated by a capability on purpose.
