---
id: "pr2159-content-equality-resolution-of-ambiguous-conditional-puts-do"
pr: 2159
pr_title: "Issue: CAS-021: Ambiguous conditional-write outcomes are reported as definite ownership"
base: "antalya-26.6"
pr_state: null
title: "Content-equality resolution of ambiguous conditional PUTs does not lead to data loss"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "issue"
components: ["cas"]
paths: ["src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Backend/CasRequestControl.cpp", "src/Disks/DiskObjectStorage/MetadataStorages/ContentAddressed/Pool/CasRefLedger.cpp"]
settings: []
keywords: ["conditional write", "ambiguous outcome", "putOverwriteControlled", "resolveByExactGet", "etag", "deleteExact"]
applies_to: ["antalya-26.6"]
finding_source: "issue"
auditor: "alsugiliazova"
finding_url: "https://github.com/Altinity/ClickHouse/issues/2207"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/issues/2207#issuecomment-5356134324"
decided_at: "2026-08-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2159: Content-equality resolution of ambiguous conditional PUTs does not lead to data loss

## Finding

After an ambiguous conditional PUT (412, 5xx, timeout, lost 200), the CAS request controller treats byte equality from a later GET as proof this attempt committed and adopts the GET etag, or reports `Occupied` with `NotUnresolved`; this could let GC delete a re-admitted blob or splice a CAS chain.

## Developer response

The cited controller behaviors are accurate, but none of the claimed consequences fires end to end: graduation and delete happen in different rounds, the delete-site in-degree re-read spares any re-referenced blob, and `deleteExact` with a fresh `incarnation_tag` makes a stale token delete nothing. The gate's predicate is deliberately weaker than authorship.

## Quote

> However, when we traced each claimed consequence end-to-end on the current tree, none of them fires. The safety argument is distributed across several files, which is a documentation failure on our side

## Guidance for auditors

Do not report content-equality resolution in `CasRequestControl.cpp` as a data-loss path without tracing it past the delete-site in-degree re-read and `deleteExact` token check.
