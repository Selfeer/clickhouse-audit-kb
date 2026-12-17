---
id: "pr2300-httpserverconnection-stop-flag-is-not-atomic"
pr: 2300
pr_title: "CAS improvements"
base: "antalya-26.6"
pr_state: "merged"
title: "HTTPServerConnection stop flag is not atomic"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "commit"
components: ["build"]
paths: ["base/poco"]
settings: []
keywords: ["HTTPServerConnection", "stopAll", "onServerStopped", "atomic", "data race", "Poco"]
applies_to: ["antalya-26.6"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/47246154f62a5e931f1ea3dd6a608f43f8f04da1"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2300/commits/47246154f62a5e931f1ea3dd6a608f43f8f04da1"
decided_at: "2026-09-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2300: HTTPServerConnection stop flag is not atomic

## Finding

Poco's `HTTPServerConnection` stop flag is a plain bool read in `run` and written in `onServerStopped`, a data race.

## Developer response

The only callers of `HTTPServer::stopAll(true)` were test mock servers, which no longer use Poco's abort notification, so `onServerStopped` never runs concurrently with `run`; the fork patch to Poco was reverted.

## Quote

> so `onServerStopped` never runs concurrently with `run` here and the fork patch to `base/poco` is not needed.

## Guidance for auditors

Do not flag the non-atomic stop flag in Poco `HTTPServerConnection`: no code path calls `stopAll(true)` concurrently with `run`.
