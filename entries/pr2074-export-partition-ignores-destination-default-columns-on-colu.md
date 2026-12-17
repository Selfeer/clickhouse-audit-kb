---
id: "pr2074-export-partition-ignores-destination-default-columns-on-colu"
pr: 2074
pr_title: "Export partition - allow non matching partition expressions in case we can prove the destination expression does not split the data"
base: "antalya-26.3"
pr_state: "merged"
title: "Export partition ignores destination `DEFAULT` columns on column count check"
verdict: "deferred"
status: "active"
agreed: true
source_kind: "audit"
components: ["export-partition", "s3"]
paths: []
settings: []
keywords: ["DEFAULT column", "Number of columns doesn't match", "extra destination column", "column count", "EXPORT PARTITION"]
applies_to: ["antalya-26.3"]
finding_source: "qa-review"
auditor: "Selfeer"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5116914903"
responder: "arthurpassos"
response_url: "https://github.com/Altinity/ClickHouse/pull/2074#issuecomment-5195149800"
decided_at: "2026-08-05"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2074: Export partition ignores destination `DEFAULT` columns on column count check

## Finding

Exporting to a destination with an extra column that has a `DEFAULT` still fails with `Number of columns doesn't match`, whereas `INSERT INTO dst (id, a) SELECT ...` would fill the column from its default.

## Developer response

Supporting destination `DEFAULT` columns during export is a separate concern from this PR's partition-expression relaxation and should be tracked as its own issue.

## Quote

> I think this deserves a separate issue

## Guidance for auditors

Do not flag the column-count rejection for destinations with extra `DEFAULT` columns as a regression of partition export PRs; it is a known separate feature gap.
