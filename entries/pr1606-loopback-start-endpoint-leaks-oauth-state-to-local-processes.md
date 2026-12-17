---
id: "pr1606-loopback-start-endpoint-leaks-oauth-state-to-local-processes"
pr: 1606
pr_title: "Add OAuth2 login to clickhouse-client (--login / --login=device)"
base: "antalya-26.1"
pr_state: "merged"
title: "Loopback /start endpoint leaks OAuth state to local processes"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["oauth", "token-auth", "client"]
paths: ["src/Client/OAuthFlowRunner.cpp"]
settings: []
keywords: ["OAuth", "/start", "CSRF state", "loopback callback", "auth code flow", "local attacker"]
applies_to: ["antalya-26.1"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1606#issuecomment-4313575887"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1606#issuecomment-4315089176"
decided_at: "2026-04-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1606: Loopback /start endpoint leaks OAuth state to local processes

## Finding

Audit claimed the local auth-code callback server's `/start` handler redirects to `state.auth_url`, exposing the CSRF `state` to any local process that can then race a forged `/callback`.

## Developer response

The maintainer considered the finding non-critical for the release and postponed it to a follow-up PR.

## Quote

> these findings will be addressed in a follow up -- they are not critical for this release

## Guidance for auditors

Do not re-report the `/start` loopback state exposure in `clickhouse-client` OAuth login as new; it is a known deferred follow-up.
