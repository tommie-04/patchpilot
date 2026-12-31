# From skills to a shortlist

## Search outside the current checkout

Use the capabilities named by the user. Do not require a language, account, résumé or time estimate to start. Infer adjacent tasks, not personal facts. For "Agent and RAG", try tool calling, context management, retrieval evaluation, indexing and reranking. Only narrow to a language when requested. Respect explicit size, accessibility and time preferences. Consider stars as context for project reach alongside real maintenance, outside contributions and personal fit. Popularity alone cannot qualify a project. Default to at least 10 stars and 5 distinct owner/repo pairs. Respect explicit overrides, including zero stars and smaller or larger counts. Never infer trust from popularity. A preference for popular projects is softer than a required threshold.

For a hard minimum, translate “1k+”, “至少一千” and “1000 以上” to `--min-stars 1000` (inclusive), and “超过 1000” to `--min-stars 1001`. Add `stars:>=1000` to repository searches for the first example. Recheck the live integer count for every finalist, including direct and issue-derived leads. Do not round a displayed 1k up to meet the cutoff. Exclude unverified counts under a hard minimum and report the shortfall instead of relaxing the user's requirement.

Use read-only GitHub search and repo tools. Mix topic and description searches with a search for recent open issues by symptom, including less visible projects. For example, try `is:issue is:open "reranking" comments:>1` sorted by recent update. Repeat for a different subfield. Sample at least two distinct routes before ranking. Look beyond the first page when there are too few candidates or only famous frameworks. Avoid counting mirrors separately.

With authenticated GitHub CLI and Python 3, optionally run this helper relative to the **installed skill directory**, not the user's repository. Use public technical terms only. Never send the user's private context or unpublished code in a query.

```sh
python3 -B scripts/discover.py --query 'topic:rag' --query 'topic:ai-agents' --query 'retrieval in:description' --limit 12
```

Use repeated `--repo owner/name` for leads from issue searches. Default sampling window 180 days. Increase --pages (1–5) and --limit (up to 50 per batch) when needed. Sample depth is not recommendation count. Avoid resampling the same names. Each repo sample covers at most 20 recently updated open issues with eight recent comments and six cross-references per issue, plus 32 recently updated merged PRs with up to four reviews each. The helper returns stars for each repository. The helper drops obvious bots and self-merges and flags some linked PRs. It cannot establish human identity, full history, policy or task availability. Read titles and relevant threads directly. Do not send the entire JSON to the user. On errors use a connector or public pages, reduce scope on rate limits and disclose missing checks. No live access means no current verified recommendations. Offer search terms or work from user-supplied snapshots instead.

## Adapt the first task

A beginner saying “I have no strengths” is ready to start. Search by accessible products, examples and testing gaps without a questionnaire. Prefer an accepted docs fix with a runnable example or a reproducible failing input, a short setup and no paid keys. Explain the first observation in plain language. For ordinary developers match their stack to a bounded change and name a test. For specialists check the exact subsystem, design tradeoff and benchmark or edge case. Let any user choose a different level.

## Vet every finalist

1. Check the product and source against the user's skills. Exclude archived, disabled, mirror-only and empty demo repos. Prefer evidence of a real user problem, a substantive response or review by someone maintaining the project, and work by another contributor actually merged. A merger alone does not prove active mentoring. Inspect authors, content and dates. Ignore generated summaries, dependency churn, spam and ceremonial comments.
2. Require recent substantive activity (within 30 days), an earlier substantive change strictly older than three calendar months relative to that recent activity, and an intermediate change showing continuity. Check at least three different months by default. Look up older merged PRs by date when the sampler covers only the latest changes. Reject isolated bursts, known manipulation, pure bots, maintenance churn or lack of external collaboration. Require a real issue, substantive discussion or review and an externally authored merged change. Link dated examples. Never claim stars are genuine from a count alone.
3. Check filename casing and template directories. Read README, LICENSE, CONTRIBUTING (including .github), CODE_OF_CONDUCT, AGENTS, templates and applicable policies on the target branch when available. Link the sources for the actual constraints: issue ownership, branch, tests, AI rules, CLA or sign-off. Separate advice from requirements and staff-only workflows. A missing rule is unknown. If rules prohibit the proposed help, respect them.
4. Inspect one or two open issues in full, including most recent comments. Read the end of the original issue for an offer to submit or a dependency on pending work, even at zero comments. Follow possible_claims links from the sampler. These bilingual hints can miss or misread offers. Check assignees, claims, internal-only markers, timeline links, and related open, merged and declined PRs by number, symptom and symbol. Open latest_human_comment even if responses is empty. Compare comment_count to the eight-comment sample and read the full thread for earlier claims, even if no person was detected. A volunteer can claim an unassigned issue. Zero qualifying cross-author merges means insufficient evidence in this sample, not an inactive repo. A workaround can change the right action. Treat an open PR as collaboration, not an invitation to compete. Read [triage examples](triage.md) when weighing alternatives.
5. Require a concrete next experiment with an observable result. Tie a feature idea to user demand and label proposals as unapproved. Explain why a particular merged PR is worth imitating. If the only action is to repeat known work, drop the lead.
6. Exclude claimed work unless you verify a different, concrete contribution and explain its added value. If policy forbids the intended use or access is incomplete, skip it. A limitation on stars or time can be changed explicitly by the user. Never relax collaboration evidence just to hit a quota.

For a reproducible final check, use [the shortlist evidence format](evidence.md) and scripts/shortlist.py. It validates the evidence you supply. It cannot certify a project or replace your reading.

## Report and hand off

Use the user's language. Give the check date, sample scope and material limitations. Return **five distinct projects** by default, or the requested number. State the exact shortfall and reasons if fewer qualify. On unavailable or stale evidence offer search queries, never an unverified list presented as current. Rank by fit, usefulness of the next step, responsiveness over time and ability to verify locally, using star count as a secondary signal for reach. Include a smaller active project when earned. Prefer a mix of concrete fixes and learning opportunities. Never imply exhaustive coverage or guaranteed acceptance.

For each numbered choice include:

- Link, current star count with check date, what it does, personal fit and dated maintenance evidence with links.
- An open issue, its ownership/overlap and action (patch candidate, reproduce, discuss, help an existing PR). Say what has already been tried.
- Linked rules and a merged PR to learn from, with a specific pattern to study.
- First local experiment, expected observation and what the user can learn.

Recommend one starting point and why. Let the user select by number or name. Stop after discovery unless they already authorized more. Remember the mapping in the conversation. No public actions, assignment, cloning or edits just for discovery.

On selection, refresh the thread, linked work and current rules. If taken, explain the change and offer a useful complementary check or another task. For guided learning, walk through one concrete step at a time: reproduce, locate the owning code, make a narrow change, test adjacent behavior, prepare a compliant PR, respond to review. Explain what each check tells them and pause at the requested learning boundary. For end-to-end requests perform authorized local work directly. Reuse the main skill for implementation and submission.
