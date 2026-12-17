---
id: "pr1894-removing-the-dot-filter-from-getallregisterednames-does-not"
pr: 1894
pr_title: "Fix Iceberg ARRAY columns with dot-separated names returning empty lists"
base: "antalya-26.3"
pr_state: "closed"
title: "Removing the dot filter from getAllRegisteredNames does not break hints"
verdict: "invalid"
status: "active"
agreed: true
source_kind: "review"
components: ["iceberg", "analyzer"]
paths: ["src/Storages/ColumnsDescription.cpp"]
settings: []
keywords: ["getAllRegisteredNames", "dotted column", "hints", "Nested subcolumns", "Maybe you meant"]
applies_to: ["antalya-26.3"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/1894#discussion_r3395256436"
responder: "il9ue"
response_url: "https://github.com/Altinity/ClickHouse/pull/1894#discussion_r3395820892"
decided_at: "2026-06-11"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1894: Removing the dot filter from getAllRegisteredNames does not break hints

## Finding

Removing the dotted-name filter in `ColumnsDescription::getAllRegisteredNames`, which was added upstream in #35852, may break column-name hints, for example by suggesting `database.table` combinations.

## Developer response

The method returns only one table's column names, so `database.table` strings cannot appear. The filter was a design choice that hid Nested subcolumns from hints, not a bug fix. Hint consumers use whole-string edit distance and never split on dots, so removing the filter only adds valid near-match candidates.

## Quote

> It's column-scoped — so no `database.table`. This method iterates one table's `columns` and returns each `column.name`.

## Guidance for auditors

Do not report that dotted names in `getAllRegisteredNames` break column hints: the list is column-scoped, and hints use whole-string edit distance.
