---
id: "pr2300-fetch-by-relink-can-lose-the-offer-to-confirm-race"
pr: 2300
pr_title: "CAS improvements"
base: "antalya-26.6"
pr_state: "merged"
title: "Fetch-by-relink can lose the offer-to-confirm race"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "replication"]
paths: []
settings: []
keywords: ["relink", "offer confirm race", "NO_REPLICA_HAS_PART", "fail-closed", "fetch part"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/bf77615fe0a2ae1cb1bc89ce25cdb82dab9c9f85"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/bf77615fe0a2ae1cb1bc89ce25cdb82dab9c9f85"
decided_at: "2026-09-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2300: Fetch-by-relink can lose the offer-to-confirm race

## Finding

A CAS fetch-by-relink fails when the source's ref moves (merge, mutation, outdated-part drop) between offer and confirm, aborting the fetch.

## Developer response

Losing the race is a designed fail-closed outcome: the receiver abandons the relink and the replication queue retries with a re-selected source and covering part. Only the error code was changed to `NO_REPLICA_HAS_PART`.

## Quote

> is a designed, fail-closed outcome: the receiver abandons the relink and the replication queue retries, re-selecting the source and the covering part.

## Guidance for auditors

Do not flag a refused relink confirm as a lost fetch or data-loss bug: it fails closed and the replication queue retries.
