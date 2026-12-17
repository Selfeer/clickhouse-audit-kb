---
id: "pr2974-replicated-byte-fetch-not-paced-by-remote-write-bandwidth"
pr: 2974
pr_title: "CAS: pace part uploads and stop them on KILL QUERY"
base: "antalya-26.8"
pr_state: "merged"
title: "Replicated byte fetch not paced by remote write bandwidth"
verdict: "upstream"
agreed: true
source_kind: "description"
components: ["cas", "replication"]
paths: ["src/Storages/MergeTree/DataPartsExchange.cpp"]
settings: ["max_remote_write_network_bandwidth_for_server", "max_replicated_fetches_network_bandwidth", "max_replicated_sends_network_bandwidth"]
keywords: ["bandwidth throttling", "replicated fetch", "WriteSettings", "pacing"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2974"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2974"
decided_at: "2026-12-03"
followup: null
documented_in: null
added: "2026-12-17"
---

# PR #2974: Replicated byte fetch not paced by remote write bandwidth

## Finding

A replicated byte fetch to a CAS disk is not paced by `max_remote_write_network_bandwidth_for_server`.

## Developer response

The fetcher writes with empty `WriteSettings`, as upstream and for a plain S3 disk; fetches are paced by the replicated fetch/send bandwidth settings instead.

## Quote

> A byte fetch is not paced by `max_remote_write_network_bandwidth_for_server`: the fetcher writes with empty `WriteSettings` ... the same as upstream and as for a plain S3 disk.

## Guidance for auditors

Do not flag replicated fetches ignoring `max_remote_write_network_bandwidth_for_server` on CAS; this matches upstream behavior.
