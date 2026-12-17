---
id: "pr1844-six-alias-marker-regression-tests-dropped-from-the-26-3-port"
pr: 1844
pr_title: "__aliasMarker refactoring to cover complex cases with ALIASes (antalya-26.3)"
base: "antalya-26.3"
pr_state: "closed"
title: "Six alias-marker regression tests dropped from the 26.3 port"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["analyzer", "distributed"]
paths: []
settings: []
keywords: ["alias marker", "dropped tests", "bucket D", "94644", "column order"]
applies_to: ["antalya-26.3"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1844/commits/907d00cd8ba03d894c802d5c10e80b3856b6699c"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/1844/commits/907d00cd8ba03d894c802d5c10e80b3856b6699c"
decided_at: "2026-05-28"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1844: Six alias-marker regression tests dropped from the 26.3 port

## Finding

The 26.3 port drops six alias-marker regression tests (bucket D) that existed on the earlier port branch, reducing coverage of ALIAS column-order cases.

## Developer response

The column-order scenarios of those tests are already covered by upstream PR #94644; the original SQL, references and a rationale document are preserved in the tree.

## Quote

> Six alias-marker regression tests dropped from the upstream port branch (alias_marker3) had their column-order scenarios already covered by upstream PR #94644.

## Guidance for auditors

Do not report the dropped bucket-D alias-marker tests as lost coverage: upstream #94644 covers those scenarios.
