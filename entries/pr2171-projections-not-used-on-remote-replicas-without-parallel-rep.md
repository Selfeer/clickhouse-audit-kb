---
id: "pr2171-projections-not-used-on-remote-replicas-without-parallel-rep"
pr: 2171
pr_title: "Antalya 25.8 Backport of #87303 - Fix condition not being moved to PREWHERE in case there is a row policy (version 2)"
base: "antalya-25.8"
pr_state: "merged"
title: "Projections not used on remote replicas without parallel_replicas_local_plan"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "commit"
components: ["merge-tree", "rbac"]
paths: ["src/Processors/QueryPlan/Optimizations/projectionsCommon.cpp"]
settings: ["parallel_replicas_local_plan", "force_optimize_projection", "enable_parallel_replicas"]
keywords: ["PROJECTION_NOT_USED", "parallel replicas", "row policy", "03800", "projection"]
applies_to: ["antalya-25.8"]
finding_source: "commit"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2171/commits/21a65c30e01781d3a36787e6b78bde0c151c588e"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/2171/commits/3d2cfbda0026265cb66b21b6d8ecfc1df5791a54"
decided_at: "2026-08-15"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2171: Projections not used on remote replicas without parallel_replicas_local_plan

## Finding

With parallel replicas and `parallel_replicas_local_plan = 0`, projection reading is skipped on remote replicas, so `force_optimize_projection = 1` throws `PROJECTION_NOT_USED` (seen in 03800).

## Developer response

`projectionsCommon.cpp` reports projection support for the initiator only when the local plan is enabled; the logic is identical upstream. The test pins `enable_parallel_replicas = 0`, as upstream does for 03927.

## Quote

> projectionsCommon.cpp reports projection support for the initiator only when parallel_replicas_local_plan is set, so with it 0 optimizeUseNormalProjection skips projection reading on remote replicas and force_optimize_projection = 1 throws. That logic is identical upstream

## Guidance for auditors

Do not attribute PROJECTION_NOT_USED under parallel replicas without a local plan to the row-policy backport: it is upstream behavior.
