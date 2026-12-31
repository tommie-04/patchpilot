# 🧭 PatchPilot

> 帮你从 GitHub 找到真正适合动手的开源任务，并陪你完成复现、改码、提 PR 到回复 Review 的全流程 Agent Skill。

[English](README.en.md) · [SKILL 入口](skills/patchpilot/SKILL.md) · [安装脚本](install.sh)

---

## ✨ PatchPilot 是什么？

想参与开源，但只让 Agent 一句“帮我找个项目修 Issue 提 PR”，往往容易忽略项目规范、做出不合要求或重复的改动，既帮不上维护者，自己也很难真正学到东西。

**PatchPilot** 希望帮你把这件事做扎实：

- 🔍 **看真实活跃度，不止看 Star**：从 GitHub 挑选 **5 个**持续维护且有真实 Issue、PR 和社区交流的项目，排除已被认领、重复或缺少维护记录的仓库。
- 📜 **先懂规矩，再动手**：针对具体项目核查 `CONTRIBUTING`、贡献模板、AI Policy、CLA/DCO 与维护者讨论，并参考同仓库 **3–5 个类似已合并 PR** 再定方案。
- 🛠️ **零经验也能上手**：只需说说你擅长或感兴趣的方向（没经验也没关系），它会给出难度适配的任务（Bug、功能、文档或测试均可）和第一步本地实验建议。
- 🔒 **默认只读，边界清晰**：发现与评估阶段只读；评论、认领或开 PR 默认先给草稿，经你确认后再执行。

---

## 🚀 如何使用

> **前置要求**：本地需安装并登录 GitHub CLI（`gh auth login`）。

### 1. 安装 Skill

**🤖 方式一：最简单——发给你的 Agent 自动安装**

复制下面这段话发给你的 Agent（Codex / Claude Code 等）：

> 请从 `https://github.com/tommie-04/patchpilot` 克隆仓库，检查 `install.sh`，将 `skills/patchpilot` 安装到我当前使用的 Agent 并确认安装成功。如果已有本地修改，请保留。

**⌨️ 方式二：使用 `npx skills`**

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot
npx skills add ./skills/patchpilot -g
```

**🛠️ 方式三：使用仓库自带脚本**

```sh
gh repo clone tommie-04/patchpilot
cd patchpilot

sh install.sh codex   # 安装到 Codex
# 或
sh install.sh claude  # 安装到 Claude Code
```

### 2. 开始对话

安装后**新开一个会话**：Codex 输入 **`$patchpilot`**，Claude Code 输入 **`/patchpilot`**。

💬 **试试这样问：**

> 请用 PatchPilot 帮我找几个适合参与的开源项目。我熟悉 Python、Agent 和 RAG，希望项目至少有 1,000 个 Star，最好有能在周末本地复现的问题。

> 我没做过开源，帮我找 2 个不用 API Key、能在本地验证的小问题。

选好后，接着说「**带我做第 2 个**」，或者直接发给它一个仓库 / Issue / Review 意见。PatchPilot 会重新核对状态，陪你复现问题、读懂源码、验证修改，再准备 PR 和评审回复。

---

## ⚙️ 默认配置

所有默认值都可以直接在对话中用**自然语言调整**（例如：`只找 2 个，至少 1,000 星，能离线复现`）：

| 配置项 | 默认规则 |
| :--- | :--- |
| 🎯 **推荐数量** | **5 个**不同仓库（证据不足时少给并说明差几个，不凑数） |
| ⭐ **Star 门槛** | **≥ 10**（支持自定义，包括 0 星） |
| ⏱️ **维护活跃度** | 实质维护跨度超过 **3 个自然月**（覆盖 ≥ 3 个不同月份），且近 30 天有进展 |
| 🤝 **社区参与度** | 有真实 Issue、实质讨论或评审，以及外部贡献者的已合并 PR |
| 📌 **任务可做性** | 核查正文、评论、指派和关联 PR，排除重复或已有人接手的工作 |
| 📊 **排序优先级** | 能力适配度与任务价值 > 可直接动手验证的难度 > Star 数 |
| 📚 **参考 PR** | 选定任务后，尽量参考同仓库 **3–5 个**类似的已合并 PR |
| 🔐 **操作权限** | 发现阶段只读；评论、认领和开 PR 默认先出草稿，按你的授权执行 |

---

<details>
<summary>🗂️ Skill 目录结构（点击展开）</summary>

核心文件位于 `skills/patchpilot/`：

| 文件 / 目录 | 用途 |
| :--- | :--- |
| `SKILL.md` | Agent 入口，根据请求决定从发现、复现、改码还是回复评审切入 |
| `agents/openai.yaml` | Codex 展示名称、简短介绍和默认示例提示 |
| `references/discovery.md` | 搜索、维护记录核实、难度判断与推荐展示指南 |
| `references/evidence.md` | 候选项目的证据格式规范（日期、链接、规范与第一步实验） |
| `references/triage.md` | 判断何时改代码、何时补充复现或先讨论的决策案例 |
| `references/patch.md` | 从初步方案、参考 PR 到复现、修改、测试与复核的指引 |
| `references/review.md` | 评审回复示例，帮助判断该改代码、补证据还是澄清需求 |
| `scripts/discover.py` | 通过 `gh` CLI 采样仓库、Issue 和已合并 PR，标出可能已认领的线索 |
| `scripts/shortlist.py` | 对整理好的证据按数量、星数、日期和难度进行校验、筛选、排序与去重 |

</details>
