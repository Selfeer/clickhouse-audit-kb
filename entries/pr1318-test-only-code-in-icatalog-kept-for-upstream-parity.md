---
id: "pr1318-test-only-code-in-icatalog-kept-for-upstream-parity"
pr: 1318
pr_title: "Antalya 25.8 Backport of #93866 - Google cloud storage support for data lakes catalogs"
base: "antalya-25.8"
pr_state: "merged"
title: "Test-only code in ICatalog kept for upstream parity"
verdict: "upstream"
status: "active"
agreed: true
source_kind: "review"
components: ["datalake-catalog", "gcs"]
paths: ["src/Databases/DataLake/ICatalog.cpp"]
settings: []
keywords: ["test-only code", "upstream parity", "GCS", "data lake catalog", "backport"]
applies_to: ["antalya-25.8"]
finding_source: "review"
auditor: "mkmkme"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1318#discussion_r2697984962"
responder: "mkmkme"
response_url: "https://github.com/Altinity/ClickHouse/pull/1318#discussion_r2697984962"
decided_at: "2026-01-16"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1318: Test-only code in ICatalog kept for upstream parity

## Finding

`ICatalog.cpp` contains logic that exists only for the sake of an integration test.

## Developer response

The code comes from the upstream PR being backported. It was left intact to stay aligned with upstream, and the reviewer agreed that consistency is easier to maintain.

## Quote

> It's there only for the sake of the integration test. But I've left it intact to be more aligned with the upstream.

## Guidance for auditors

Do not flag the test-only logic in `ICatalog.cpp` from the GCS catalog backport: it is upstream code kept verbatim on purpose.
