---
id: "pr2588-coalesced-bloom-read-can-sweep-in-the-dictionary-page"
pr: 2588
pr_title: "Read Parquet bloom filters in one request when a file has many row groups"
base: "antalya-26.8"
pr_state: "merged"
title: "Coalesced bloom read can sweep in the dictionary page"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats"]
paths: ["src/Processors/Formats/Impl/Parquet/Reader.cpp", "src/Processors/Formats/Impl/Parquet/ReadManager.cpp", "src/Processors/Formats/Impl/Parquet/Prefetcher.cpp"]
settings: []
keywords: ["coalesce_group", "dictionary page", "bloom filter", "likely_to_be_used", "prefetch", "coalescing"]
applies_to: ["antalya-26.8"]
finding_source: "qa-review"
auditor: "minguyen9988"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2588#issuecomment-7438120877"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2588#issuecomment-7546793088"
decided_at: "2026-12-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2588: Coalesced bloom read can sweep in the dictionary page

## Finding

The dictionary page is registered with `likely_to_be_used=true` and requested in the bloom stage, so a coalesced bloom-filter read could pull in an adjacent dictionary page that the bloom verdict would make unnecessary; suggested adopting upstream `likely_to_be_used = !use_dictionary_filter`.

## Developer response

The dictionary page is read with `coalesce_group=0` while bloom filters use `coalesce_group=1`, so the prefetcher never merges them into one request; the only exception is the whole-file single-request read, where reading everything is intended.

## Quote

> Dictionary is reading during reading state , with `coalesce_group=0`, when bloom filter with `coalesce_group=1`, so these ranges should not be read in one request. Single exception - when whole file is read in one request

## Guidance for auditors

Do not claim Parquet bloom-filter coalescing pulls in dictionary pages: they are in different coalesce groups (0 vs 1) and are never merged except in the intentional whole-file read.
