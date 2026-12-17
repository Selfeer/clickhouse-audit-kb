---
id: "pr2228-global-in-rewrite-of-constant-set-alias-throws-wrong-global"
pr: 2228
pr_title: "Remove object_storage_cluster_join_mode=local"
base: "antalya-26.6"
pr_state: "merged"
title: "Global-IN rewrite of constant-set alias throws WRONG_GLOBAL_SUBQUERY"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["object-storage-cluster", "distributed"]
paths: ["src/Storages/IStorageCluster.cpp"]
settings: ["object_storage_cluster_join_mode", "allow_experimental_analyzer"]
keywords: ["globalIn", "WRONG_GLOBAL_SUBQUERY", "WITH alias", "rewriteASTInFunctionsToGlobalIn", "old analyzer"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2228#discussion_r3815013147"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2228#discussion_r3819741631"
decided_at: "2026-08-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2228: Global-IN rewrite of constant-set alias throws WRONG_GLOBAL_SUBQUERY

## Finding

With the old analyzer and `object_storage_cluster_join_mode='global'`, `WITH (1, 2) AS vals ... WHERE key IN vals` keeps an `ASTIdentifier` RHS that is rewritten to `globalIn`, which `addExternalStorage` rejects with `WRONG_GLOBAL_SUBQUERY`.

## Developer response

The reproduction does not fail: after the rewrite, `QueryNormalizer` inlines the `WITH` alias to a constant tuple and `GlobalSubqueriesVisitor` converts `globalIn` back to `in`, so `addExternalStorage` is never called. The suggested fix of skipping identifiers would break `IN join_table`, which is also an identifier at rewrite time.

## Quote

> This reproduction does not fail. `rewriteASTInFunctionsToGlobalIn` runs before `TreeRewriter`. ... `GlobalSubqueriesVisitor` sees a literal/function RHS and converts `globalIn` back to `in`.

## Guidance for auditors

Do not flag `rewriteASTInFunctionsToGlobalIn` converting identifier RHS (including `WITH` aliases) to `globalIn`; aliases are inlined later and converted back to `in`, and table identifiers need the rewrite.
