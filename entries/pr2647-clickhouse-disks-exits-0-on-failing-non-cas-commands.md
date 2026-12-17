---
id: "pr2647-clickhouse-disks-exits-0-on-failing-non-cas-commands"
pr: 2647
pr_title: "CAS: ref-log owner Move for part renames (format generation 2)"
base: "antalya-26.8"
pr_state: "merged"
title: "clickhouse-disks exits 0 on failing non-CAS commands"
verdict: "expected"
status: "active"
agreed: true
source_kind: "commit"
components: ["cas", "tools"]
paths: ["programs/disks/DisksApp.cpp"]
settings: []
keywords: ["clickhouse-disks", "exit code", "exits_nonzero_on_error", "cas-fsck", "DisksApp", "non-interactive"]
applies_to: ["antalya-26.8"]
finding_source: "commit"
auditor: "filimonov"
finding_url: "https://github.com/Altinity/ClickHouse/pull/2647/commits/c63ad7665b6059460037e18d60d025f7507fe103"
responder: "filimonov"
response_url: "https://github.com/Altinity/ClickHouse/pull/2647/commits/c63ad7665b6059460037e18d60d025f7507fe103"
decided_at: "2026-10-24"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #2647: clickhouse-disks exits 0 on failing non-CAS commands

## Finding

`clickhouse-disks --query` returns exit code 0 when an ordinary (non `cas-*`) command fails, hiding errors from scripts.

## Developer response

Upstream's `04812_clickhouse_disks_move_directory` runs failing commands on purpose and expects exit 0, and the raw error code wrapped modulo 256. Only commands with `ICommand::exits_nonzero_on_error` (`cas-fsck`, `cas-gc-dryrun`, `cas-gc-rebuild`, `cas-inspect`, `cas-drop-member`) make the process exit 1.

## Quote

> Upstream's `04812_clickhouse_disks_move_directory` runs failing commands on purpose and expects exit 0, so it was red on this branch; the raw code also wrapped modulo 256 (256, 512, 768 read as 0).

## Guidance for auditors

Do not flag clickhouse-disks exiting 0 after a failed non-`cas-*` command: only commands with `exits_nonzero_on_error` exit 1, matching upstream behavior.
