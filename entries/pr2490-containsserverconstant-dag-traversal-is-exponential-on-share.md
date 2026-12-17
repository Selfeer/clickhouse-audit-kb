---
id: "pr2490-containsserverconstant-dag-traversal-is-exponential-on-share"
pr: 2490
pr_title: "Fix GROUP BY server constants over s3Cluster and object_storage_cluster"
base: "antalya-26.6"
pr_state: "merged"
title: "containsServerConstant DAG traversal is exponential on shared nodes"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "audit"
components: ["analyzer", "object-storage-cluster", "s3"]
paths: ["src/Interpreters/ExpressionAnalyzer.cpp"]
settings: ["max_expanded_ast_elements", "enable_analyzer"]
keywords: ["containsServerConstant", "ActionsDAG", "exponential traversal", "alias chain", "TOO_BIG_AST", "visited nodes"]
applies_to: ["antalya-26.6"]
finding_source: "codex"
auditor: "chatgpt-codex-connector"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2490#discussion_r4197754462"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/pull/2490#discussion_r4231998622"
decided_at: "2026-10-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2490: containsServerConstant DAG traversal is exponential on shared nodes

## Finding

The new traversal checking for server constants does not track visited nodes, so an alias chain like `plus(x0, x0) AS x1, plus(x1, x1) AS x2, ...` could make it explore ~2^N paths and hang an analysis thread under the old analyzer.

## Developer response

The old analyzer expands aliases in `QueryNormalizer` before aggregation analysis, bounded by `max_expanded_ast_elements`; the chain throws `TOO_BIG_AST` at depth 16 and depth 15 finishes in ~0.25s, with the time dominated by the expanded tree rather than the walk.

## Quote

> The old analyzer expands aliases in `QueryNormalizer` before aggregation analysis. The expanded tree is limited by `max_expanded_ast_elements` (default 500000). A chain `1 AS x0`, `x0 + x0 AS x1`, … throws `TOO_BIG_AST` at depth 16.

## Guidance for auditors

Do not flag `containsServerConstant` lacking a visited set as an exponential DoS under the old analyzer: alias expansion is capped by `max_expanded_ast_elements` first.
