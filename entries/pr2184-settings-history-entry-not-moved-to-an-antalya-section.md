---
id: "pr2184-settings-history-entry-not-moved-to-an-antalya-section"
pr: 2184
pr_title: "Antalya 26.6: S3 tables Iceberg support + catalog profile events"
base: "antalya-26.6"
pr_state: "merged"
title: "Settings history entry not moved to an Antalya section"
verdict: "out_of_scope"
agreed: true
source_kind: "review"
components: ["settings"]
paths: ["src/Core/SettingsChangesHistory.cpp"]
settings: ["allow_experimental_database_s3_tables"]
keywords: ["SettingsChangesHistory", "antalya section", "frontport", "settings history"]
finding_source: "review"
auditor: "ianton-ru"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2184#discussion_r3758512757"
responder: "zvonand"
response_url: "https://github.com/Altinity/ClickHouse/pull/2184#discussion_r3766204135"
decided_at: "2026-08-12"
followup: null
documented_in: null
added: "2026-12-17"
---

# PR #2184: Settings history entry not moved to an Antalya section

## Finding

The new setting is recorded in the regular 26.6 block of `SettingsChangesHistory.cpp` instead of a dedicated Antalya section.

## Developer response

Moving entries into an `altinityantalya` section is a cross-cutting change that depends on all frontports landing first, so it is left out of this PR.

## Quote

> moving settings history entries into an `altinityantalya` section is a cross-cutting change that depends on all frontports having landed, so it stays a human decision rather than something done here.

## Guidance for auditors

Do not flag individual frontport PRs on antalya-26.6 for placing settings in the upstream version block of `SettingsChangesHistory.cpp`: the Antalya-section move happens after all frontports land.
