---
id: "pr2912-frozen-cluster-probed-one-shard-at-a-time-10-s-per-stopped-r"
pr: 2912
pr_title: "Ping unresponsive cluster replicas"
base: "antalya-26.8"
pr_state: "merged"
title: "Frozen cluster probed one shard at a time, ~10 s per stopped replica"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp", "src/Storages/StorageDistributed.cpp"]
settings: ["ping_pooled_connection", "handshake_timeout_ms", "parallel_distributed_insert_select"]
keywords: ["frozen replica", "serial ping", "ALL_CONNECTION_TRIES_FAILED", "handshake timeout", "kill -STOP", "initializePipeline"]
applies_to: ["antalya-26.8"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2912#issuecomment-7132408809"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2912#issuecomment-7133161972"
decided_at: "2026-11-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2912: Frozen cluster probed one shard at a time, ~10 s per stopped replica

## Finding

The auditor claimed `ReadFromCluster::initializePipeline` pings shards in a plain loop, so each frozen (SIGSTOPped) replica costs about 10 s (ping timeout plus capped handshake) and waits add up across shards; `INSERT INTO Distributed SELECT FROM` cluster storage pings all shards twice when falling back.

## Developer response

The developer said this is a known limitation, the same as the earlier Codex serial-ping finding, and not critical, so it was not changed.

## Quote

> Second finding is a known thing, the same as https://github.com/Altinity/ClickHouse/pull/2912#discussion_r4628350357. I think this is not a critical,

## Guidance for auditors

Do not re-report additive per-shard ping/handshake timeouts for frozen replicas in cluster reads; it is a known, accepted limitation of the serial ping loop.
