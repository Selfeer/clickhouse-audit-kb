---
id: "pr2664-stale-group-mapped-profiles-kept-on-interserver-hops"
pr: 2664
pr_title: "Map OAuth groups to settings profiles; move the token auth docs to the Antalya section"
base: "antalya-26.8"
pr_state: "merged"
title: "Stale group-mapped profiles kept on interserver hops"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "audit"
components: ["oauth", "token-auth", "distributed", "rbac"]
paths: ["src/Access/TokenAccessStorage.cpp", "docs/en/antalya/oauth.md"]
settings: []
keywords: ["interserver", "AlwaysAllowCredentials", "settings profiles", "group mapping", "stale profile", "distributed query"]
applies_to: ["antalya-26.8"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2664#discussion_r4370351275"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2664#discussion_r4370433472"
decided_at: "2026-10-25"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2664: Stale group-mapped profiles kept on interserver hops

## Finding

Codex P1: on the `AlwaysAllowCredentials` interserver path an existing token user keeps the profiles mapped from its last direct login on that node, so after group changes a distributed query's remote shard can clamp settings against stale profile constraints.

## Developer response

Mapped roles already behave the same way on this path; clearing profiles on each interserver hop would mutate the shared user entity and break that user's direct sessions on the node, so it is documented as a limitation instead.

## Quote

> Clearing profiles on each interserver hop would change the shared user entity and break that user's direct sessions on the node. Documented as a limitation in `docs/en/antalya/oauth.md`.

## Guidance for auditors

Do not re-report stale OAuth group-mapped profiles or roles on interserver hops; it is a documented limitation in `docs/en/antalya/oauth.md`.
