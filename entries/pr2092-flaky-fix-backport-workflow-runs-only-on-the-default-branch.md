---
id: "pr2092-flaky-fix-backport-workflow-runs-only-on-the-default-branch"
pr: 2092
pr_title: "Antalya 26.3 - New workflow to identify flaky test fixes"
base: "antalya-26.3"
pr_state: "merged"
title: "Flaky-fix backport workflow runs only on the default branch"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "review"
components: ["ci"]
paths: []
settings: []
keywords: ["flaky test", "backport workflow", "matrix", "default branch", "cron"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2092#issuecomment-5091393936"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/2092#issuecomment-5091976066"
decided_at: "2026-07-27"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2092: Flaky-fix backport workflow runs only on the default branch

## Finding

The weekly flaky-test-fix backport workflow only runs on the default branch (`antalya-26.3`), so other maintained branches such as `stable-25.8` never get backports; it should use a matrix over all maintained branches.

## Developer response

Running on a single branch is intentional while the workflow is being tested; the author agrees a matrix is the right pattern once it is extended to multiple branches.

## Quote

> One branch right now is intentional for testing. Matrix is the right pattern to use for multiple branches.

## Guidance for auditors

Do not flag the flaky-fix backport workflow for covering only the default branch: single-branch operation is intentional during its testing phase.
