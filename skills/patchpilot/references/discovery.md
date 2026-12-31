# Discover a contribution

## Search

Start from one sentence about the user's skills or interests. No résumé or strengths are required. Search GitHub outside the current checkout. Combine repository/topic searches with reverse discovery from open issues. Look beyond the first page and vary technical terms before concluding that options are scarce.

Use GitHub read tools, a browser, or this optional read-only sampler with Python 3 and authenticated `gh`. Run from the installed skill directory:

```sh
python3 -B scripts/discover.py --query 'topic:rag' --query 'topic:ai-agents' --limit 12 --pages 2
```

Use repeated `--repo owner/name` for issue-derived leads. The default window is 180 days; `--min-stars`, `--days`, `--limit` (up to 50) and `--pages` (1–5) adjust sampling. Sample depth is not recommendation count. The JSON separates `samples`, `skipped` (known exclusions), and `errors` (unavailable data); `attempted` counts unique names checked up to `--limit`. Server-side search filters exclude candidates before they are returned. Recheck live integer stars, full threads and policies; the sampler sees up to 20 open issues, eight comments and six cross-references per issue, and 32 merged PRs with four reviews each. It identifies signals, not confirmed ownership or human identity. Follow `possible_claims` and `latest_human_comment` even when there is no maintainer response. Exclude private, archived, disabled, fork and mirror repositories. Never send private user details or unpublished code in searches. On unavailable access, report the limitation and offer search terms, not invented recommendations.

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

Use the [evidence schema](evidence.md) and `scripts/shortlist.py` for deterministic checking, deduplication and ranking. Prefer fit, task value, ability to verify and directly actionable work over stars. A passed helper result cannot verify facts or judgment.

## Expand a short list

Use 5 as the default cap and 3 as the minimum. An explicit count replaces both. When below the minimum, search later pages, vary terms, reverse-search issues and check other tasks in promising repositories. Track checked URLs and rejection reasons. Repeat `--exclude-repo owner/name` for previously sampled names and increase `--pages` or change terms so that new repositories enter the pool. Combine verified records across rounds before reranking. Seek missing areas of the user’s interests. Stop when the minimum is met, both expanded routes yield no fresh leads, or access prevents verification. When short, report the gap to the minimum and the cause.

For an existing solution, identify the specific gap in tests, documentation or discussion and the decision new evidence could change. Exclude practice-only repetitions.

## Return the shortlist

For each choice, give the repository and checked star count, why it fits, dated maintenance evidence, current issue with ownership/overlap, applicable rules, an example merged PR worth learning from, difficulty and one first experiment with an observable result. Link the evidence. Recommend one starting point, state sample limitations and let the user select. Refresh before work begins. Don't promise acceptance or fill missing slots with weak leads.
