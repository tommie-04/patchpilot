# 🧭 PatchPilot

[简体中文](README.md)

## 🔎 What is PatchPilot?

PatchPilot is an Agent Skill that matches your experience to **3–5 GitHub projects** and finds an open issue where you could help.

It considers ⭐ stars alongside maintainer responses, merged contributions and signs that someone has already started the work. Each recommendation includes the contribution rules, a PR to learn from and a first experiment.

💬 **Try this**

> Use PatchPilot to find projects where I can contribute. I know Python, agents and RAG. Show me projects with at least 1,000 stars and a problem I could reproduce over a weekend.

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
