---
id: "pr2300-gcs-write-response-without-a-generation-is-no-longer-refused"
pr: 2300
pr_title: "CAS improvements"
base: "antalya-26.6"
pr_state: "merged"
title: "GCS write response without a generation is no longer refused"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "gcs"]
paths: []
settings: []
keywords: ["generation", "ETag", "ambiguous attempt", "writeLoop", "conditional write"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/9abc940fa88955da7258dedbefea7e85a9819599"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/9abc940fa88955da7258dedbefea7e85a9819599"
decided_at: "2026-09-07"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2300: GCS write response without a generation is no longer refused

## Finding

A CAS write whose 2xx response carries no valid generation is accepted instead of failing the INSERT.

## Developer response

The request engine treats such a response as an ambiguous attempt and settles it with one exact body read, adopting the observed incarnation only if the bytes are its own.

## Quote

> `CasOperation::writeLoop` treats a 2xx whose value no grammar accepts as an ambiguous attempt and settles it with one exact body read, adopting the observed incarnation only when the bytes are its own.

## Guidance for auditors

Do not flag that a CAS write with a missing or invalid generation/ETag succeeds: the request engine verifies it by reading the body back.
