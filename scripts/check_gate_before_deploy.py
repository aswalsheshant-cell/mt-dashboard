#!/usr/bin/env python3
"""Deploy guard: publish to GitHub Pages only if the PR that produced this commit
passed the "Production Acceptance Gate".

Why: deploy-pages.yml runs on every push to main and used to deploy even when the PR
gate was still running or had failed. This waits for the gate result on the merged PR's
head commit (the gate runs on pull_request, so its check run sits on the PR head, not on
the squash/merge commit).

Outcomes (exit code):
  0  gate passed, or the commit has no PR (direct push -> pre-deploy data check only)
  1  gate failed, was cancelled, or never reported within the wait limit

Env: GITHUB_REPOSITORY, GITHUB_SHA, GH_TOKEN (gh CLI). Optional GATE_WAIT_MINUTES (15),
GATE_POLL_SECONDS (20), SKIP_GATE_WAIT=true (manual emergency redeploy only).
"""
import json
import os
import subprocess
import sys
import time

GATE_NAME = "Production Acceptance Gate"


def decide(check_runs):
    """check_runs: list of check-run dicts. Returns ('pass'|'fail'|'wait', reason)."""
    runs = [r for r in check_runs if r.get("name") == GATE_NAME]
    if not runs:
        return "wait", "gate has not reported yet"
    latest = max(runs, key=lambda r: r.get("id", 0))
    if latest.get("status") != "completed":
        return "wait", f"gate is {latest.get('status')}"
    if latest.get("conclusion") == "success":
        return "pass", "gate passed"
    return "fail", f"gate concluded {latest.get('conclusion')}"


def pick_pr(prs):
    """The merged PR into main for this commit, newest merge first; None if there is none."""
    merged = [p for p in prs if p.get("merged_at") and (p.get("base") or {}).get("ref") == "main"]
    merged.sort(key=lambda p: p["merged_at"], reverse=True)
    return merged[0] if merged else None


def _gh(path):
    out = subprocess.run(["gh", "api", path, "--paginate"], capture_output=True, text=True)
    if out.returncode != 0:
        raise RuntimeError(f"gh api {path} failed: {out.stderr.strip()}")
    return json.loads(out.stdout) if out.stdout.strip() else {}


def main():
    if os.environ.get("SKIP_GATE_WAIT", "").lower() == "true":
        print("SKIP_GATE_WAIT=true -> gate wait skipped (manual redeploy).")
        return 0
    repo, sha = os.environ["GITHUB_REPOSITORY"], os.environ["GITHUB_SHA"]
    pr = pick_pr(_gh(f"repos/{repo}/commits/{sha}/pulls"))
    if pr is None:
        print(f"No merged PR found for {sha[:9]} (direct push): relying on the pre-deploy data check only.")
        return 0
    head = pr["head"]["sha"]
    print(f"Commit {sha[:9]} came from PR #{pr['number']} (head {head[:9]}); waiting for '{GATE_NAME}'.")
    limit = time.time() + float(os.environ.get("GATE_WAIT_MINUTES", "15")) * 60
    poll = float(os.environ.get("GATE_POLL_SECONDS", "20"))
    while True:
        runs = _gh(f"repos/{repo}/commits/{head}/check-runs")
        runs = runs.get("check_runs", []) if isinstance(runs, dict) else [r for p in runs for r in p.get("check_runs", [])]
        verdict, why = decide(runs)
        print(f"  gate: {verdict} ({why})")
        if verdict == "pass":
            return 0
        if verdict == "fail":
            print(f"DEPLOY BLOCKED: {why}.")
            return 1
        if time.time() >= limit:
            print(f"DEPLOY BLOCKED: gate did not finish within the wait limit ({why}).")
            return 1
        time.sleep(poll)


if __name__ == "__main__":
    sys.exit(main())
