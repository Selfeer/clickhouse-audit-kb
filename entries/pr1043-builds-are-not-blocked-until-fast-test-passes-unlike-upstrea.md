---
id: "pr1043-builds-are-not-blocked-until-fast-test-passes-unlike-upstrea"
pr: 1043
pr_title: "Antalya 25.8 split up build jobs in pull request workflow"
base: "antalya-25.8"
pr_state: "closed"
title: "Builds are not blocked until fast-test passes, unlike upstream"
verdict: "expected"
status: "active"
agreed: true
source_kind: "description"
components: ["ci"]
paths: []
settings: []
keywords: ["fast-test", "build gating", "pull request workflow", "pipeline"]
applies_to: ["antalya-25.8"]
finding_source: "description"
auditor: "strtgbb"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1043"
responder: "strtgbb"
response_url: "https://github.com/Altinity/ClickHouse/pull/1043"
decided_at: "2025-10-09"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1043: Builds are not blocked until fast-test passes, unlike upstream

## Finding

The Altinity PR workflow does not block all builds until the fast test has passed, which differs from the upstream pipeline.

## Developer response

Gating every build on fast-test slows the pipeline too much, so the fork deliberately does not copy this upstream rule.

## Quote

> Note: upstream also blocks all builds until fast-test has passed, IMO this slows down the pipeline too much and thus have not done so with our pipeline.

## Guidance for auditors

Do not flag that Altinity CI builds start before fast-test passes; this deviation from upstream is deliberate.
