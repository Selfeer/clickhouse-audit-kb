---
id: "pr1124-kill-export-partition-failure-does-not-report-cancelcannotbe"
pr: 1124
pr_title: "Yet another export replicated partition pr"
base: "antalya-25.8"
pr_state: "merged"
title: "KILL EXPORT PARTITION failure does not report CancelCannotBeSent"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["export-partition", "system-tables"]
paths: ["src/Interpreters/InterpreterKillQueryQuery.cpp"]
settings: []
keywords: ["KILL", "CancelCannotBeSent", "kill export", "res_columns", "consistency"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "Enmk"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1124#discussion_r2524575834"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/1124#discussion_r2524581653"
decided_at: "2025-11-13"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1124: KILL EXPORT PARTITION failure does not report CancelCannotBeSent

## Finding

When a kill of an export partition fails, the code does not set a result code such as `CancelCannotBeSent`, so the failure does not appear in the result columns.

## Developer response

The export kill branch copies how every other kill operation in `InterpreterKillQueryQuery` handles failures, and the author chose to stay consistent with them.

## Quote

> This is how it is implemented for all other kill operations. I don't know for sure which one makes more sense, but I would vote for keeping it consistent with the existing behavior

## Guidance for auditors

Do not flag KILL EXPORT PARTITION for not reporting `CancelCannotBeSent`: it intentionally mirrors the other KILL operations.
