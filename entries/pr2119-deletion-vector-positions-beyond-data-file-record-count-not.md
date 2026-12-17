---
id: "pr2119-deletion-vector-positions-beyond-data-file-record-count-not"
pr: 2119
pr_title: "Iceberg deletion vector support"
base: "antalya-26.6"
pr_state: "closed"
title: "Deletion vector positions beyond data file record_count not rejected"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["iceberg"]
paths: ["src/Storages/ObjectStorage/DataLakes/Iceberg/IcebergDeletionVector.cpp"]
settings: []
keywords: ["deletion vector", "out of range positions", "record_count", "roaring bitmap", "trivial count"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2119#discussion_r3672389835"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2119#discussion_r3672495959"
decided_at: "2026-07-29"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2119: Deletion vector positions beyond data file record_count not rejected

## Finding

`loadDeletionVector` inserts positions without checking them against the referenced data file's manifest `record_count`, so out-of-range positions are silently accepted and a full scan could disagree with the trivial `count()` that subtracts the DV's `record_count`.

## Developer response

Out-of-range positions never match a produced row, so they are no-ops and do not revive deleted rows; the DV's own `record_count` is already checked against bitmap cardinality, and a count mismatch requires inconsistent metadata from a non-spec writer. It is optional fail-closed hardening, not a correctness bug, and was left out of the PR.

## Quote

> So this is a reasonable fail-closed hardening against bad metadata ... but we do not treat it as a correctness bug for well-formed Iceberg v3 deletion vectors. Prefer to leave it out of this PR

## Guidance for auditors

Do not flag missing bounds checks of deletion vector positions against data file `record_count` as a correctness bug; out-of-range positions are no-ops for well-formed tables.
