---
id: "pr1496-fatal-segfault-log-on-swarm-node-restart-is-caused-by-the-te"
pr: 1496
pr_title: "Issue: Segfault on ClickHouse restart in swarm node failure regression test"
base: "antalya-25.8"
pr_state: null
title: "Fatal segfault log on swarm node restart is caused by the test sending SIGSEGV"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["swarm"]
paths: []
settings: []
keywords: ["segfault", "SIGSEGV", "swarm node restart", "node failure", "BaseDaemon Fatal", "signal 11"]
applies_to: ["antalya-25.8"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1496"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/issues/1496#issuecomment-4029811280"
decided_at: "2026-03-10"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1496: Fatal segfault log on swarm node restart is caused by the test sending SIGSEGV

## Finding

Restarting ClickHouse on a swarm node in `/swarms/feature/node failure/check restart clickhouse on swarm node` produces a `<Fatal>` segmentation fault (signal 11) in `BaseDaemon::waitForTerminationRequest`.

## Developer response

The regression step `restart_clickhouse_on_random_swarm_node` kills the server with its default signal, SEGV, so the Fatal segfault log is exactly what that signal produces; the test should send KILL instead.

## Quote

> `restart_clickhouse_on_random_swarm_node` is called with default signal ... and default is `SEGV` ... In this case Fatal in log is expected.

## Guidance for auditors

Before reporting a segfault after a test-driven server kill, check which signal the test sent: SIGSEGV from the harness produces a Fatal log by design.
