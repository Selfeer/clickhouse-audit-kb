---
id: "pr2912-serial-preflight-pings-across-remote-shards"
pr: 2912
pr_title: "Ping unresponsive cluster replicas"
base: "antalya-26.8"
pr_state: "merged"
title: "Serial preflight pings across remote shards"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["ping_pooled_connection"]
keywords: ["serial ping", "getMany", "shard RTT", "sync_request_timeout", "pooled connection"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2912#discussion_r4628350357"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2912#discussion_r4631857452"
decided_at: "2026-11-19"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2912: Serial preflight pings across remote shards

## Finding

Codex claimed the loop in `IStorageCluster` calls `getMany` synchronously per shard, and with `ping_pooled_connection` each call does a Ping/Pong round trip before the next, so healthy queries pay the sum of shard RTTs and slow peers each consume the 5 s `sync_request_timeout`.

## Developer response

The developer considered the serial pinging latency not critical and kept the sequential loop.

## Quote

> I think it is not critical.

## Guidance for auditors

Do not flag sequential per-shard pooled-connection pings in cluster reads as a defect; the author accepted the serial latency as non-critical.
