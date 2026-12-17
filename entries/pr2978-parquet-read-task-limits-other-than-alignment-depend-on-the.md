---
id: "pr2978-parquet-read-task-limits-other-than-alignment-depend-on-the"
pr: 2978
pr_title: "Parquet v3: align coalesced reads to a fixed byte grid"
base: "antalya-26.8"
pr_state: "open"
title: "Parquet read task limits other than alignment depend on the range that starts the task"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["parquet", "formats"]
paths: []
settings: ["input_format_parquet_read_alignment_bytes", "input_format_parquet_read_alignment_min_bytes"]
keywords: ["Parquet v3", "read alignment", "Prefetcher", "min_bytes_for_seek", "bytes_per_read_task", "order-dependent"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2978/commits/92401447de5e4080022d4c0340e7e948a0eac810"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2978/commits/92401447de5e4080022d4c0340e7e948a0eac810"
decided_at: "2026-12-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2978: Parquet read task limits other than alignment depend on the range that starts the task

## Finding

Parquet v3 coalesced read tasks are not order-independent: the same ranges can produce different tasks depending on which range is requested first.

## Developer response

Only the alignment cut is independent of the starting range; the other limits (`min_bytes_for_seek` gap, `bytes_per_read_task`, `allow_incidental_read`) are checked against the starting range by design, and the comment was corrected to say so.

## Quote

> the gap of `min_bytes_for_seek`, the size of `bytes_per_read_task` and `allow_incidental_read` are checked against the range that starts the task, so the tasks can differ with the order in which the ranges are requested

## Guidance for auditors

Do not flag order-dependent Parquet read task layout from `min_bytes_for_seek`, `bytes_per_read_task` or `allow_incidental_read`: only the alignment cut is meant to be order-independent.
