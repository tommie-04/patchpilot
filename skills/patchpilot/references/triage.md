# Decide what will help

Refresh the selected issue's target branch, report, discussion, assignees, related PRs and actual contribution policy. Search symptoms and symbols as well as issue numbers. Treat a contributor's offer to implement as a possible claim even if GitHub has no assignee. Verify the result that a user needs, not just whether a PR can be opened.

Choose one action:

| Action | When | Next step |
| --- | --- | --- |
| Private disclosure | Suspected vulnerability, including a public report with sensitive details | Skip during discovery. Stop normal patch and review work. Follow the private route below. |
| Patch | Reproducible bug, broken docs or accepted requirement; available and welcome | Follow [patch](patch.md) |
| Add evidence | Other work exists and misses a real case | Verify a new failing input or useful missing test; contribute to the existing discussion if authorized |
| Discuss | Scope, API, ownership or expected behavior is unsettled | Draft one concrete question with a tradeoff; investigate locally |
| Stop | Fixed, claimed with no new evidence, declined, prohibited or no concrete benefit | Explain briefly; choose another opportunity if requested |

Examples:
- A flag shown in README fails in the documented release. Check CLI help and fix the text rather than invent a new alias.
- Another PR handles empty titles. Test spaces only if it hasn't covered them; a passing result adds no new information.
- A setting might belong to the worker rather than the producer. Trace both actors before deciding where it belongs.
- Required platform or dependency is unavailable. Explain the missing verification; do not call static inspection a reproduction.

For learning, identify one owning symbol and one input the user can vary.

## Private disclosure

Read the repository security policy (`SECURITY.md`, including .github or docs, and the Security tab). Use its designated private channel or [GitHub private reporting](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately) when enabled and appropriate. If no private route is clear, stop and ask for one without revealing details. Never post reproduction details, run a supplied PoC, or open a public fork, fix PR or comment. Draft privately and send only with explicit authorization. Follow the maintainers' coordinated disclosure timeline.
