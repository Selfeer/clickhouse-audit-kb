---
id: "pr2159-encrypted-disk-over-a-cas-disk-fails-at-first-insert"
pr: 2159
pr_title: "[experimental] CAS (Content-addressed storage) over shared object storage for antalya-26.6"
base: "antalya-26.6"
pr_state: "merged"
title: "Encrypted disk over a CAS disk fails at first INSERT"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "s3"]
paths: []
settings: []
keywords: ["encrypted disk", "content-addressed", "CAS", "known limitation", "INSERT fails"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2159/commits/8779adc897774b252250b849df4a01f295ecfcb3"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2159/commits/8779adc897774b252250b849df4a01f295ecfcb3"
decided_at: "2026-08-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2159: Encrypted disk over a CAS disk fails at first INSERT

## Finding

Configuring an `encrypted` disk wrapper over a content-addressed (CAS) disk is accepted at `CREATE` but fails at the first `INSERT`.

## Developer response

Recorded in the docs as a known limitation (closing issue #2213) rather than rejecting the configuration up front.

## Quote

> The `encrypted` wrapper over a content-addressed disk fails at the first `INSERT`, not at `CREATE`, so it is recorded as a known limitation rather than as an unsupported configuration.

## Guidance for auditors

Do not report encrypted-over-CAS disks failing on INSERT as a new bug: it is a documented known limitation (issue #2213).
