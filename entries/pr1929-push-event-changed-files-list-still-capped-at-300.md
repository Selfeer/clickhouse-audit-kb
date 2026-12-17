---
id: "pr1929-push-event-changed-files-list-still-capped-at-300"
pr: 1929
pr_title: "Issue: CI: PR runs silently truncate \"changed files\" to 100 entries — incremental-CI may skip jobs that should run"
base: ""
pr_state: null
title: "Push-event changed-files list still capped at 300"
verdict: "wont_fix"
status: "active"
agreed: true
source_kind: "issue"
components: ["ci"]
paths: ["ci/praktika/gh.py", "ci/praktika/job.py"]
settings: []
keywords: ["get_changed_files", "pagination", "changed files truncated", "enable_job_filtering_by_changes", "is_affected_by", "300 files"]
applies_to: []
finding_source: "issue"
auditor: "CarlosFelipeOR"
finding_url: "https://github.com/Altinity/ClickHouse/issues/1929"
responder: "CarlosFelipeOR"
response_url: "https://github.com/Altinity/ClickHouse/issues/1929#issuecomment-4759869479"
decided_at: "2026-06-20"
last_verified_at: null
followup: null
documented_in: null
resolved_by: null
supersedes: null
added: "2026-12-17"
---

# PR #1929: Push-event changed-files list still capped at 300

## Finding

`GH.get_changed_files()` in `ci/praktika/gh.py` uses `gh api repos/<repo>/commits/<sha>` without pagination on push events, truncating the changed-file list at 300 and possibly skipping affected jobs.

## Developer response

The PR path is fixed upstream with paginated `pulls/{n}/files` and lands on the next CICD rebase. The push path remains capped at 300 but does not matter because MasterCI has `enable_job_filtering_by_changes=False`.

## Quote

> The push path is still capped at 300, but doesn't affect Altinity in practice since `MasterCI` has `enable_job_filtering_by_changes=False`.

## Guidance for auditors

Do not flag the 300-file cap on push-event changed files in `ci/praktika/gh.py`: MasterCI does not filter jobs by changes.
