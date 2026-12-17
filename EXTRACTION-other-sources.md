# Extract undocumented decisions (second pass)

Read `EXTRACTION.md` first: it defines the knowledge base, the output schema and
the verdicts. This file extends it to sources other than audit comments.

Goal: find **decisions a future auditor would otherwise report as a defect**: intended
behavior, known limitations, rejected alternatives, things deliberately left out of scope
or postponed. Each entry must let a future AI auditor recognize "this was already decided,
here is why".

## Input kinds

- `review_thread`: inline code-review thread opened by a human reviewer (often another
  developer). Record when the reviewer raised a concern or proposed a change and the
  author (or another dev) declined with a reason, or both agreed to keep the behavior,
  or postponed it. Skip threads where the change was simply made.
- `top_level`: PR conversation. Same criterion.
- `commits`: commit headlines and bodies of a PR. Record a commit when it reverts an
  earlier change *as a decision* (the revert means "we decided not to do this"), or its
  message states that a behavior is intentional, a limitation, out of scope, or
  deferred. Skip reverts of accidental changes, test adaptations, build fixes,
  conflict resolutions, and commits that just fix a bug.
- `pr_description`: excerpt of a PR description. Record explicit limitations,
  "not supported", "out of scope", design choices that differ from upstream or from an
  obvious alternative, and "follow-up will handle X". Skip plain summaries of what the PR does.
- `issue`: issues closed as not planned, or QA-filed issues where a developer answered
  that the behavior is expected. Record the rejected claim.

Be strict: most items contain nothing. Do not record ordinary bug fixes, refactoring
notes, or anything a reasonable auditor would not mistake for a defect. If in doubt, skip.

## Output fields

Same schema as `EXTRACTION.md`, with these adjustments and additions:

- `source_kind`: `review` | `top_level` | `commit` | `description` | `issue`.
- `finding`: the concern, alternative or limitation, phrased as the claim an auditor would
  make ("X does not handle Y").
- `finding_source`: `review` for human reviewers, `commit`, `description`, `issue`, or the
  values from the first file when they apply.
- `auditor`: who raised the concern; for commits and descriptions, use the PR author.
- `finding_url`: the comment, commit, issue or PR URL given in the input.
- `responder` / `response_url`: who made the decision and where. For commits and
  descriptions, the commit author or PR author, and the same URL as `finding_url`.
- `dev_quote`: verbatim key sentence from the comment, commit message or description.
- `followup`: URL of a follow-up PR/issue if one is named, otherwise `null`.
- `documented_in`: a docs path or URL if the thread says the behavior is documented
  there, otherwise `null`.
- For `issue` inputs, set `pr` to the PR number if the issue names one, otherwise to the
  issue number, and set `pr_title` to the issue title, prefixed with `Issue: `. `base` is
  the branch if known, otherwise `""`.

Write the JSON array to the output path you were given. Reply with the number of entries
and one line per entry (`pr — title — verdict`). Nothing else.
