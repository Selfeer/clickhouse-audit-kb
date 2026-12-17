---
id: "pr1537-enable-url-encoding-not-passed-through-s3-uri-question-mark"
pr: 1537
pr_title: "Fix wrong path encoding"
base: "antalya-25.8"
pr_state: "merged"
title: "enable_url_encoding not passed through S3::URI question-mark reparse"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["s3", "azure", "iceberg"]
paths: ["src/IO/S3/URI.cpp"]
settings: []
keywords: ["enable_url_encoding", "question mark", "%2F", "Poco::URI", "percent-encoding", "resolveObjectStorageForPath"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1537#discussion_r2951896244"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1537#discussion_r2952449149"
decided_at: "2026-03-18"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1537: enable_url_encoding not passed through S3::URI question-mark reparse

## Finding

Codex claimed `S3::URI` reparses keys containing a literal `?` via `Poco::URI` with default encoding, so paths like `a%2Fb?marker` still decode `%2F` even when `resolveObjectStorageForPath` passes `enable_url_encoding=false`.

## Developer response

The method only receives storage object paths from S3 or Azure, not arbitrary URLs, and a question mark must be percent-encoded in S3 and Azure object names, so a literal `?` cannot appear.

## Quote

> This methos is called not with any URL, but only with path in S3 or Azure storage. Question mark should be encoded in S3 object name

## Guidance for auditors

Do not flag the literal-`?` reparse in `S3::URI` as bypassing `enable_url_encoding`; inputs are storage object paths where `?` is always encoded.
