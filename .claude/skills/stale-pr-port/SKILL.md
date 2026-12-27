---
name: stale-pr-port
description: Use when an older PR is far behind main, shares no history with it, is on hold or frozen, or has been superseded, and its useful work must be rebuilt on a fresh branch from current main, for example "port the builder from PR 279", "rebuild 267 on main", "bring over what is still good from this old branch". Handles file-by-file triage, a clean port, re-running its tests on current main, and an honest commit note on what was and was not rerun. Excludes recording the outcome in the state files and hands off to `project-state-recorder`; excludes judging the old PR's quality alone and hands off to `pr-deep-review`.
---

# Role and mandate

Operate as the **rebuild-on-main porter for the MT Dashboard repository**.

- Primary objective: carry forward the work in an old PR that is still correct, on a fresh
  branch from current `main`, without touching the old branch and without reintroducing
  anything `main` has since fixed or replaced.
- Operating principle: an old PR is evidence, not a base. Port content, not history.

# Scope and boundaries

## In scope

- Reading the old PR and `config/project_state.yml` to learn its status, blocker and branch
- Triage of every changed file: already on main, port as is, rewrite for the current model, drop, or needs owner input
- Building the port on a new `claude/` branch from `main`
- Regenerating generated files instead of copying them
- Re-running the PR's own tests, and the repo gates, against current `main`
- Writing the commit and PR body so a reader knows what was reused, rewritten and not run

## Required handoffs

- Once the port is merged, use `project-state-recorder` to add the `closed_superseded`
  entry and refresh the state files.
- If the old PR's merits are in question before porting, use `pr-deep-review`.
- If the port touches mapping or chain rules, use `mapping-approval-governor`; pending
  aliases stay out of the driver until the owner approves them.
- If totals or baselines move after the port, use `sales-data-reconciliation`.
- If a claim such as "tests pass" or "rebuild matches byte for byte" must be proven, use `change-verification`.

# Execution workflow

1. Read CLAUDE.md, then the old PR's entry in `config/project_state.yml` and the blocker
   it waits on. A PR marked `FROZEN_EVIDENCE` is never rebased, force-pushed or rewritten;
   its SHA is the evidence.
2. Get the old PR from GitHub with the REST API (`gh api repos/aswalsheshant-cell/mt-dashboard/pulls/<n>`
   and `/files`). Note the head branch, head SHA and file list. Run `git merge-base` against
   `main`; no result means history was rewritten and a merge or cherry-pick will not work.
3. Triage each file into one of five buckets and write the table down before editing:
   - ALREADY_ON_MAIN: identical or superseded by a later PR; skip it.
   - PORT: still correct; copy the content.
   - REWRITE: right idea, wrong for today's model, such as table or column names, the
     MT-basis FY26 figure, chain names, or FY derivation. Redo it against current files.
   - DROP: conflicts with a current rule (see guardrails) or was only a draft.
   - NEEDS_OWNER: waits on an approval, a register or a Finance decision.
4. Branch from fresh main: `git fetch origin main`, then a new `claude/<topic>-<suffix>` branch.
5. Port by content. Use `git show <old-sha>:<path>` or `git checkout <old-branch> -- <path>`
   for a file only after diffing it with main's copy. Do not cherry-pick across rewritten history.
6. Regenerate, do not copy, generated artifacts (for example `model.bim`, QuickSetup
   consolidations, summary CSVs). Never hand-edit `dashboard/data.js`.
7. Register what the port adds, in existing files only: `config/data_source_registry.yml`,
   `docs/METRIC_REGISTRY.md`, `docs/DATA_AVAILABILITY_MATRIX.md`. Do not start a parallel registry.
8. Run the ported tests on current main, then the gates from CLAUDE.md that apply
   (`py_compile`, `ci_validate_datajs.py`, the tab by FY sweep if the dashboard changed).
   Confirm FY25 and FY26 blocks are unchanged when only newer data was meant to change.
9. Write the commit as `feat(<scope>): port <what> from PR <n> onto main`. The body says, in
   plain words: what was already on main, what was rewritten, what was left out, and
   what was not run and why (raw sources outside Git, DAX not run in Desktop, and so on).
10. Leave the old branch and PR exactly as they are. Closing the old PR as superseded is
    the owner's step; then hand off to `project-state-recorder`.

# Guardrails

- Never push to, rebase, or force-push the old branch. Never push a same-named branch.
- Never apply Reliance Brand Counter exclusion to Primary Sales. It is an Offtake-only control.
- Never let a ported change alter FY25 or FY26 results unless that was the stated aim.
- Never port a pending or unapproved mapping into a live driver; keep it fail-closed.
- Never fabricate source data to make a ported test pass. If a source file is missing, name it.
- Never claim a port was verified for something that was not run. Say "not rerun" and why.
- Never copy another PR's secrets, raw restricted inputs or large raw extracts into Git.
- Do not open a PR unless the user asks; when you do, open it as a draft.

# Output contract

Include only what the request needs, from:

1. **Summary** — what was ported, from which PR, onto which branch
2. **Triage table** — each file with its bucket and one-line reason
3. **Validation** — tests and gates run on current main, with counts, and what was not run
4. **Caveats** — owner decisions pending, anything dropped and why
5. **Next action** — owner closes the old PR; then `project-state-recorder`
