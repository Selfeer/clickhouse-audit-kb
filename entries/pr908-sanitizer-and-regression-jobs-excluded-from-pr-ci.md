---
id: "pr908-sanitizer-and-regression-jobs-excluded-from-pr-ci"
pr: 908
pr_title: "25.3.6.56 Rebase CICD"
base: "releases/25.3.6"
pr_state: "merged"
title: "Sanitizer and regression jobs excluded from PR CI"
verdict: "expected"
status: "active"
agreed: true
source_kind: "review"
components: ["ci"]
paths: []
settings: []
keywords: ["sanitizers", "regression tests", "PR checks", "CI exclusion", "release branch"]
applies_to: ["releases/25.3.6"]
finding_source: "review"
auditor: "zvonand"
finding_url: "https://github.com/Altinity/ClickHouse/pull/908#pullrequestreview-3023783777"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/908#issuecomment-3078452248"
decided_at: "2025-07-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #908: Sanitizer and regression jobs excluded from PR CI

## Finding

PR CI on the 25.3.6 release branch runs only about 90 checks because sanitizer builds and regression tests were excluded from PR runs.

## Developer response

It was a team decision that running sanitizers and regression on every PR is unnecessary.

## Quote

> It was decided that running sanitizers and regression on every PR was unnecessary.

## Guidance for auditors

Do not flag missing sanitizer and regression jobs on 25.3.6 release-branch PR CI: they were deliberately excluded from per-PR runs.
