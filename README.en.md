# 🧭 PatchPilot

[![Offline checks](https://github.com/tommie-04/patchpilot/actions/workflows/checks.yml/badge.svg)](https://github.com/tommie-04/patchpilot/actions/workflows/checks.yml)

> An Agent Skill that helps you find genuinely approachable open-source tasks on GitHub—and guides you from reproduction and patching to opening a PR and replying to reviews.

[简体中文](README.md) · [SKILL Entry](skills/patchpilot/SKILL.md) · [MIT](LICENSE)

---

## ✨ What is PatchPilot?

Want a bug you can reproduce, fix and submit yourself? Describe your interests or simply say “This is my first open source contribution.”

> **Search** finds 20 unassigned issues labeled `good first issue`.<br>
> **PatchPilot** checks the body, comments and linked PRs. “I have a patch ready” or overlapping work? Try the next issue.<br>
> **Community check** filters out bot and self-merged PRs and looks for collaboration with outside contributors.

- **Independent fixes first.** Expect 3–5 repositories, aiming for at least three independent patches. Evidence and proposals appear separately. Gaps are explained.
- **Follow local rules.** Check contribution and security policies, AI disclosure and CLA/DCO. After selection, study 3–5 comparable merged PRs.
- **Read-only discovery.** Preview drafts and authorize claims, comments and PRs before posting.

### Sample recommendation

> **Fictional repository and placeholder links. Command not run.**
>
> **demo/retriever-kit** · ★ 846 · Example check date 2026-05-31
>
> **Independent fix** · Python / RAG · Beginner · No API key
>
> Your retrieval experience fits a single empty-result branch before reranking. Use a local fixture.
>
> [Maintainer review · May 20](https://example.org/demo/retriever-kit/pull/71#discussion_r1) · [Merged PR #71](https://example.org/demo/retriever-kit/pull/71) shows how to mock the reranker.
>
> **Skip #82** — Unassigned, but the author mentioned a completed patch in the comments.
>
> **Pick [#89](https://example.org/demo/retriever-kit/issues/89)** — No claims in the full thread or overlapping PRs by number or symbol. The guide welcomes direct fixes with regression tests.
>
> **First step** — In isolation run the existing case `python -m pytest tests/test_rerank.py -k empty_candidates`.
>
> **Expected** — Empty input raises `IndexError`. Make `rerank([])` return `[]`, rerun and check nonempty ordering.

---

## 🚀 Installation & Usage

### 🤖 Option 1: Let Your Agent Install & Run It (Recommended)

Copy and send this prompt to your agent:

```text
Please install this Skill and follow its workflow to find open-source projects I can contribute to:
https://github.com/tommie-04/patchpilot

My background: I'm familiar with Python and AI Agents, and I'd like issues I can reproduce locally.
```

You can replace the last line with your own skills, interests, or preferences. New to open source? Simply say *"I want to make my first open-source contribution."*

### ⌨️ Option 2: Install via npx

If you have Node.js installed, run:

```bash
npx skills add tommie-04/patchpilot --skill patchpilot -g
```

Select your agent. Once installed, start a new session—use **`$patchpilot`** in Codex or **`/patchpilot`** in Claude Code—and tell the agent what you're looking for.

[npx skills supports 70+ clients](https://github.com/vercel-labs/skills/blob/main/docs/agents.md), including Cursor, GitHub Copilot and Gemini CLI. Use each client's invocation method.

**Manual install** — Run `git clone https://github.com/tommie-04/patchpilot.git` and copy the entire `skills/patchpilot` folder into your client's skills directory, e.g. `~/.codex/skills/` for Codex.

Both optional helpers require **Python 3.9+**. Sampling also needs authenticated `gh`. Without them, use GitHub pages or a connector for manual checks.

For example:

> I know RAG and agents. Only show bugs I can fix and submit myself.

> I'm strong in Java—find me 5 projects with at least 1,000 stars that are good for feature contributions.

> I'm new to open source—find me 2 small issues that don't require an API key and can be verified locally.

After picking a project, say **"Walk me through #2"**, or share a repository, issue, or review link directly.

> Online discovery requires the agent to read GitHub (via browser, a GitHub connector, or an authenticated GitHub CLI `gh`). Installing the public Skill itself does not require signing in to GitHub.

---

## ⚙️ Default Settings

All defaults can be overridden in plain language (e.g., *"only 2 repos, 1,000+ stars, reproducible offline"*):

| Setting | Default Behavior |
| :--- | :--- |
| **Shortlist Size** | **3–5** distinct repositories. Expand below 3 independent opportunities and report any remaining shortfall. Override with an explicit count. |
| **Star Threshold** | **≥ 10** stars (customizable to any count, including 0) |
| **Maintenance Span** | Substantive maintenance strictly exceeding **3 calendar months** (across ≥ 3 distinct months), with progress in the last 30 days |
| **Community Health** | Genuine issues, substantive discussions/reviews, and merged PRs from external contributors |
| **Task Availability** | Checks issue body, comments, assignees, and linked PRs to exclude duplicates or claimed work |
| **Ranking** | Difficulty is a ceiling. Independent patches first, then fit, then stars to break ties. The agent reviews task value separately. |
| **Reference PRs** | Studies **3–5** similar merged PRs in the same repo once a task is selected |
| **Permissions** | Read-only during discovery; drafts comments, claims, and PRs for your explicit approval |

---

<details>
<summary>🗂️ Skill Directory Structure (click to expand)</summary>

Core files live under `skills/patchpilot/`:

| File / Directory | Purpose |
| :--- | :--- |
| `SKILL.md` | Agent entry point; routes requests to discovery, reproduction, patching, or review replies |
| `agents/openai.yaml` | Codex display name, short description, and default example prompts |
| `references/discovery.md` | Guide for searching, verifying maintenance history, assessing difficulty, and presenting picks |
| `references/evidence.md` | Evidence schema for candidates (verifiable dates, direct links, rules, and first local step) |
| `references/triage.md` | Case studies on when to write code vs. add a reproduction or discuss first |
| `references/patch.md` | Workflow from initial plan and reference PRs to reproduction, minimal fix, tests, and review |
| `references/review.md` | Review-response examples for deciding between code changes, extra evidence, or clarification |
| `scripts/discover.py` | Samples repos, issues, and merged PRs via `gh` CLI and flags potential claim signals |
| `scripts/shortlist.py` | Validates, filters, ranks, and deduplicates collected candidate evidence |

</details>

Issues sharing your feedback or improvements are always welcome. PatchPilot is licensed under the [MIT License](LICENSE).
