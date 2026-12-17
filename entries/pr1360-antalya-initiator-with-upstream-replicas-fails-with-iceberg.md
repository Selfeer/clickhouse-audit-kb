---
id: "pr1360-antalya-initiator-with-upstream-replicas-fails-with-iceberg"
pr: 1360
pr_title: "Remove non-upstream protocol versions"
base: "antalya-25.8"
pr_state: "closed"
title: "Antalya initiator with upstream replicas fails with Iceberg read optimization"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["iceberg", "object-storage-cluster", "swarm"]
paths: []
settings: ["allow_experimental_iceberg_read_optimization"]
keywords: ["protocol version", "mixed cluster", "upstream replicas", "read optimization", "compatibility"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1360"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1360"
decided_at: "2026-02-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1360: Antalya initiator with upstream replicas fails with Iceberg read optimization

## Finding

A cluster query with an Antalya initiator and upstream replicas does not work when the Iceberg read optimization is enabled.

## Developer response

The mixed configuration is incompatible because of the Antalya-only feature itself; users who need it must disable `allow_experimental_iceberg_read_optimization`.

## Quote

> Combination with Antalya as initiator and upstream as replicas still not working, but just due to feature. Feature must be turned off with setting `allow_experimental_iceberg_read_optimization=0`

## Guidance for auditors

Do not flag Antalya-initiator/upstream-replica failures with Iceberg read optimization; the setting must be turned off for mixed clusters.
