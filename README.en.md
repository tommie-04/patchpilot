# 🧭 PatchPilot

> An Agent Skill that helps you find genuinely approachable open-source tasks on GitHub—and guides you from reproduction and patching to opening a PR and replying to reviews.

[简体中文](README.md) · [SKILL Entry](skills/patchpilot/SKILL.md) · [Contributing Guide](CONTRIBUTING.md) · [MIT](LICENSE)

---

## ✨ What is PatchPilot?

Simply telling an agent *"find an open-source repo, fix an issue, and open a PR"* often leads to overlooked guidelines, duplicate work, or changes that don't fit the project—creating extra noise for maintainers without helping you learn much.

**PatchPilot** helps you approach it the right way:

- 🔍 **Real Activity Over Vanity Stars**: Selects **5** actively maintained GitHub projects by default with genuine issues, PRs, and community discussions—filtering out claimed or duplicate tasks, and returning fewer picks honestly when evidence falls short.
- 📜 **Project-Specific Conventions First**: Checks each repo's `CONTRIBUTING` guide, templates, AI policy, CLA/DCO, and maintainer threads, and studies **3–5 similar merged PRs** before proposing a plan.
- 🛠️ **Beginner-Friendly & Skill-Matched**: Share what you know or what interests you (no prior experience required) to get tasks matched to your level—across bug fixes, features, docs, or tests—along with a concrete first local step.
- 🔒 **Read-Only by Default**: Discovery and evaluation stay strictly read-only. Comments, issue claims, and PRs are drafted for your approval first.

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

For example:

> I'm strong in Java—find me 5 projects with at least 1,000 stars that are good for feature contributions.

> I'm new to open source—find me 2 small issues that don't require an API key and can be verified locally.

After picking a project, say **"Walk me through #2"**, or share a repository, issue, or review link directly.

> Online discovery requires the agent to read GitHub (via browser, a GitHub connector, or an authenticated GitHub CLI `gh`). Installing the public Skill itself does not require signing in to GitHub.

---

## ⚙️ Default Settings

All defaults can be overridden in plain language (e.g., *"only 2 repos, 1,000+ stars, reproducible offline"*):

| Setting | Default Behavior |
| :--- | :--- |
| 🎯 **Shortlist Size** | **5** distinct repositories (returns fewer and notes the gap if evidence is insufficient) |
| ⭐ **Star Threshold** | **≥ 10** stars (customizable to any count, including 0) |
| ⏱️ **Maintenance Span** | Substantive maintenance strictly exceeding **3 calendar months** (across ≥ 3 distinct months), with progress in the last 30 days |
| 🤝 **Community Health** | Genuine issues, substantive discussions/reviews, and merged PRs from external contributors |
| 📌 **Task Availability** | Checks issue body, comments, assignees, and linked PRs to exclude duplicates or claimed work |
| 📊 **Ranking** | Prioritizes skill fit, task value, and verification difficulty, then directly actionable opportunities; star count is a secondary reference |
| 📚 **Reference PRs** | Studies **3–5** similar merged PRs in the same repo once a task is selected |
| 🔐 **Permissions** | Read-only during discovery; drafts comments, claims, and PRs for your explicit approval |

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

Issues sharing your feedback or improvements are always welcome. Original PatchPilot content is licensed under the [MIT License](LICENSE); upstream code referenced in historical evaluations retains its [original licenses and attributions](THIRD_PARTY_NOTICES.md).
