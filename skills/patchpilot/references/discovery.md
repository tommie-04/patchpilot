# Discover a contribution

## Search

Start from one sentence about the user's skills or interests. No résumé or strengths are required. Search GitHub outside the current checkout. Combine repository/topic searches with reverse discovery from open issues. Look beyond the first page and vary technical terms before concluding that options are scarce.

Use GitHub read tools, a browser, or this optional read-only sampler with Python 3.9+ and authenticated `gh`. Run from the installed skill directory:

```sh
python3 -B scripts/discover.py --query 'topic:rag' --query 'topic:ai-agents' --limit 12 --pages 2
```

Use repeated `--repo owner/name` for issue-derived leads. The default window is 180 days; `--min-stars`, `--days`, `--limit` (up to 50) and `--pages` (1–5) adjust sampling. Sample depth is not recommendation count. The JSON separates `samples`, `skipped` (known exclusions), and `errors` (unavailable data); `attempted` counts unique names checked up to `--limit`. Server-side search filters exclude candidates before they are returned. Recheck live integer stars, full threads and policies; the sampler sees up to 20 open issues, the first and last eight comments and six cross-references per issue, and up to 32 PRs filtered by merge date before sampling (newest creation first) with four reviews each. It identifies signals, not confirmed ownership or human identity. Read the full thread, especially omitted middle comments flagged by `comments_truncated`. Follow `possible_claims` and `latest_human_comment` even when there is no maintainer response. Exclude private, archived, disabled, fork and mirror repositories. Never send private user details or unpublished code in searches. On unavailable access, report the limitation and offer search terms, not invented recommendations.

## Default shortlist gates

Count, star threshold and dates are user-adjustable. Do not relax genuine collaboration or verified availability just to fill the shortlist.

| Gate | Check |
| --- | --- |
| Count | 3–5 distinct repositories by default. An explicit count sets both minimum and maximum. |
| Stars | At least 10; explicit minima are inclusive unless user says strictly greater |
| Maintenance | Latest substantive activity within 30 days; earliest event strictly more than 3 calendar months before latest; intermediate evidence spanning at least 3 different months |
| Community | Real issue, meaningful human exchange or review, externally authored merged PR |
| Opportunity | An available task, valid proposal or distinct new evidence for active work; rules allow the proposed action |

Ignore bots, superficial dependency churn, isolated bursts and misleading popularity signals. A low-volume sample is incomplete evidence, not proof of inactivity. Find dated older merges if necessary. Read the actual repo rules, full issue (including its body and all comments), assignees, claims by volunteers, labels and linked PRs; search open, merged and declined work by symbol and symptom. Drop duplicate work unless you verify a separate useful contribution. For ambiguous tasks use the [triage guide](triage.md).

## Match the user

- Beginner: short setup, runnable docs or reproducible small bug, preferably no paid keys. Explain the first observation.
- Developer: match the stack to a bounded change with a test.
- Specialist: select a subsystem, design question or measurable edge case.

Use the [evidence schema](evidence.md) and `scripts/shortlist.py` for deterministic checking, deduplication and ranking. Apply the selected mode before deduplication. Review task value manually. A passed helper result cannot verify facts or judgment.

## Expand a short list

Keep searching while either the project minimum or independent PR target is unmet. A new fix in a new repository can close both gaps. Four verification tasks and one fix still leave two independent slots to seek by default.

1. Search other issues in promising repositories before setting them aside. Prefer reproducible symptoms with a small fixture and a specific code path. Skip suspected vulnerabilities per [triage](triage.md).
2. Vary terms, inspect later pages, and try adjacent components or smaller projects. Repeat `--exclude-repo owner/name` for previously sampled names. For issue searches add `--archived=false`. If listed by `gh search issues --help`, try `--search-type hybrid` or `--search-type semantic` for symptom phrases.
3. Track URLs and rejection reasons. Combine verified records and rerank. Stop when both gaps close, both expanded routes yield no fresh leads, or verification is blocked. Report each remaining gap and why. Never promote validation to fill a patch slot.

## Return the shortlist

Lead with independent patches and the best starting point. Separate discussion and evidence work, identifying the missing case and decision it could change. Omit these entirely in patch-only mode. For each choice give checked date, stars, fit, difficulty, dated maintenance evidence, current issue and overlap, rules, an instructive merged PR, first experiment and expected outcome. Link sources and label unrun checks. Refresh before starting. Never promise acceptance.
