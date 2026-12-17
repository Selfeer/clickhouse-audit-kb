---
id: "pr2526-grouped-bloom-filter-reads-can-exceed-the-coalescing-byte-ca"
pr: 2526
pr_title: "Read Parquet bloom filters in one request when a file has many row groups"
base: "antalya-26.6"
pr_state: "closed"
title: "Grouped bloom-filter reads can exceed the coalescing byte cap"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats", "s3"]
paths: ["src/Processors/Formats/Impl/Parquet/Prefetcher.cpp"]
settings: ["input_format_parquet_bloom_filter_coalesce_max_bytes"]
keywords: ["bloom filter", "coalesce", "bytes_per_read_task", "min_bytes_for_seek", "read cap", "Prefetcher"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2526#discussion_r4229965068"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2526#discussion_r4232562977"
decided_at: "2026-10-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2526: Grouped bloom-filter reads can exceed the coalescing byte cap

## Finding

Using `std::max` with `bytes_per_read_task` lets grouped bloom-filter reads grow past `input_format_parquet_bloom_filter_coalesce_max_bytes` when the cap is configured smaller than the read task size, contradicting the setting's documented role.

## Developer response

With defaults the cap (64 MiB) exceeds the read task size (16 MiB on object storage), so `std::max` does not raise it; only non-default tiny caps follow the normal task size, gaps larger than `min_bytes_for_seek` are still not merged, and whole-file reads only happen when the file fits under the cap.

## Quote

> No code change for this comment. With the default settings the `std::max` does not raise the cap.

## Guidance for auditors

Do not flag grouped Parquet bloom-filter reads following `bytes_per_read_task` when the coalesce cap is set below it: defaults are unaffected and the behavior is intended.
