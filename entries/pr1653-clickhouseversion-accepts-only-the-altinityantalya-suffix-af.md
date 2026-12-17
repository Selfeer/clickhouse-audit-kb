---
id: "pr1653-clickhouseversion-accepts-only-the-altinityantalya-suffix-af"
pr: 1653
pr_title: "Issue: antalya-26.3: ClickHouseVersion parser accepts malformed version strings instead of rejecting them (PR #1653)"
base: "antalya-26.3"
pr_state: null
title: "ClickHouseVersion accepts only the altinityantalya suffix after four numeric groups"
verdict: "expected"
status: "active"
agreed: true
source_kind: "issue"
components: ["settings"]
paths: ["src/Common/ClickHouseVersion.cpp", "src/Core/SettingsChangesHistory.cpp"]
settings: ["compatibility"]
keywords: ["ClickHouseVersion", "version suffix", "altinityantalya", "altinitystable", "compatibility", "version parser"]
applies_to: ["antalya-26.3"]
finding_source: "issue"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1831"
responder: "ianton-ru"
response_url: "https://github.com/Altinity/ClickHouse/issues/1831#issuecomment-4873786978"
decided_at: "2026-07-03"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1653: ClickHouseVersion accepts only the altinityantalya suffix after four numeric groups

## Finding

The `ClickHouseVersion` parser rejects suffixes other than `altinityantalya` (for example `altinitystable`, `altinityfips`, vendor suffixes) and rejects a suffix after fewer than four numeric groups.

## Developer response

Only four-group versions from upstream/stable and four groups plus `altinityantalya` from Antalya need support, plus two- and three-group forms used by `SettingsChangesHistory` keys and `compatibility`. Other vendor suffixes are out of scope until their format is known.

## Quote

> Now we care about two cases now:
> 4 digit groups -`<digits>.<digits>.<digits>.<digits>` from upstream and altinity stable versions.
> 4 digit groups and specific postfix -`<digits>.<digits>.<digits>.<digits>.altinityantalya ` from antalya branch.

## Guidance for auditors

Do not flag `ClickHouseVersion` for rejecting non-`altinityantalya` suffixes or suffixes after fewer than four numeric groups: the accepted set is 2, 3 or 4 numeric groups, plus `.altinityantalya` only after 4.
