---
id: "pr1697-device-flow-poll-swallows-token-endpoint-parse-failures"
pr: 1697
pr_title: "Harden JWTProvider device-flow token poll against non-JSON responses"
base: "antalya-26.1"
pr_state: "closed"
title: "Device-flow poll swallows token-endpoint parse failures"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["oauth", "token-auth"]
paths: []
settings: []
keywords: ["JWTProvider", "device flow", "non-JSON", "polling", "RFC 8628"]
applies_to: ["antalya-26.1"]
finding_source: "description"
auditor: "BorisTyshkevich"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1697"
responder: "BorisTyshkevich"
response_url: "https://github.com/Altinity/ClickHouse/pull/1697"
decided_at: "2026-09-17"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1697: Device-flow poll swallows token-endpoint parse failures

## Finding

The JWT device-flow token poll catches any parse failure and keeps polling instead of failing.

## Developer response

The device flow is designed to tolerate intermittent token-endpoint errors (RFC 8628), the `expires_in` clamp bounds total retry time, and a warning is logged for operators.

## Quote

> The device flow is by design tolerant of intermittent token-endpoint errors (RFC 8628 §3.5 lists `slow_down` / `authorization_pending` as expected during the polling window), and the outer `expires_in` clamp bounds total retry time

## Guidance for auditors

Do not flag the device-flow poll for treating non-JSON responses as transient; retries are bounded by `expires_in` and logged.
