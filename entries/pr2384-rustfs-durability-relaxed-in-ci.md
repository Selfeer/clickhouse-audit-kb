---
id: "pr2384-rustfs-durability-relaxed-in-ci"
pr: 2384
pr_title: "CI: cap the RustFS blocking-thread pool on the CAS-S3 lanes and collect its log"
base: "antalya-26.6"
pr_state: "merged"
title: "RustFS durability relaxed in CI"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["ci", "s3"]
paths: []
settings: []
keywords: ["RustFS", "durability", "fsync", "CAS-S3", "CI"]
applies_to: ["antalya-26.6"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2384"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2384"
decided_at: "2026-09-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2384: RustFS durability relaxed in CI

## Finding

CI runs RustFS with `RUSTFS_DURABILITY_MODE=relaxed`, which skips fsync on commit.

## Developer response

The pool lives under `ci/tmp` and is wiped per run, so durability is not needed; the knob is intended for CI only.

## Quote

> Acceptable for CI: the pool lives under `ci/tmp` and is wiped per run

## Guidance for auditors

Do not flag relaxed RustFS durability on CAS-S3 CI lanes; the storage is ephemeral.
