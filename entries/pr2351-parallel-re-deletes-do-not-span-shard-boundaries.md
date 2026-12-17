---
id: "pr2351-parallel-re-deletes-do-not-span-shard-boundaries"
pr: 2351
pr_title: "CAS: parallel delete blobs"
base: "antalya-26.6"
pr_state: "merged"
title: "Parallel re-deletes do not span shard boundaries"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["cas"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Gc/CasGc.cpp"]
settings: ["cas_gc_shards", "cas_gc_redelete_concurrency", "cas_gc_redelete_min_batch_size"]
keywords: ["GC shards", "redelete", "parallel delete", "concurrency", "sequential", "batch"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2351#discussion_r3988763912"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2351#discussion_r3988836935"
decided_at: "2026-09-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2351: Parallel re-deletes do not span shard boundaries

## Finding

With `cas_gc_shards > 1`, GC waits for each shard's re-delete batch before moving to the next, so small per-shard batches stay sequential and `cas_gc_redelete_concurrency` cannot exceed one shard's entries.

## Developer response

The default is one GC shard; sequential execution only happens when there are few blobs per shard, where it does not matter, so the improvement is skipped.

## Quote

> Default value `gc_shards = 1` . Yes, in some cases we could obtain seq execution. But in these cases we don;t have a lot blobs. I suggest skip this impovment now.

## Guidance for auditors

Do not flag CAS GC re-delete concurrency being limited per shard: with the default single shard it is irrelevant, and small batches are cheap.
