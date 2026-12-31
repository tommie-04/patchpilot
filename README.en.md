# 🧭 PatchPilot

[简体中文](README.md)

## 🔎 What is PatchPilot?

PatchPilot is an Agent Skill that matches your interests or skills to **five GitHub projects** and finds an open issue where you could help.

Defaults are ⭐ 10 or more, over three months of sustained maintenance and meaningful activity within 30 days. It checks discussions, merged outside contributions and existing claims. Set your own count and star minimum. Expect fewer results if evidence falls short. Each recommendation includes the contribution rules, a PR to learn from and a first experiment.

💬 **Try this**

> Use PatchPilot to find projects where I can contribute. I know Python, agents and RAG. Show me projects with at least 1,000 stars and a problem I could reproduce over a weekend.

> I’m new to open source. Find two small issues I can verify locally without an API key.

Then say “Walk me through option 2.” PatchPilot helps you reproduce the issue, understand the code, test a change, prepare a PR and respond to review.

## 📦 Install

**🤖 Ask your agent** to do it for you.

> Clone https://github.com/tommie-04/patchpilot, inspect the installer, install skills/patchpilot for the agent I'm using and verify the installation. Preserve any local edits.

**⌨️ Use npx** with a GitHub CLI account that has access to this private repository.

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot
npx skills add ./skills/patchpilot -g
```

Select your agent and start a new session. Use `$patchpilot` in Codex or `/patchpilot` in Claude Code.
