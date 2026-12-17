---
id: "pr2111-ignored-source-columns-are-still-read-from-disk"
pr: 2111
pr_title: "EXPORT PARTITION with position matching + extra columns in source"
base: "antalya-26.3"
pr_state: "merged"
title: "Ignored source columns are still read from disk"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "description"
components: ["export-partition"]
paths: []
settings: []
keywords: ["position matching", "extra columns", "projection", "I/O", "decompression"]
applies_to: ["antalya-26.3"]
finding_source: "description"
auditor: "k-morozov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2111"
responder: "k-morozov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2111"
decided_at: "2026-08-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2111: Ignored source columns are still read from disk

## Finding

EXPORT PARTITION with position matching still reads and decompresses ignored extra source columns before discarding them, saving no I/O.

## Developer response

Skipping the read up front is not safe as a naive truncation; it is a known follow-up.

## Quote

> Known follow-up. Ignored columns are still fully read and decompressed from disk before being discarded in the projection step, so no I/O is saved.

## Guidance for auditors

Do not report reading of ignored extra columns during positional EXPORT PARTITION as a new defect; it is a known follow-up.
