---
id: "pr1369-test-dirty-pages-force-purge-crossed-out-because-ci-kernel-l"
pr: 1369
pr_title: "Issue: Integration test `test_dirty_pages_force_purge` fails in Altinity CI environment"
base: ""
pr_state: null
title: "test_dirty_pages_force_purge crossed out because CI kernel lacks memory.peak"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["ci"]
paths: ["tests/integration/test_dirty_pages_force_purge/test.py"]
settings: []
keywords: ["test_dirty_pages_force_purge", "memory.peak", "cgroup", "kernel 5.15", "crossout", "peak memory counter"]
applies_to: []
finding_source: "issue"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1369"
responder: "CarlosFelipeOR"
response_url: "https://github.com/Altinity/ClickHouse/issues/1369#issuecomment-3855437187"
decided_at: "2026-02-05"
last_verified_at: null
followup: "https://github.com/Altinity/ClickHouse/pull/1379"
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1369: test_dirty_pages_force_purge crossed out because CI kernel lacks memory.peak

## Finding

Integration test `test_dirty_pages_force_purge` fails 100% in Altinity CI with `Failed to find peak memory counter` and is disabled rather than fixed.

## Developer response

Altinity CI runners use Linux kernel 5.15, which lacks the cgroup v2 `memory.peak` counter (5.19+), so the test cannot run there and was crossed out in #1379.

## Quote

> Altinity CI runners are using **Linux kernel 5.15**, which does not expose cgroup memory peak counters required by this test (`memory.peak` requires kernel 5.19+).

## Guidance for auditors

Do not flag `test_dirty_pages_force_purge` being crossed out in Altinity CI: runner kernels lack `memory.peak`.
