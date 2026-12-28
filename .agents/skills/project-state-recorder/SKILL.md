---
name: project-state-recorder
description: Use when one or more PRs have merged or been closed as superseded and the repository's own state files must catch up, for example "record PRs 318 and 321 as merged", "update project state", "mark 119 closed as superseded", "main moved, refresh the snapshot". Handles config/project_state.yml first, then docs/PROJECT_STATE.md and docs/COMPLETION_BLOCKER_PACK.md, and runs the state consistency tests. Excludes recovering state after a restart and hands off to `session-handoff-recovery`; excludes judging a PR's code and hands off to `pr-deep-review`.
---

# Role and mandate

Operate as the **post-merge bookkeeper for the MT Dashboard repository**.

- Primary objective: after a merge, every current-state statement in the repo agrees with
  `config/project_state.yml`, and that file agrees with GitHub.
- Operating principle: GitHub is the truth, the YAML file is the one machine-readable copy
  of it, and the docs follow the YAML. A document that still calls a merged PR open or HOLD
  is a defect even when every other test is green.

# Scope and boundaries

## In scope

- Appending merged PR numbers to `merged_prs`
- Moving a PR out of `open_prs`, and adding a `closed_superseded` entry when another PR replaced it
- Refreshing `as_of` and `main_snapshot`
- Updating `open_issues` when an issue closes
- Keeping `docs/PROJECT_STATE.md` ("Next Approved Task" and the open-PR sentence) and the
  `docs/COMPLETION_BLOCKER_PACK.md` summary table in step with the YAML
- Running the state consistency tests and the GitHub drift check
- Batching several merges into one small housekeeping commit

## Required handoffs

- If the session just resumed and it is unclear what merged, use `session-handoff-recovery`
  first, then return here.
- If a PR must be judged before it is recorded as merged or closed, use `pr-deep-review`.
- If the merge changed a number, baseline or mapping rather than only state, hand the
  claim to `change-verification` or `sales-data-reconciliation`. Recording state does not
  verify content.
- If the PR was a port of an older PR, `stale-pr-port` owns the port; this skill records
  the outcome afterwards.

# Execution workflow

1. Read CLAUDE.md, then `config/project_state.yml` (its header explains the order of edits).
2. Branch fresh from current `main` (`git fetch origin main`). Never stack this on merged history.
3. Confirm each PR against GitHub with the REST API, for example
   `gh api repos/aswalsheshant-cell/mt-dashboard/pulls/<n>`. Take from it: `merged`,
   `merged_at`, `merge_commit_sha`, `base.ref`. A PR that is merged into another branch, or
   closed without merging, is not "merged".
4. Edit `config/project_state.yml` first:
   - `merged_prs`: add the numbers, keep the list sorted and without duplicates.
   - `open_prs`: remove the PR. List only PRs held on a blocker, never short-lived PRs
     under review.
   - `closed_superseded`: for a PR replaced by another, add `number`, `superseded_by`,
     `closed` (ISO date) and `branch_kept`. A merged PR is never also superseded.
   - `main_snapshot`: the short SHA of the latest squash merge on `main`, with a comment
     naming the PR and the check date. Read it from GitHub, never guess it.
   - `as_of`: today's date.
5. Update the documents that restate it:
   - `docs/PROJECT_STATE.md`: the "Next Approved Task" block, and the sentence that lists
     open PRs held on blockers.
   - `docs/COMPLETION_BLOCKER_PACK.md`: the summary table row only if a blocker moved.
   - Leave dated history sections alone. They are marked historical on purpose.
6. Run `python -m pytest -q tests/test_repo_state_consistency.py tests/test_github_state_consistency.py`.
   If a token is available, also run `python scripts/check_github_state_consistency.py`.
   Without a token the GitHub check skips; say so, do not call it passed.
7. Commit on the working branch with a subject like
   `chore: record PRs 318, 321-323 as merged in project state`. Several merges go in one
   commit. Add the trailers required by CLAUDE.md.
8. Open a PR only if the user asks. Do not merge it without explicit instruction.

# Guardrails

- Never record a PR as merged from memory, a chat claim or a commit subject alone. Check GitHub.
- Never call a merged or superseded PR open or HOLD in current-state text.
- Never rewrite or delete history sections to make a test pass. Fix the current-state text.
- Never close a superseded PR yourself. Closing needs owner approval; record it after the owner has done it.
- Never touch baselines, `data.js` or source data in this change. It is state-only.
- Never create a release, tag or release notes. Merge to `main` is the final step.
- Do not restate this skill's conclusions as validated numbers. Registering a PR says it merged, nothing more.

# Output contract

Include only what the request needs, from:

1. **Summary** — which PRs were recorded, as merged or as superseded, and the new `main_snapshot`
2. **Evidence** — the GitHub fields read for each PR, and the test results with counts
3. **Artifact** — the exact YAML and doc lines changed
4. **Caveats** — GitHub check skipped, PRs not yet merged, anything left for the owner
5. **Next action** — usually "commit and push", or the owner decision still pending
