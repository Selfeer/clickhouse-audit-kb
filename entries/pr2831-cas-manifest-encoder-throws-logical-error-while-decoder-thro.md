---
id: "pr2831-cas-manifest-encoder-throws-logical-error-while-decoder-thro"
pr: 2831
pr_title: "CAS improvements for antalya-26.8"
base: "antalya-26.8"
pr_state: "merged"
title: "CAS manifest encoder throws LOGICAL_ERROR while decoder throws CORRUPTED_DATA for bad paths"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas"]
paths: []
settings: []
keywords: ["encodePartManifest", "validateManifestEntryPath", "LOGICAL_ERROR", "CORRUPTED_DATA", "LIMIT_EXCEEDED", "manifest"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2831/commits/d383d7d79c4f352fcaf8f0dc5a41ee7615f5adf1"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2831/commits/d383d7d79c4f352fcaf8f0dc5a41ee7615f5adf1"
decided_at: "2026-11-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2831: CAS manifest encoder throws LOGICAL_ERROR while decoder throws CORRUPTED_DATA for bad paths

## Finding

The CAS manifest encoder and decoder report the same invalid or duplicate entry path with different error codes (`LOGICAL_ERROR` vs `CORRUPTED_DATA`).

## Developer response

At encode time a bad path is a writer bug, so it is a `LOGICAL_ERROR`; at decode time the same path is bad bytes, so `CORRUPTED_DATA`. An oversized line keeps `LIMIT_EXCEEDED` because it comes from input size.

## Quote

> A bad or duplicate entry path is a bug of the writer, so the encoder throws `LOGICAL_ERROR`. The decoder keeps `CORRUPTED_DATA`: there the same path is bad bytes.

## Guidance for auditors

Do not flag differing error codes between `encodePartManifest` and the manifest decoder: encoder failures are caller bugs, decoder failures are corrupt data.
