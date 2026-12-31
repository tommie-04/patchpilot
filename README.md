# 🧭 PatchPilot

[English](README.en.md)

## 🔎 PatchPilot 是什么？

PatchPilot 是一个帮你找到第一个可动手任务的 Agent Skill。说说你擅长什么或对什么感兴趣，它会从 GitHub 挑选 **5 个适合你的项目**。没有经验也可以直接开始。

PatchPilot挑选的项目有以下默认要求，你也可以通过Prompt自行修改：至少 ⭐ 10，持续维护超过 3 个月，近 30 天有实质进展。它会核对真实讨论、外部贡献和任务认领情况。数量和星数都能指定，证据不足会说明还差几个。每个推荐都附上贡献规范、参考 PR 和动手的第一步。

💬 **试试这样问**

> 请用 PatchPilot 帮我找几个适合参与的开源项目。我擅长 Python、Agent 和 RAG，希望项目至少有 1,000 个 Star，最好有能在周末复现的 Bug。

> 我没做过开源，帮我找 2 个不用 API Key、能在本地验证的小问题。

选好后，接着说「带我做第 2 个」。PatchPilot 会陪你复现问题、读懂源码、验证修改，再准备 PR 和回复评审。

## 📦 安装

**🤖 让 Agent 安装**　复制下面这句话发给你的 Agent。

> 请从 https://github.com/tommie-04/patchpilot 克隆仓库，检查安装脚本，把 skills/patchpilot 安装到我当前使用的 Agent，确认安装成功。如果已有本地修改，请保留。

**⌨️ 使用 npx**　仓库目前为私有，请先用有访问权限的账号登录 GitHub CLI。

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot
npx skills add ./skills/patchpilot -g
```

按提示选择 Agent，安装后新开会话。在 Codex 输入 `$patchpilot`，在 Claude Code 输入 `/patchpilot`。
