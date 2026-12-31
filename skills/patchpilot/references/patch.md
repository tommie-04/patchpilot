# From the issue to a defensible change

Use this after selection. Keep working notes private. For an ordinary fix aim for a short plan, a runnable demonstration and a concise handoff.

## Make a prediction before looking at solutions

Name the actor, observed result, intended result and the nearest behavior that must not change. Trace the input into the owning layer. Check the target branch, version, OS and smallest failing configuration. Write down your first proposed edit and a falsifier. A report can correctly identify a symptom while misidentifying its owner.

For an intermittent failure, capture a failed run, timing and shared state before changing a timeout. For integrations separate provider behavior from the wrapper. For UI and async changes exercise a second transition such as switch back, retry, cancel or close. If the report says waiting is unnecessary, try restarting while an earlier write is pending. For migrations compare adapting the old API with retiring it under the project’s compatibility policy. For compatibility issues verify the version and defaults that existing users actually have.

## Calibrate to this repository

Inspect 3–5 comparable merged PRs in the same repo when available, preferring the same subsystem and current branch conventions. Search by symbol and symptom. For each, look at the diff, tests or fixtures, review threads including author replies, commit headings and release notes. Record which observation changed the plan. Look for a declined precedent when scope is disputed. Report shortages honestly. Never merge old reviewer preferences into a universal rule.

Check for an existing adapter, shared implementation or data-driven test first. A narrower fix may be to correct one fixture, a misleading example or a documented upstream limitation. Check the contract before replacing code with documentation. Revise the plan with the actual owner, smallest change and one adjacent case. Don't change the requirement merely to match precedent.

## Verify

On a clean base, reproduce the reported symptom and observe a relevant failure. Installation errors are blockers, not a red test. Apply the smallest sufficient change and run the same check, then adjacent tests and required repo checks. For docs compare the published steps against the supported version and run the example when feasible. On an unavailable platform disclose the gap. Do not invent a test run.

Review independently from the task description and final diff. Try to disprove the fix with a different input or clean checkout. Check that the test detects the original behavior, its messages agree with its assertions, and unrelated state survives. Use an independent reviewer when authorized and useful. Distinguish a fresh self-check from an independent reviewer.

## Prepare the handoff

Check the base branch's README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, AGENTS, PR template, AI disclosure, CLA/DCO and release-note requirements where applicable. Distinguish project rules from the pattern of nearby commits. Never attest or sign for the contributor. Use the local title style, describe why in the commit where requested, and use the PR body for user impact, cause, what changed and actual verification. Link the issue as required. Answer a reviewer's question before narrating the patch. Do not force a Conventional Commits prefix or a squash because a different repo uses one.

Privately show one reproducible input, the owning symbol and one tradeoff. If the patch cannot be justified, offer the useful evidence instead. Never post drafts during an evaluation.
