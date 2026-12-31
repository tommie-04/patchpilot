# 🧭 PatchPilot

[English](README.en.md)

## 🔎 PatchPilot 是什么？

PatchPilot 是一个根据你的技术特长推荐开源项目的 Agent Skill。告诉它你擅长什么，它会在 GitHub 上为你挑选 **3–5 个值得参与的项目**，从真实的 Issue 里找出你能帮上忙的地方。

它会参考 ⭐ Star 数，也会看维护者是否回应问题、外部贡献者的 PR 是否被合并、你感兴趣的任务是否已有人接手。每个推荐都附上贡献规范、参考 PR 和动手的第一步。

💬 **试试这样问**

> 请用 PatchPilot 帮我找几个适合参与的开源项目。我擅长 Python、Agent 和 RAG，希望项目至少有 1,000 个 Star，最好有能在周末复现的 Bug。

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
