---
id: "pr2680-refused-parquet-write-via-file-leaves-an-empty-file"
pr: 2680
pr_title: "Support aggregate function states in Parquet and Iceberg"
base: "antalya-26.8"
pr_state: "merged"
title: "Refused Parquet write via file() leaves an empty file"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "audit"
components: ["parquet", "formats", "aggregate-states"]
paths: []
settings: []
keywords: ["empty file", "zero-byte", "file()", "SUPPORT_IS_DISABLED", "failed write"]
applies_to: ["antalya-26.8"]
finding_source: "qa-review"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315121924"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2680#issuecomment-7315450399"
decided_at: "2026-12-01"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2680: Refused Parquet write via file() leaves an empty file

## Finding

An `INSERT INTO FUNCTION file(..., Parquet)` of aggregate states refused with `SUPPORT_IS_DISABLED` still leaves a zero-byte file behind, which later fails schema inference; `s3()` leaves nothing.

## Developer response

`file()` creates the output file before the format writer is built, so any failed write leaves an empty file (e.g. an unsupported `Interval` to Parquet); `s3()` only creates the object on completion. Not specific to this PR.

## Quote

> This isn't specific to this PR. `file()` creates the output file before the format writer is built, so any failed write leaves an empty file.

## Guidance for auditors

Do not report zero-byte files left by a refused `file()` write as a defect of format/type gating; `file()` always creates the file before the writer is built.
