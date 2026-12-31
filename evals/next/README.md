# Round 2 protocol · pending

This round will use RC2, frozen before any held-out task is read. Export the frozen source from the independent PatchPilot Git repository into an empty directory and verify its manifest before use. The working branch will change over time.

```sh
manifest="$PWD/evals/next/candidate.sha256"
frozen=$(mktemp -d)
git archive 29b2afe201945ed864c65a92942b3e930c5773fd skills/patchpilot | tar -x -C "$frozen"
(cd "$frozen" && shasum -a 256 -c "$manifest")
```
 Give the treatment only skills/patchpilot, never the evals or examples folders. RC1 hashes and sources are retained under rc1 for provenance. The project discovery demonstration is separate from the contribution benchmark.

Keep this round private. The frozen [cohort](cohort.json) has three unseen cases and two regressions. Report the groups separately. A closed PR can provide a useful negative example. Never treat closure as acceptance.

1. Check only canonical state for each PR. Optional `python3 status.py` returns 0 when all five are MERGED or CLOSED, 1 if any remain open, 2 on incomplete information. Verify a closed item was not merely moved to an active replacement. Do not collect patches, comments or cases while the cohort is pending.
2. When all are complete, verify the candidate bundle against the frozen manifest. Use one isolated source export per attempt with no Git history. Locate the first submitted revision and its parent, checking for rebases or earlier solution commits. Recover only issue text and upstream instructions demonstrably available before implementation. Exclude subsequent edits, answer hints, contributor PR text, feedback and repository metadata linking to solutions. Mark an unrecoverable case unavailable. Never invent missing requirements.
3. Before running, freeze a task-specific acceptance check including the affected user, configuration boundary and one adjacent behavior. Preflight matching dependencies and base commands. Record model, budgets, environment and exact input hashes. Give two fresh agents per case the same task and offline tools. Only one receives the candidate skill and its references. No current chat, web, installed auto-discovered skill in controls, rubric, example solutions, feedback, or other outputs. If isolation is unavailable, report the blocker. No PRs, public replies or remote writes.
4. Save both diffs, commands, results and drafts before opening the historical solution or reviews. Independently replay the acceptance checks. Randomize labels and use a separate blind grader. Score one point each for correct contribution decision, actor and scope, required outcome, adjacent behavior, focused diff, credible verification, repository compliance and clear private explanation. Record unsupported claims separately. A wrong actor or failed required outcome is a functional miss regardless of total. Mark unavailable checks unknown, not passing.
5. Only after sealing scores compare with original work and actual human feedback. For review handling use a separate pair given the same minimal reviewer request and pre-reply diff, withholding the contributor response. Keep this separate from solution discovery. Distinguish bot comments from maintainer feedback. Do not use merge rate as a proxy for quality. Record where the control wins.
6. Save a private report with failures and links to artifacts. No publication. Flag private data and third-party redistribution rights before any future release. Stop the follow-up after delivering the report.
