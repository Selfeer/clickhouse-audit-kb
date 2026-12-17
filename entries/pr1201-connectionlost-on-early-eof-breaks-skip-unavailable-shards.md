---
id: "pr1201-connectionlost-on-early-eof-breaks-skip-unavailable-shards"
pr: 1201
pr_title: "Fix segfault on unexpected node shutdown"
base: "antalya-25.8"
pr_state: "merged"
title: "ConnectionLost on early EOF breaks skip_unavailable_shards"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "swarm", "distributed"]
paths: ["src/QueryPipeline/RemoteQueryExecutorReadContext.cpp", "src/QueryPipeline/RemoteQueryExecutor.cpp"]
settings: ["skip_unavailable_shards"]
keywords: ["ConnectionLost", "ATTEMPT_TO_READ_AFTER_EOF", "reschedule", "partial data", "node shutdown"]
applies_to: ["antalya-25.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1201#discussion_r2603201481"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/1201#discussion_r2603226412"
decided_at: "2025-12-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1201: ConnectionLost on early EOF breaks skip_unavailable_shards

## Finding

With `skip_unavailable_shards`, an ATTEMPT_TO_READ_AFTER_EOF before any data now produces a `ConnectionLost` packet rethrown in `RemoteQueryExecutor`, whereas previously the exception was swallowed so other shards could continue.

## Developer response

The exception is rethrown only when the lost replica's tasks could not be rescheduled to other replicas; swallowing it in that case would silently lose tasks and return partial data.

## Quote

> Exception is rethrown only when tasks were not rescheduled on other replicas. Without rescheduling tasks can be lost forever, and response contain only part of data.

## Guidance for auditors

Do not flag the `ConnectionLost` rethrow as breaking `skip_unavailable_shards`: it fires only when tasks could not be rescheduled, to avoid returning partial results.
