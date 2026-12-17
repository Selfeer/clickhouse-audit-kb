---
id: "pr2979-hedge-job-skipped-by-reader-shutdown-leaves-its-task-state-u"
pr: 2979
pr_title: "Parquet hedged reads"
base: "antalya-26.8"
pr_state: "open"
title: "Hedge job skipped by reader shutdown leaves its task state untouched"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["parquet", "formats"]
paths: []
settings: []
keywords: ["hedged reads", "HedgeState", "ParquetPrefetcher", "shutdown", "hedge job", "hang"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2979/commits/1c536eaea44e6c17e45c476c55c73c7741086992"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2979/commits/1c536eaea44e6c17e45c476c55c73c7741086992"
decided_at: "2026-12-02"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2979: Hedge job skipped by reader shutdown leaves its task state untouched

## Finding

A Parquet hedge job skipped by the reader shutdown never sets `Task::HedgeState` back to Running or notifies waiters, so a consumer could wait forever.

## Developer response

The job returns before touching the task because it can run after the prefetcher is gone; this is deliberate, and no consumer waits for a hedge during shutdown since the reading thread itself requests the shutdown.

## Quote

> That is deliberate, and no consumer waits for a hedge during the shutdown, since the shutdown is requested by the thread that reads.

## Guidance for auditors

Do not flag a shutdown-skipped hedge job leaving `Task::HedgeState` unchanged as a hang: the reading thread requests the shutdown, so nobody waits on it.
