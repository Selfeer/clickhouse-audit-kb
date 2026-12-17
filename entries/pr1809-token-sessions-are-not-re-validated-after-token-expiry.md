---
id: "pr1809-token-sessions-are-not-re-validated-after-token-expiry"
pr: 1809
pr_title: "Antalya 26.3: add `--jwt-command` to client"
base: "antalya-26.3"
pr_state: "merged"
title: "Token sessions are not re-validated after token expiry"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["token-auth", "oauth"]
paths: []
settings: []
keywords: ["checkIfUserIsStillValid", "token expiry", "exp", "session re-validation", "M-28", "JWT session"]
applies_to: ["antalya-26.3"]
finding_source: "commit"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1809/commits/72274c20a8fa5458b1540978348088762adeeb9b"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1809/commits/72274c20a8fa5458b1540978348088762adeeb9b"
decided_at: "2026-05-28"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1809: Token sessions are not re-validated after token expiry

## Finding

An established session authenticated by a token keeps running queries after the token's `exp` passes or after its token processor is removed by a config reload; `Session::checkIfUserIsStillValid` no longer terminates it.

## Developer response

Per-query re-validation killed live `clickhouse-client` TCP sessions mid-session, unlike password sessions. Sessions are validated only when established (connect or reconnect); token expiry is enforced at that point.

## Quote

> a session is validated only when it is established (initial connect or reconnect), never re-checked per query.

## Guidance for auditors

Do not flag that an established token-authenticated session survives token expiry or processor removal (M-28): tokens are checked only at session establishment, matching password sessions.
