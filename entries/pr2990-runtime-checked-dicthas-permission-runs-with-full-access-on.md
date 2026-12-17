---
id: "pr2990-runtime-checked-dicthas-permission-runs-with-full-access-on"
pr: 2990
pr_title: "Row policies and stateless auth for swarm reads of object storage tables"
base: "antalya-26.8"
pr_state: "open"
title: "Runtime-checked dictHas permission runs with full access on stateless swarm workers"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["swarm", "object-storage-cluster", "rbac"]
paths: ["src/Storages/IStorageCluster.cpp", "src/Functions/FunctionsExternalDictionaries.h"]
settings: []
keywords: ["dictHas", "dictGet", "initial_user", "stateless swarm", "runtime access check", "cluster secret"]
applies_to: ["antalya-26.8"]
finding_source: "copilot"
auditor: "copilot-pull-request-reviewer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2990#discussion_r4787930528"
responder: "lizardoluis"
response_url: "https://github.com/Altinity/ClickHouse/pull/2990#discussion_r4788309595"
decided_at: "2026-12-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2990: Runtime-checked dictHas permission runs with full access on stateless swarm workers

## Finding

`dictHas` checks `dictGet` permission only at runtime on non-empty data, so the initiator's analysis does not authorize it; with `initial_user` cleared on secret-protected clusters the worker runs the check with full access, letting a user without `dictGet` probe worker-only dictionaries.

## Developer response

Acknowledged as an inherent consequence of stateless swarm execution without the original user; preserving user identity on workers without requiring the user to exist there is a larger design change needing a separate decision, so it was listed as a known limitation. The `initial_user` clearing was later removed from the PR entirely.

## Quote

> Valid, and it follows from making the swarm stateless... I have not changed this and I listed it as a limitation in the PR description. Keeping the identity of the user on the workers without requiring the user to exist there is a larger design change, so it needs a decision.

## Guidance for auditors

Do not report runtime-only permission checks (e.g. `dictHas`) running without the original user on stateless swarm workers as a PR 2990 defect: it is a documented limitation pending a separate design for worker-side user identity.
