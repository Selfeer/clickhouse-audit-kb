---
id: "pr2235-columndataprefetch-tasks-still-fragmented-into-multiple-batc"
pr: 2235
pr_title: "Parquet v3 read concurrency"
base: "antalya-26.6"
pr_state: "merged"
title: "`ColumnDataPrefetch` tasks still fragmented into multiple batches"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats"]
paths: ["src/Processors/Formats/Impl/Parquet/ReadManager.cpp"]
settings: ["input_format_parquet_decode_thread_fraction"]
keywords: ["ColumnDataPrefetch", "tasks_per_batch", "parsing_threads", "batch fragmentation", "thread pool dispatch"]
applies_to: ["antalya-26.6"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2235#issuecomment-5425852051"
responder: "UnamedRus"
response_url: "https://github.com/Altinity/ClickHouse/pull/2235#issuecomment-5428465612"
decided_at: "2026-08-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2235: `ColumnDataPrefetch` tasks still fragmented into multiple batches

## Finding

Even with `cost_estimate_bytes = 0` for `ColumnDataPrefetch`, batching in `ReadManager.cpp` is still bounded by `n <= tasks_per_batch` scaled by `parsing_threads`, so prefetch tasks are split into many no-op thread-pool dispatches, adding overhead.

## Developer response

Benchmarks showed fragmentation exists but the stated mechanism is wrong (most calls carry 1-2 tasks so `tasks_per_batch` rounds to 0 regardless of thread count) and it has no measurable cost: same wall clock and slightly less CPU. Nothing to fix beyond the misleading comment.

## Quote

> Finding 1 is real (1.85–2.9 tasks/batch) but its stated mechanism isn't ... The fragmentation costs nothing measurable (2× dispatches, same wall clock, 1.4% less CPU).

## Guidance for auditors

Do not flag `ColumnDataPrefetch` batch fragmentation in the Parquet `ReadManager` as a performance defect; it was measured to have no wall-clock or CPU cost.
