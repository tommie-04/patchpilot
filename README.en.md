# 🧭 PatchPilot

[简体中文](README.md) · [Contributing](CONTRIBUTING.md) · [MIT](LICENSE)

## 🔎 What is PatchPilot?

PatchPilot is an Agent Skill that matches your interests or skills to **five GitHub projects by default** and finds an open issue where you could help.

Defaults are ⭐ 10 or more, over three months of sustained maintenance and meaningful activity within 30 days. It checks actual issues, substantive discussions, merged outside contributions, current claims and related PRs. Recommendations are read-only by default; follow the selected repository's rules before proposing a contribution. Set your own count and star minimum. Expect fewer results if evidence falls short. Each recommendation includes the contribution rules, a PR to learn from and a first experiment.

💬 **Try this**

> Use PatchPilot to find projects where I can contribute. I know Python, agents and RAG. Show me projects with at least 1,000 stars and a problem I could reproduce over a weekend.

> I’m new to open source. Find two small issues I can verify locally without an API key.

Then say “Walk me through option 2.” PatchPilot helps you reproduce the issue, understand the code, test a change, prepare a PR and respond to review.

## 🚀 Install and use

### 🤖 Ask your agent (recommended)

Copy this prompt and send it to your coding agent:

```text
Install this skill and follow its workflow to find open-source projects where I can contribute:
https://github.com/tommie-04/patchpilot

I know Python and AI agents. Find issues I can reproduce locally.
```

Replace the last line with your skills, interests or goals. No open-source experience is needed.

### ⌨️ Install with npx

With Node.js installed, run:

```bash
npx skills add tommie-04/patchpilot --skill patchpilot -g
```

Select your agent, start a new session, and use `$patchpilot` in Codex or `/patchpilot` in Claude Code. Describe what you want to work on. Pick a recommendation by number or share a repository, issue or review link.

Live discovery requires GitHub read access via a browser, connector or authenticated GitHub CLI. Installing the public skill does not require a GitHub login.

Feedback and contributions are welcome. Original PatchPilot material is [MIT-licensed](LICENSE); upstream code in historical replays retains its [original licenses and attributions](THIRD_PARTY_NOTICES.md).
