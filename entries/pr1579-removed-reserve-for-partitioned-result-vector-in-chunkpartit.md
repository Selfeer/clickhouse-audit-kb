---
id: "pr1579-removed-reserve-for-partitioned-result-vector-in-chunkpartit"
pr: 1579
pr_title: "Antalya 26.1 Backport of #96620 - Iceberg partitioing fix"
base: "antalya-26.1"
pr_state: "merged"
title: "Removed reserve() for partitioned result vector in ChunkPartitioner"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/ChunkPartitioner.cpp"]
settings: []
keywords: ["reserve", "ChunkPartitioner", "partitionChunk", "reallocation", "performance", "backport"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1579#issuecomment-4142756336"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1579#issuecomment-4142811904"
decided_at: "2026-03-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1579: Removed reserve() for partitioned result vector in ChunkPartitioner

## Finding

Audit claimed `ChunkPartitioner::partitionChunk` dropped `result.reserve(result_columns.size())`, causing avoidable vector reallocations on high-cardinality partitioned Iceberg inserts.

## Developer response

It is only a minor potential performance penalty, not a logic error, and it comes from the original upstream PR; backports are kept 1-to-1 with upstream.

## Quote

> it's not a logical error and only leads to a small potential performance penalty. Also it's a thing in the original PR. For the sake of the backport, we prefer being 1-to-1 aligned with the upstream.

## Guidance for auditors

Do not flag minor deviations such as a missing `reserve()` in backported upstream code; backports intentionally mirror upstream 1-to-1.
