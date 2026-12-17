---
id: "pr2370-cas-whole-file-blobs-miss-deduplication-across-merges"
pr: 2370
pr_title: "CAS: opt-in content-defined chunking for large part files"
base: "antalya-26.6"
pr_state: "closed"
title: "CAS whole-file blobs miss deduplication across merges"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "review"
components: ["cas", "s3"]
paths: []
settings: ["cas_chunking_enabled", "cas_chunk_min_bytes"]
keywords: ["content-defined chunking", "FastCDC", "deduplication", "whole-file blob", "merge", "PUT count"]
applies_to: ["antalya-26.6"]
finding_source: "review"
auditor: "DimensionWieldr"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2370#issuecomment-5682816648"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2370#issuecomment-5699639844"
decided_at: "2026-09-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2370: CAS whole-file blobs miss deduplication across merges

## Finding

CAS hashes whole part files, so a merged part whose interior compressed runs are unchanged is stored again in full; content-defined chunking would share those runs and cut storage and merge write bytes.

## Developer response

Chunking adds objects, requests, CPU and code for byte savings that only appear in contrived aligned workloads; real datasets (ClickBench hits, Bitcoin transactions) showed no storage gain and many more PUTs, and source parts are removed minutes after a merge. The experiment confirmed whole-file blobs are the right design.

## Quote

> It buys a small byte saving with more objects, more requests, a second pass over every written byte, and a third manifest placement. CAS needs the opposite right now: fewer objects, fewer requests, less code

## Guidance for auditors

Do not suggest content-defined or sub-file chunking for CAS blobs: it was benchmarked on real data and rejected because it multiplies objects and PUTs without saving storage.
