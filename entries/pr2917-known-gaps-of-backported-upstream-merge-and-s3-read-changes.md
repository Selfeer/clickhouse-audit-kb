---
id: "pr2917-known-gaps-of-backported-upstream-merge-and-s3-read-changes"
pr: 2917
pr_title: "CAS: replace blob markers with deletion intents (format generation 4)"
base: "antalya-26.8"
pr_state: "merged"
title: "Known gaps of backported upstream merge and S3 read changes"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "description"
components: ["merge-tree", "s3", "cas"]
paths: []
settings: []
keywords: ["unregistered mutation", "merge", "plain_rewritable", "object version", "soft limit"]
applies_to: ["antalya-26.8"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2917"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2917"
decided_at: "2026-11-23"
last_verified_at: null
followup: "https://github.com/ClickHouse/ClickHouse/pull/122934"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2917: Known gaps of backported upstream merge and S3 read changes

## Finding

A merge can still combine parts across an unregistered mutation with a block number, and above the disk connection soft limit S3 read fills are not pinned to one object version on `plain_rewritable`.

## Developer response

These gaps exist in the backported upstream changes and are left as upstream has them; upstream PR #122934 addresses the first, and CAS blobs are unaffected by the second.

## Quote

> **Known gaps of the backported upstream changes, left as upstream has them.**

## Guidance for auditors

Do not attribute merges across unregistered mutations or unpinned S3 read fills on `plain_rewritable` to the CAS PR; they are upstream gaps.
