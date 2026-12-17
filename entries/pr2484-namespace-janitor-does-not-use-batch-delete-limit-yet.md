---
id: "pr2484-namespace-janitor-does-not-use-batch-delete-limit-yet"
pr: 2484
pr_title: "CAS GC: cut batch deletes to the storage's batch-delete limit"
base: "antalya-26.6"
pr_state: "merged"
title: "Namespace janitor does not use batch-delete limit yet"
verdict: "deferred"
agreed: true
source_kind: "description"
components: ["cas", "s3"]
paths: []
settings: ["objects_chunk_size_to_delete"]
keywords: ["batch delete limit", "namespace janitor", "follow-up"]
finding_source: "description"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2484"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2484"
decided_at: "2026-10-07"
followup: null
documented_in: null
added: "2026-12-17"
---

# PR #2484: Namespace janitor does not use batch-delete limit yet

## Finding

The namespace janitor from #2483 does not apply the storage batch-delete limit.

## Developer response

It requires both PRs to be in the base and comes as a follow-up.

## Quote

> The namespace janitor of https://github.com/Altinity/ClickHouse/pull/2483 does not use this limit yet. That needs both PRs in the base and comes as a follow-up.

## Guidance for auditors

Do not flag the janitor ignoring the batch-delete limit in this PR; wiring it in is a planned follow-up.
