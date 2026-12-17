---
id: "pr2482-iceberg-column-statistics-are-not-sent-to-upstream-executors"
pr: 2482
pr_title: "Use Antalya protocol for Iceberg metadata instead of JSON"
base: "antalya-26.6"
pr_state: "merged"
title: "Iceberg column statistics are not sent to upstream executors"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["iceberg", "object-storage-cluster", "swarm"]
paths: []
settings: []
keywords: ["DataFileMetaInfo", "ReadTaskResponse", "Antalya protocol", "trailer", "mixed cluster", "upstream executor"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2482/commits/1f2e3009170bd8eb9fd6be8261533ca046a863b1"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2482/commits/1f2e3009170bd8eb9fd6be8261533ca046a863b1"
decided_at: "2026-10-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2482: Iceberg column statistics are not sent to upstream executors

## Finding

In a cluster read, the Iceberg column statistics (`DataFileMetaInfo`) are not sent to an upstream (non-Antalya) executor, which receives only the object path.

## Developer response

The statistics travel in the Antalya protocol trailer of `ReadTaskResponse`, appended only when both peers negotiated Antalya protocol version 2, so mixed clusters with upstream nodes keep working with a plain object path.

## Quote

> `DataFileMetaInfo` is appended to `ReadTaskResponse` only when both peers negotiated version 2, so an upstream executor still receives a plain object path.

## Guidance for auditors

Do not flag the absence of Iceberg column statistics in read tasks sent to upstream executors: they are gated on negotiated Antalya protocol version 2 for mixed-cluster compatibility.
