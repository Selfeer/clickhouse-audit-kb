---
id: "pr2275-cloned-parquet-chunks-double-count-decoded-memory"
pr: 2275
pr_title: "Parquet: read-path redesign — serve bytes as they arrive, bounded coalescing, lifetime memory pools, read-ahead controller, filesystem-cache fixes"
base: "antalya-26.6"
pr_state: "open"
title: "Cloned Parquet chunks double-count decoded memory"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["parquet", "formats"]
paths: []
settings: []
keywords: ["ChunkMemoryInfo", "memory accounting", "over-count", "clone", "CopyTransform", "Decoded pool"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "UnamedRus"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2275/commits/6359ea2a9f39450d7950a2dcdeee9619ca9257db"
responder: "UnamedRus"
response_url: "https://github.com/Altinity/ClickHouse/pull/2275/commits/6359ea2a9f39450d7950a2dcdeee9619ca9257db"
decided_at: "2026-08-28"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2275: Cloned Parquet chunks double-count decoded memory

## Finding

Clones of delivered Parquet chunks (query result cache, `CopyTransform` fan-out) each carry their own `ChunkMemoryInfo` charge, over-counting the `Decoded` pool.

## Developer response

Per-clone charging is a deliberate conservative over-count, documented in the code.

## Quote

> Also documents that clones (query result cache, `CopyTransform` fan-out, etc.) each carry their own charge -- a deliberate conservative over-count, not a bug.

## Guidance for auditors

Do not flag cloned chunks each charging the Parquet decoded-memory pool: the over-count is intentional and conservative.
