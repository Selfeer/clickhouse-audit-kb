---
id: "pr1777-token-processor-endpoint-allowlist-is-permissive-when-remote"
pr: 1777
pr_title: "Antalya 26.3: address OAuth security audit"
base: "antalya-26.3"
pr_state: "merged"
title: "Token processor endpoint allowlist is permissive when remote_url_allow_hosts is absent"
verdict: "expected"
status: "active"
agreed: true
source_kind: "audit"
components: ["token-auth", "oauth"]
paths: ["src/Access/TokenProcessorsParse.cpp"]
settings: ["remote_url_allow_hosts"]
keywords: ["H-09", "RemoteHostFilter", "allowlist", "fail closed", "JWKS URL", "SSRF"]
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

# PR #1777: Token processor endpoint allowlist is permissive when remote_url_allow_hosts is absent

## Finding

`ITokenProcessor::parseTokenProcessor` checks configured/discovery URLs with `RemoteHostFilter`, but when `<remote_url_allow_hosts>` is not configured the filter allows everything, so enforcement is not fail-closed (H-09 partially fixed).

## Developer response

The administrator decides how to configure the server; forcing an allowlist would be an unnecessary safeguard, and the permissive default matches existing `remote_url_allow_hosts` semantics.

## Quote

> H-09 is not an issue, but a way the things are. The one who sets up his DB can set it up in any way he needs. This is an unneeded safeguard.

## Guidance for auditors

Do not require token processor endpoints to fail closed when `remote_url_allow_hosts` is absent; the permissive default is intended.
