---
id: "pr1777-arrow-flight-bearer-header-treated-as-base64-user-password"
pr: 1777
pr_title: "Antalya 26.3: address OAuth security audit"
base: "antalya-26.3"
pr_state: "merged"
title: "Arrow Flight Bearer header treated as base64 user:password"
verdict: "out_of_scope"
status: "active"
agreed: true
source_kind: "audit"
components: ["token-auth", "oauth"]
paths: ["src/Server/ArrowFlightHandler.cpp"]
settings: []
keywords: ["M-19", "Arrow Flight", "Bearer", "base64Decode", "Basic auth"]
applies_to: ["antalya-26.3"]
finding_source: "ai-audit"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1777#issuecomment-4510311808"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/1777#issuecomment-4510554700"
decided_at: "2026-05-21"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1777: Arrow Flight Bearer header treated as base64 user:password

## Finding

The Arrow Flight auth middleware strips `Bearer ` and then base64-decodes and splits the token as `user:password`, confusing Bearer and Basic schemes (M-19, fix reverted).

## Developer response

Arrow Flight authentication is unrelated to the token/OAuth authentication work in this PR.

## Quote

> M-19 is out of scope. We do not care about Arrow Flight implementation here, it has nothing to do with this.

## Guidance for auditors

Do not raise Arrow Flight Bearer/Basic handling on OAuth token-auth PRs; it is a separate component.
