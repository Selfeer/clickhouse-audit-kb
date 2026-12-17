---
id: "pr1580-nullsource-inserted-before-resize-in-readfromobjectstoragest"
pr: 1580
pr_title: "Antalya 26.1 Backport of #99548 - Parallelize object storage output"
base: "antalya-26.1"
pr_state: "merged"
title: "NullSource inserted before resize in ReadFromObjectStorageStep"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["object-storage-cluster", "s3"]
paths: ["src/Processors/QueryPlan/ReadFromObjectStorageStep.cpp"]
settings: []
keywords: ["NullSource", "resize", "max_num_streams", "empty pipe", "parallelize output"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1580#issuecomment-4132994225"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1580#issuecomment-4132994225"
decided_at: "2026-03-26"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1580: NullSource inserted before resize in ReadFromObjectStorageStep

## Finding

`ReadFromObjectStorageStep::initializePipeline` adds a `NullSource` for an empty pipe before computing output ports, so an empty pipe gets resized to `max_num_streams`, unlike `StorageFile`/`StorageURL`.

## Developer response

The order is identical to upstream #99548, and `pipe.empty()` is unreachable since at least one source is always created, so the backport was merged unchanged.

## Quote

> Note: identical to upstream ClickHouse PR #99548 — not introduced by this backport.

## Guidance for auditors

Do not flag the NullSource-before-resize order in `ReadFromObjectStorageStep::initializePipeline` as a backport defect: it matches upstream and the empty-pipe path is currently dead code.
